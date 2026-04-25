# Mini HAIOSA Agentathon Workflow

## Goal

Build a miniature version of HAIOSA in 3 hours using sample Amazon data, multiple agents, and a closed-loop state pipeline.

The demo should show:

1. sample Amazon signals arriving
2. state/history being built
3. agents analyzing the state
4. agents generating decisions/recommendations
5. a final orchestrator returning a business-ready outcome

This is a demo system, but the structure should still resemble an industry-grade architecture so it can be extended later.

---

## Product Definition

Mini HAIOSA is a multi-agent decision system for Amazon operations.

Input:

- sample Amazon raw data
- optional historical snapshots

Core processing:

- normalize sample inputs
- build daily state records
- append history
- infer business conditions
- generate recommendations
- summarize recommended actions

Output:

- current state registry
- history registry
- exception/recommendation queue
- final operator summary for the user

---

## What We Will Not Build In The 3-Hour Version

To stay realistic, the hackathon version should not attempt:

- full warehouse ingestion
- heavy DQ framework
- live Amazon API integrations
- advanced ML models
- causal inference
- autonomous actuation back into Amazon
- complex frontend beyond a simple demo UI or structured output

We will use deterministic logic, lightweight orchestration, and sample data that still mirrors the real HAIOSA loop.

---

## System Outcome

The final outcome of the mini system should answer:

- What is the current state of the ASIN/SKU/campaign?
- What changed versus prior snapshots?
- What issues or opportunities exist?
- What should the business do next?
- Why is that recommendation being made?

---

## Recommended Demo Scope

Keep the MVP focused on 3 entity levels:

1. `ASIN`
2. `SKU`
3. `CAMPAIGN`

Keep the state dimensions aligned to the initial 7-metric HAIOSA-inspired state layer:

1. `demand_health`
2. `ad_efficiency`
3. `inventory_health`
4. `pricing_margin_health`
5. `listing_health`
6. `promotion_health`
7. `marketplace_position`

Recommended label scale for every state metric:

1. `CRITICAL`
2. `AT_RISK`
3. `STABLE`
4. `STRONG`
5. `LEADING`

Keep the final outcome categories aligned to the initial decisioning layer:

1. `SCALE`
2. `PROTECT`
3. `REDUCE_SPEND`
4. `PAUSE`
5. `FIX_LISTING`
6. `RESTOCK`
7. `INVESTIGATE`
8. `PROMOTE`

---

## Multi-Agent Architecture

The architecture should use two layers of agents:

### Macro Agents

These own major stages of the workflow.

1. `Signal Ingestion Agent`
   - reads sample raw data
   - standardizes field names
   - prepares snapshot payloads

2. `State Builder Agent`
   - computes metrics like CTR, CPC, CVR, ROAS, ACOS
   - converts raw signals into state rows
   - writes current state and history

3. `State Analyst Agent`
   - reads state rows
   - determines health labels per dimension
   - detects important changes from prior day/history

4. `Recommendation Agent`
   - maps state conditions to actions
   - produces rationale, confidence, and expected impact

5. `Executive Summary Agent`
   - turns all outputs into a final operator summary
   - prepares demo-ready narrative

6. `Control Tower Agent`
   - acts as the system conductor
   - coordinates stage handoffs
   - enforces shared contracts between agents
   - preserves run-level traceability

### Micro Agents

These are specialized helper agents used by the macro agents.

1. `Ads Metrics Agent`
   - computes spend, clicks, orders, sales efficiency metrics

2. `Inventory Agent`
   - computes stock level, weeks of cover, stockout risk

3. `Economics Agent`
   - estimates margin health using sample price and cost

4. `Listing Health Agent`
   - scores content completeness and suppression/listing issues

5. `Promotion Agent`
   - evaluates whether promotions are helping demand without harming margin

6. `Marketplace Position Agent`
   - scores rank, competitive posture, and buy-box style signals in the synthetic dataset

7. `Transition Agent`
   - compares today vs previous snapshot
   - highlights improving/deteriorating states

8. `Action Policy Agent`
   - applies business rules to generate actions

9. `Narrative Agent`
   - generates short human-readable business explanations

---

## Agent Interaction Model

Use a central orchestrator pattern.

