# HAIOSA Technical Summary (Code-Level Walkthrough)

This document explains the **actual implementation** in the repo, file by file, and how execution flows at runtime.

The system is currently implemented as two connected pipelines:

1. **Base Registry Pipeline** (raw-ish operational substrate at SKU/campaign/target grain)
2. **State Vector Pipeline** (ASIN + ASIN_CLUSTER state dimensions and transitions)

---

## 1) End-to-end workflow diagram

```mermaid
flowchart TD
    A["Run: run_current_state_registry --snapshot-date D"] --> B["Extract signals from source SQL tables"]
    B --> C["Build derived metrics + health/flags + confidence"]
    C --> D["Hard DQ checks"]
    D --> E["Write amazon_current_state_registry"]
    E --> F["Append amazon_state_registry_history"]
    F --> G["Generate + write amazon_state_exceptions"]

    G --> H["Run: run_state_vector_pipeline --snapshot-date D"]
    H --> I["Upsert state_definition_catalog (7 dimensions)"]
    I --> J["Read amazon_state_registry_history lookback window"]
    J --> K["Aggregate to ASIN + ASIN_CLUSTER daily signals"]
    K --> L["Compute 7 state dimensions per entity"]
    L --> M["Score + label + confidence + direction + evidence + action"]
    M --> N["Detect transitions vs prior state_registry rows"]
    N --> O["Write state_registry"]
    O --> P["Write state_signal_snapshot"]
    P --> Q["Write state_transition_events"]
    Q --> R["Serve API + views for dashboard/consumers"]
```

---

## 2) Runtime sequence diagram (function-level)

```mermaid
sequenceDiagram
    participant CLI as CLI command
    participant Orchestrator as orchestration/*.py
    participant Pipeline as pipeline class
    participant Repo as mssql repository
    participant SQL as SQL Server

    CLI->>Orchestrator: main(snapshot_date)
    Orchestrator->>Pipeline: run(snapshot_date)
    Pipeline->>Repo: fetch_source_signals / fetch_entity_daily_signals
    Repo->>SQL: sqlcmd SELECT + CTE aggregations
    SQL-->>Repo: rows
    Repo-->>Pipeline: typed dataclass rows
    Pipeline->>Pipeline: derivations/scoring/transitions
    Pipeline->>Repo: upsert/append tables
    Repo->>SQL: DELETE+INSERT or MERGE
    SQL-->>Repo: success
    Repo-->>Pipeline: done
    Pipeline-->>Orchestrator: summary logs
```

---

## 3) Pipeline 1: Base Registry (what each file does)

## 3.1 Entry file

**File:** `src/heliosa/orchestration/run_current_state_registry.py`  
**Role:** CLI wrapper.

What it does:
1. parse `--snapshot-date`
2. build `MssqlSqlcmdStateRegistryRepository`
3. build `CurrentStateRegistryPipeline`
4. call `pipeline.run(snapshot_date)`

---

## 3.2 Orchestrator

**File:** `src/heliosa/pipeline/registry_pipeline.py`  
**Class:** `CurrentStateRegistryPipeline`

Execution order inside `run()`:
1. `extract_source_signals(snapshot_date, repository)`
2. `build_state_rows(source_rows, settings, pipeline_run_id, snapshot_ts)`
3. `run_hard_dq_checks(state_rows)` (fails hard on identity/duplicate grain issues)
4. `materialize_current_state(state_rows, repository)`
5. `materialize_history(state_rows, repository)`
6. `build_exception_rows(state_rows, snapshot_ts)`
7. `materialize_exceptions(exceptions, repository)`

Logs:
- step start/end
- elapsed seconds
- row counts

---

## 3.3 Extraction + storage adapter

**File:** `src/heliosa/storage/mssql_sqlcmd_repository.py`  
**Class:** `MssqlSqlcmdStateRegistryRepository`

This file is the main SQL adapter for pipeline 1.

Key behaviors:

1. **SQL execution layer**
   - `_run_query()` uses `sqlcmd` with credentials from `.env`
   - parses tab-delimited output into Python rows

2. **Source extraction query (`fetch_source_signals`)**
   - Reads and aggregates from:
     - `advertisementsMerged`
     - `salesAllData`
     - `product_identifier_bridge`
     - `LDSKULandedCostForQuoting`
     - `promotionsMerged`
   - Uses CTEs:
     - `ad`: ads aggregate at ASIN+Campaign+AdGroup
     - `sales_ranked`: latest sales record per ASIN where `endDate <= snapshot_date`
     - `sales`: `row_rank = 1`
     - `bridge`: ASIN -> SKU, UPC
     - `landed_raw` + `landed`: UPC and Original UPC based inventory/cost
     - `merged`: join everything
   - Returns `SourceSignalRow` objects

