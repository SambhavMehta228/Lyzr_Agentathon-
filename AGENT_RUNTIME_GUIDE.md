# Mini HAIOSA Agent Runtime Guide

## Current Truth

Right now the workflow is agent-structured but not yet live-model-backed.

That means:

- the pipeline is modular and split into macro and micro agents
- each agent owns a narrow responsibility
- data moves through explicit artifacts and typed records
- the current execution layer is deterministic Python, not live LLM calls

This is why the system already behaves like an operating system, but it is not yet a fully model-routed agent stack.

## How Data Moves Between Agents

The current flow is:

`input CSV -> Signal Ingestion Agent -> State Builder Agent -> State Analyst Agent -> Recommendation Agent -> Executive Summary Agent`

### 1. Signal Ingestion Agent

File:

[signal_ingestion_agent.py](/Users/cashify/Desktop/Lyzr%20Agent/src/mini_haiosa/agents/macro/signal_ingestion_agent.py:1)

Input:

- [amazon_input_source_28d_15120.csv](/Users/cashify/Desktop/Lyzr%20Agent/data/raw/amazon_input_source_28d_15120.csv:1)

Output:

- typed raw signal rows

What it does:

- loads the canonical CSV
- casts fields into proper types
- returns normalized raw rows for the next stage

### 2. State Builder Agent

File:

[state_builder_agent.py](/Users/cashify/Desktop/Lyzr%20Agent/src/mini_haiosa/agents/macro/state_builder_agent.py:1)

Input:

- typed raw signal rows

Output:

- aggregated entity-day snapshots for `ASIN`, `SKU`, and `CAMPAIGN`

What it does:

- groups raw rows by entity and date
- sums additive metrics
- carries forward contextual fields
- derives base operational metrics like `roas`, `acos_pct`, `days_of_cover`, `content_score`, and `contribution_margin_pct`

### 3. State Analyst Agent

File:

[state_analyst_agent.py](/Users/cashify/Desktop/Lyzr%20Agent/src/mini_haiosa/agents/macro/state_analyst_agent.py:1)

Inputs:

- aggregated entity-day snapshots
- trailing history window

Output:

- state history records
- transition events

What it does:

- invokes seven micro agents
- scores:
  - `demand_health`
  - `ad_efficiency`
  - `inventory_health`
  - `pricing_margin_health`
  - `listing_health`
  - `promotion_health`
  - `marketplace_position`
- applies overall guardrails
- generates per-dimension transitions against prior state

### 4. Recommendation Agent

File:

[recommendation_agent.py](/Users/cashify/Desktop/Lyzr%20Agent/src/mini_haiosa/agents/macro/recommendation_agent.py:1)

Inputs:

- latest current-state records

Output:

- structured action recommendations

What it does:

- evaluates the policy order
- selects actions like `SCALE`, `RESTOCK`, `PAUSE`, `FIX_LISTING`, `INVESTIGATE`, `REDUCE_SPEND`, `PROMOTE`, and `PROTECT`
- adds rationale and evidence

### 5. Executive Summary Agent

File:

[executive_summary_agent.py](/Users/cashify/Desktop/Lyzr%20Agent/src/mini_haiosa/agents/macro/executive_summary_agent.py:1)

Inputs:

- current state
- recommendations
- latest transitions

Output:

- [executive_summary.json](/Users/cashify/Desktop/Lyzr%20Agent/data/processed/executive_summary.json:1)

What it does:

- composes the latest business snapshot
- summarizes risks, opportunities, counts, and action mix

## What Models Are We Using Right Now

Current answer:

- no live model calls are wired into the execution path yet

The current system is using:

- deterministic Python agents
- rule-based scoring
- explicit guardrails
- structured outputs

This is why the system is stable and auditable, but it also means the “agent” concept is architectural right now, not yet model-runtime-based.

## So How Can This Be An Agentathon Project

The honest answer is:

- right now it is an agentic operating system architecture
- it is not yet a fully LLM-executed multi-agent runtime

That is still valuable because the core decision substrate is the hard part:

- the state layer
- the memory layer
- the transition layer
- the guardrails
- the action policy

To make it fully agentathon-grade, we should run a hybrid model:

### Deterministic Decision Plane

Keep deterministic:

- ingestion contract
- aggregation
- state scoring
- guardrails
- action safety rules

### LLM Control Plane

Use models for:

- orchestration reasoning
- evidence synthesis
- explanation generation
- action narrative
- operator conversation
- scenario simulation

That is the industry-grade shape:

- models reason over state
- deterministic layers protect correctness

## Recommended Models

If we wire live model calls next, this is the routing I recommend:

### `Control Tower Agent`

- recommended model: `gpt-5.4`
- role: orchestration, escalation, run-level reasoning

### `Signal Ingestion Agent`

- recommended model: `gpt-5.4-mini`
- role: messy-feed normalization, schema reconciliation, anomaly explanation
- note: deterministic loading should remain the default path

### `State Analyst Agent`

- recommended model: `gpt-5.4-mini`
- role: narrative interpretation over structured state, not raw scoring replacement

### `Recommendation Agent`

- recommended model: `gpt-5.4`
- role: explanation-rich action generation constrained by guardrails and structured outputs

### `Executive Summary Agent`

- recommended model: `gpt-5.4-mini`
- role: short high-signal operator summary

### `Narrative Agent`

- recommended model: `gpt-5.4-mini`
- role: concise human-readable rationale generation

## Prompt Library

The prompt library now lives here:

[prompt_library.py](/Users/cashify/Desktop/Lyzr%20Agent/src/mini_haiosa/agentic/prompt_library.py:1)

It includes:

- exact agent roles
- recommended models
- system prompts
- input contracts
- output contracts

## Prompt Quality Principle

The prompts are designed with one rule:

models should never replace the business truth layer

They should:

- interpret
- synthesize
- explain
- route

They should not:

- invent metrics
- bypass guardrails
- override deterministic state when structured evidence disagrees

## Current Best Positioning

The cleanest way to present this in the agentathon is:

`Mini HAIOSA is a hybrid multi-agent operating system.`

More specifically:

- the deterministic core gives it trust, memory, and auditability
- the LLM control plane gives it intelligence, communication, and agentic interaction

That is a much stronger story than using only prompts with no business substrate.