```text
Sample Data
  -> Control Tower Agent
  -> Signal Ingestion Agent
  -> State Builder Agent
     -> Ads Metrics Agent
     -> Inventory Agent
     -> Economics Agent
     -> Listing Health Agent
     -> Promotion Agent
     -> Marketplace Position Agent
  -> State Analyst Agent
     -> Transition Agent
  -> Recommendation Agent
     -> Action Policy Agent
     -> Narrative Agent
  -> Executive Summary Agent
```

Important design choice:

- macro agents own workflow stages
- micro agents own narrow business logic
- all agents should exchange structured JSON-like payloads
- no agent should directly depend on UI formatting

That makes the design extensible and production-friendly.

---

## Core Data Model

For the hackathon version, keep the data model simple but extensible.

### 1. Raw Input Table

`amazon_raw_signals`

Suggested columns:

- `snapshot_date`
- `asin`
- `sku`
- `campaign_id`
- `campaign_name`
- `impressions`
- `clicks`
- `spend`
- `orders`
- `sales`
- `inventory_units`
- `price`
- `unit_cost`
- `content_score`
- `suppressed_flag`

### 2. Current State Table

`amazon_current_state`

Suggested columns:

- `snapshot_date`
- `entity_type`
- `entity_id`
- `asin`
- `sku`
- `campaign_id`
- `ctr`
- `cpc`
- `conversion_rate`
- `roas`
- `acos`
- `inventory_units`
- `weeks_of_cover`
- `margin_estimate`
- `demand_health`
- `ad_efficiency`
- `inventory_health`
- `pricing_margin_health`
- `listing_health`
- `promotion_health`
- `marketplace_position`
- `overall_state`
- `confidence_score`

### 3. History Table

`amazon_state_history`

Same shape as current state, append-only by `snapshot_date`.

### 4. Recommendation Table

`amazon_recommendations`

Suggested columns:

- `snapshot_date`
- `entity_type`
- `entity_id`
- `recommended_action`
- `priority`
- `confidence_score`
- `reason_code`
- `evidence`
- `expected_impact`

### 5. Transition Table

`amazon_state_transitions`

Suggested columns:

- `snapshot_date`
- `entity_type`
- `entity_id`
- `dimension`
- `prior_label`
- `current_label`
- `direction`
- `change_summary`

---

## End-to-End Workflow

### Stage 1: Create Sample Data

Build a small but expressive synthetic dataset covering 7 to 14 days.

Include cases like:

- healthy ASIN with good ROAS and strong inventory
- high-spend wasteful campaign
- strong demand but low inventory
- good ads but poor margin
- good margin but poor listing health
- promo-led growth with weak profitability
- competitive pressure despite acceptable sales
- improving entity
- deteriorating entity

Purpose:

- make transitions visible
- make recommendations obvious
- let the agents show reasoning

### Stage 2: Ingestion

The `Signal Ingestion Agent` loads sample CSV or JSON and converts it into a canonical shape.

Output:

- standardized raw snapshot records

### Stage 3: State Build

The `State Builder Agent` invokes specialized micro agents to compute:

- traffic metrics
- ad efficiency metrics
- inventory metrics
- margin estimate
- listing score
- promotion-health score
- marketplace-position score

Then it assigns dimension labels and writes:

- current state
- history

### Stage 4: State Analysis

The `State Analyst Agent` reads current state plus previous history and determines:

- which entities are healthy
- which entities are deteriorating
- which entities require business attention

The `Transition Agent` generates per-dimension changes.

### Stage 5: Recommendation Generation

The `Recommendation Agent` maps state patterns into actions.

Examples:

- low ROAS + high spend -> `REDUCE_SPEND`
- stockout risk + demand strong -> `RESTOCK`
- content weak + traffic strong -> `FIX_LISTING`
- healthy efficiency + healthy inventory + healthy margin -> `SCALE`
- healthy asset with rising competitive pressure -> `PROTECT`
- demand growth supported by acceptable promo economics -> `PROMOTE`
- conflicting states across dimensions -> `INVESTIGATE`

Each recommendation must contain:

- action
- reason code
- evidence
- confidence
- short natural-language explanation

### Stage 6: Final Executive Output

The `Executive Summary Agent` generates:

- top risks
- top opportunities
- recommended actions
- short business summary

This is the demo layer the judges should see.

---

## Scalable Architecture Principles

Even for the hackathon version, use these principles:

### 1. Separation of concerns

