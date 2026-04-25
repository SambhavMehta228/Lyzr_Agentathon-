# Phase 1 System Design: Current State Registry

## 1. Objective

Build a machine-readable, decision-oriented Current State Registry for Amazon operations at Lush Decor. The registry must support:

- human visibility via dashboards and exception views
- analyst/operator decision support
- future agentification through a stable state interface

This is not a broad reporting schema. It is an operating-state substrate.

## 2. Scope

Phase 1 covers:

- schema contract for `current`, `history`, and `exceptions`
- refreshable state materialization pipeline
- baseline derived flags and confidence/freshness handling
- production-grade module architecture in `src/`
- professional logging and data quality controls

Out of scope for this phase:

- full autonomous policy execution
- constrained RL and advanced causal optimization loops
- direct campaign mutation in Amazon APIs

## 3. Grain Strategy

Primary v1 grain:

```text
sku_id x channel_model x campaign_id x target_id x snapshot_date
```

Operational decision:

- `target_id` is required in the table contract.
- if source data does not provide target granularity, pipeline writes sentinel `target_id='UNSPECIFIED_TARGET'` and normalized `target_type='UNKNOWN'`.
- this keeps one stable table shape while allowing campaign-level fallback.

## 4. Data Stores

Three core tables:

- `amazon_current_state_registry`: one active row per grain
- `amazon_state_registry_history`: append-only snapshots
- `amazon_state_exceptions`: actionable exception records

Design intent:

- `current` is query-efficient for dashboards and decision services
- `history` supports transitions, RCA, and model training
- `exceptions` supports queue-based operations

## 5. System Architecture

```mermaid
flowchart LR
    A[Source Connectors] --> B[Normalization + Canonical Mapping]
    B --> C[Feature + State Build]
    C --> D[Derived Flags + Confidence + Freshness]
    D --> E[Data Quality Validation]
    E --> F[Materialize Current]
    E --> G[Append History]
    E --> H[Generate Exceptions]
    F --> I[Dashboards + Analyst Views]
    F --> J[Decision Services]
    G --> K[State Transition Analytics]
    H --> L[Operational Queue]
```

## 6. Step-by-Step Build Sequence

### Step 1: Contract first

Implement DDL and field dictionary before transform logic.

Outputs:

- SQL migration for three tables
- enum set and required-field policy
- uniqueness and non-null constraints at grain

### Step 2: Pipeline skeleton

Implement stepwise pipeline with explicit stage boundaries:

1. extract source signals
2. build registry rows
3. compute derived fields
4. run DQ checks
5. materialize current
6. append history
7. generate exceptions

### Step 3: Baseline business logic

Implement deterministic v1 derivations:

- `budget_pressure_flag`
- `economic_health_flag`
- `inventory_health_flag`
- candidate flags
- `manual_review_flag`
- `data_freshness_status`
- `state_confidence_score`

### Step 4: Operational readiness

Add production logging and run summaries:

- stage start/end
- input/output row counts
- DQ failures
- stale/missing counts
- exception counts by severity/type

## 7. Module Architecture (`src/`)

```text
src/heliosa/
  config/
  domain/
  derivations/
  logging/
  orchestration/
  pipeline/
    steps/
  storage/
```

Responsibilities:

- `config`: settings and runtime constants
- `domain`: enums and typed row models
- `derivations`: business rule derivations and scoring
- `logging`: standardized run/stage logging
- `orchestration`: pipeline entrypoints
- `pipeline`: flow coordination and step implementations
- `storage`: SQL templates and repository interface

## 8. Data Quality Controls

Hard checks:

- no nulls in required identity fields
- no duplicate active rows at grain in current table
- valid enum values
- freshness classification for source-dependent fields

Soft checks:

- confidence downgrade when required signals missing
- exception generation for stale critical fields

Failure handling policy:

- fail fast on hard checks
- continue with warnings for soft checks where allowed

## 9. Derived Logic Contract (v1)

- `budget_pressure_flag`: true when `budget_spent_to_date / budget_daily >= threshold`
- `economic_health_flag`: classify by margin/contribution thresholds
- `inventory_health_flag`: classify from in-stock + weeks-of-cover + stockout risk
- `harvest_candidate_flag`: relevance + volume + economics pass
- `negative_candidate_flag`: irrelevant or persistent waste behavior
- `manual_review_flag`: low confidence, stale data, or conflicting signals

Thresholds remain in config, not hardcoded in steps.

## 10. Refresh Cadence

- intraday: media pacing fields (`impressions`, `clicks`, `spend`, budget pacing)
- daily: orders, sales, conversion, inventory and listing health, candidate flags
- weekly: economics fields where daily finance refresh is unavailable

Pipeline implementation supports partitioned date runs for backfills and replays.

## 11. Logging and Observability

Every run emits:

- `pipeline_run_id`
- `snapshot_date`
- stage-level row counts
- stage duration
- DQ summary
- exception summary

Log tone and content requirements:

- clean, professional, high-signal
- explicit progress status
- explicit failure context

## 12. Initial Repository Deliverables

1. SQL migration for state tables
2. architecture-aligned package structure
3. pipeline skeleton with deterministic derivation stubs
4. run entrypoint for current-state materialization
5. design doc and field contract references

## 13. Next Implementation Actions

Immediate next coding tasks after this architecture commit:

1. implement repository adapter for selected warehouse (read sources + write state tables)
2. implement field-level mappings from available Lush source tables
3. implement v1 thresholds in config
4. run one date-partitioned dry run and validate DQ output
5. connect `current` table to first exception/dashboard consumers