3. **Write methods**
   - `upsert_current_registry`: delete partition by snapshot date, then insert
   - `append_history_registry`: append full rows
   - `append_exceptions`: append exception rows
   - batched inserts via `_write_batched_insert`

Important current design:
- ingestion is **code-driven SQL logic**, not ML/LLM.

---

## 3.4 Build step (derived metrics and flags)

**File:** `src/heliosa/pipeline/steps/build_state_step.py`

What happens per source row:

1. normalize row defaults (`target_id` fallback)
2. compute metrics:
   - `ctr`, `cpc`, `conversion_rate`, `roas`, `acos`
3. derive flags via:
   - `derive_budget_pressure_flag`
   - `derive_economic_health_flag`
   - `derive_inventory_health_flag`
   - `derive_listing_health_flag`
   - action candidate flags
4. compute freshness:
   - uses snapshot-date reference vs `last_source_update_ts`
5. compute confidence score + `manual_review_flag`
6. emit `StateRegistryRow`

Output:
- list of typed rows for DB tables

---

## 3.5 Derivation modules

**Files:**
- `src/heliosa/derivations/flags.py`
- `src/heliosa/derivations/freshness.py`
- `src/heliosa/derivations/confidence.py`

These implement deterministic logic:
- thresholds
- flag conditions
- confidence penalties/weights

No trained model inference is used here.

---

## 3.6 DQ step

**File:** `src/heliosa/pipeline/steps/dq_checks_step.py`

Hard checks:
- required identity not null
- no duplicate grain:
  - `(snapshot_date, sku_id, channel_model, campaign_id, target_id)`

If errors exist, pipeline raises and stops before writes.

---

## 3.7 Exception step

**File:** `src/heliosa/pipeline/steps/materialize_exceptions_step.py`

Generates operational exception rows from registry logic, examples:
- budget pressure while expandable
- negative candidate
- stockout risk with active spend
- missing freshness critical cases

---

## 4) Pipeline 2: State Vector + Transitions (what each file does)

## 4.1 Entry file

**File:** `src/heliosa/orchestration/run_state_vector_pipeline.py`  
**Role:** CLI wrapper for state-vector pipeline.

Steps:
1. parse `--snapshot-date`
2. create `MssqlStateEngineRepository`
3. run `StateVectorPipeline`

---

## 4.2 Pipeline orchestration

**File:** `src/heliosa/state_engine/pipeline.py`  
**Class:** `StateVectorPipeline`

Runtime flow in `run(snapshot_date)`:
1. upsert dimension definitions (`state_definition_catalog`)
2. fetch entity daily signals from history lookback
3. fetch prior state map from `state_registry`
4. group by entity (`ASIN`, `ASIN_CLUSTER`)
5. for each entity compute 7 dimensions (`score_dimensions_for_entity`)
6. detect transitions (`detect_transition_events`)
7. upsert:
   - `state_registry`
   - `state_signal_snapshot`
   - `state_transition_events`

---

## 4.3 Dimension definitions and metadata

**File:** `src/heliosa/state_engine/definitions.py`

Contains:
- canonical definition for each dimension:
  - display name
  - labels (ordinal 5-band)
  - preferred direction
  - critical labels
  - input signal descriptors
- action mapping function:
  - `action_implication_for(dimension, label)`
- state definition row builder:
  - `build_definition_rows(config)`

This is where business semantics are encoded.

---

## 4.4 Scoring implementation

**File:** `src/heliosa/state_engine/scoring.py`

Core function:
- `score_dimensions_for_entity(...)`

How code computes states:
1. builds current/trailing metric objects
2. for each `StateDimension`, calls `_dimension_score(...)`
3. maps score -> label (band thresholds)
4. computes confidence using weighted components:
   - completeness
   - freshness
   - sample sufficiency
   - signal agreement
   - volatility
5. compares with prior score -> direction
6. packages:
   - `ComputedStateRow`
   - `StateSignalSnapshotRow`

Current model style:
- heuristic/rule-based
- self-relative anchor only
- no peer/context anchors yet

---

## 4.5 Transition implementation

**File:** `src/heliosa/state_engine/transitions.py`

Core function:
- `detect_transition_events(state_rows, config)`

Per row:
1. skip if no prior state
2. classify transition type:
   - ordinal up/down, drift, shock
3. classify magnitude:
   - minor/moderate/major
4. derive transition direction:
   - favorable/unfavorable/mixed (dimension-aware)