- ingestion separate from scoring
- scoring separate from policy
- policy separate from summary generation

### 2. Typed schemas

- define shared payload contracts for all agent inputs/outputs
- avoid free-form text between internal stages

### 3. Append-only history

- always preserve previous state snapshots
- never overwrite history

### 4. Stateless agents, stateful storage

- agents should compute
- tables/files should store memory

### 5. Deterministic core, optional AI wrapper

- keep business logic rule-based for reliability
- use LLM-style summarization only for explanations and narrative

### 6. Easy component replacement

- later you can replace sample CSV ingestion with real connectors
- later you can replace simple rules with ML scoring
- later you can replace file/db storage with warehouse tables

### 7. Event-oriented orchestration

- every stage should emit a structured artifact
- every agent should consume explicit upstream outputs
- the flow should support replay and stage-level replacement

### 8. Audit-first recommendationing

- every final action must trace back to state metrics and evidence
- every recommendation should be reproducible from stored state artifacts

### 9. Human-in-the-loop readiness

- keep recommendation generation separate from execution
- produce approval-ready action payloads even if the MVP stops before actuation

---

## Recommended Repository Structure

```text
mini-haiosa/
  data/
    raw/
    processed/
  docs/
  src/
    agents/
      macro/
      micro/
    orchestrator/
    models/
    pipelines/
    policies/
    storage/
    utils/
  app/
  tests/
```

Suggested ownership:

- `agents/macro`: stage-level orchestrating agents
- `agents/micro`: specialized logic agents
- `models`: typed schemas
- `policies`: recommendation rules
- `storage`: current/history/recommendation persistence
- `app`: CLI or simple UI/demo layer

---

## 3-Hour Build Plan

### Hour 1: Foundations

Build:

- sample dataset
- folder structure
- typed models
- ingestion pipeline
- state/history storage contract

Deliverable by end of hour:

- sample data successfully loaded
- current state rows generated

### Hour 2: Agent Logic

Build:

- macro agents
- micro agents
- state scoring
- transition detection
- recommendation mapping

Deliverable by end of hour:

- recommendations generated from sample history

### Hour 3: Demo Layer

Build:

- final orchestrator
- executive summary generator
- simple CLI/UI/dashboard output
- polished example scenarios

Deliverable by end of hour:

- full end-to-end demo from sample input to final recommendation summary

---

## Absolute MVP For The Hackathon

If time gets tight, implement only this:

1. sample CSV input
2. one orchestrator
3. seven state-metric micro agents
4. current state generation
5. history generation
6. recommendations generation
7. one final summary screen/output

This is enough to clearly demonstrate:

- memory
- state reasoning
- multi-agent collaboration
- final business decisioning

---

## Demo Story For Judges

The best story is:

1. We simulated Amazon operational data for multiple products and campaigns over time.
2. Our agents convert raw performance signals into a state registry with memory.
3. Specialized agents analyze ads, inventory, margin, listing health, promotion health, and marketplace position.
4. A recommendation agent turns those states into business actions with evidence and confidence.
5. The final orchestrator produces an operator-ready summary, which is the miniature version of HAIOSA.

One-line pitch:

```text
We built a miniature HAIOSA: an agentic Amazon operating system that transforms raw marketplace signals into memory, state, transitions, and decision-grade actions.
```

---

## Recommended Build Order Right Now

Execute in this exact order:

1. define the sample data schema
2. create 7 to 14 days of sample records
3. define shared state/recommendation models
4. build ingestion agent
5. build state builder + metric micro agents
6. build transition agent
7. build recommendation agent
8. build executive summary output
9. polish one strong demo scenario

---

## Practical Recommendation

For the hackathon, optimize for:

- clean architecture
- visible agent collaboration
- strong final recommendation output
- believable sample data

Do not optimize for:

- perfect data accuracy
- too many dimensions
- too many entities
- too many agents doing overlapping work

The winning version is the one that is simple, coherent, and obviously extensible into the full HAIOSA vision.

---

## Industry-Grade Workflow Notes

To avoid a generic hackathon feel, the system should present itself as a compact operating system, not a chain of prompts.

That means:

- one control tower orchestrator
- explicit contracts between agents
- append-only historical memory
- evidence-backed recommendationing
- auditable action payloads
- clean separation between analysis and action

The experience should feel closer to a decision fabric for Amazon operations than to a normal "agentic workflow" demo.