5. apply alert logic:
   - critical entry
   - shock/major
   - high-confidence adverse
   - critical recovery
6. generate explanation text
7. second pass:
   - multi-dimension deterioration uplift (>=2 adverse dimensions per entity)

Outputs `StateTransitionEventRow` list.

---

## 4.6 State-engine repository (IO + API query methods)

**File:** `src/heliosa/state_engine/mssql_state_repository.py`

Contains three groups of logic:

1. **Extraction for pipeline 2**
   - `fetch_entity_daily_signals(snapshot_date, lookback_days)`
   - Reads `amazon_state_registry_history`
   - Builds daily `ASIN` and `ASIN_CLUSTER` rows

2. **Persistence**
   - `upsert_state_definitions`
   - `upsert_state_registry`
   - `upsert_state_signal_snapshots`
   - `upsert_state_transition_events`
   - uses delete-slice + batched insert for idempotent reruns by timestamp+version

3. **Read APIs**
   - `fetch_current_state`
   - `fetch_state_history`
   - `fetch_transition_history`
   - `fetch_alerting_transitions`

---

## 4.7 Config and contracts

**Files:**
- `src/heliosa/state_engine/config.py`
- `src/heliosa/state_engine/enums.py`
- `src/heliosa/state_engine/models.py`
- `src/heliosa/state_engine/repository.py`

What they define:
- dimension enums and transition enums
- score bands, confidence bands, thresholds
- typed dataclasses for all table rows
- repository protocol interface

---

## 5) API server behavior

**File:** `src/heliosa/api/state_api_server.py`

Server:
- stdlib `ThreadingHTTPServer`

Endpoints:
- `GET /health`
- `GET /state/{entity_type}/{entity_id}`
- `GET /state/{entity_type}/{entity_id}/history`
- `GET /state/{entity_type}/{entity_id}/transitions`
- `GET /state-alerts`

Request handling path:
1. parse URL/query params
2. call repository read method
3. JSON serialize result
4. return status code

---

## 6) Database schema files and what each creates

- `database/migrations/001_state_registry_tables.sql`
  - base registry tables + indexes
- `database/migrations/002_registry_consumer_views.sql`
  - base registry consumer views
- `database/migrations/003_state_vector_tables.sql`
  - state engine core tables
- `database/migrations/004_state_vector_views.sql`
  - current-state/alert views for state engine
- `database/migrations/005_state_recompute_columns.sql`
  - `recomputed_at` columns for rerun traceability

---

## 7) What data is generated today

For a given date D (after prior day exists):
- Base pipeline writes substrate rows + exceptions.
- State pipeline writes:
  - `7 * number_of_entities` rows in `state_registry`
  - same count in `state_signal_snapshot`
  - transition rows where prior comparison rule triggers

Example observed on `2026-04-16`:
- state rows: `1953`
- snapshots: `1953`
- transitions: `255`

---

## 8) Current technical reality vs full target

Implemented now:
- state capture
- transition capture
- confidence scoring
- explanation template
- APIs and views
- idempotent rerun slices

Not yet implemented:
- peer-relative anchor
- context-adjusted anchor
- full regime inference
- ML/Bayesian/causal layers
- auth/rbac around API

---

## 9) Minimal call graph (quick reference)

```text
run_current_state_registry.main
  -> CurrentStateRegistryPipeline.run
     -> extract_source_signals
        -> MssqlSqlcmdStateRegistryRepository.fetch_source_signals
     -> build_state_rows
     -> run_hard_dq_checks
     -> materialize_current_state
     -> materialize_history
     -> build_exception_rows
     -> materialize_exceptions

run_state_vector_pipeline.main
  -> StateVectorPipeline.run
     -> build_definition_rows
     -> MssqlStateEngineRepository.fetch_entity_daily_signals
     -> MssqlStateEngineRepository.fetch_prior_state_map
     -> score_dimensions_for_entity (for each entity)
     -> detect_transition_events
     -> upsert_state_registry
     -> upsert_state_signal_snapshots
     -> upsert_state_transition_events
```

---

## 10) How to read/debug the code quickly

If debugging base ingestion quality:
1. `mssql_sqlcmd_repository.py` (source SQL + joins)
2. `build_state_step.py` (derived fields)
3. `dq_checks_step.py` (hard validation)

If debugging state labels or confidence:
1. `scoring.py`
2. `definitions.py`
3. `config.py`

If debugging transitions/alerts:
1. `transitions.py`
2. `state_transition_events` rows

If debugging API response shape:
1. `state_api_server.py`
2. `mssql_state_repository.py` read methods

