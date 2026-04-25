# Mini HAIOSA Web App PRD

## Product Name

Mini HAIOSA Control Tower

## Product Intent

Build a visually striking web application that presents Mini HAIOSA as an Amazon decision operating system.

The app should not feel like a spreadsheet dashboard or a generic analytics admin panel.

It should feel like:

- a control tower
- a state engine
- a living system with memory
- an AI operating layer for Amazon decisioning

The design language should feel premium, cinematic, and intentional.

## Primary Goal

The web app should help a judge, operator, or stakeholder understand three things within the first minute:

1. raw marketplace signals are entering the system
2. agents convert those signals into state and memory
3. the system produces decision-grade actions with evidence

## Demo Objective

The app is a demo-facing product surface for the hackathon.

It must clearly showcase:

- sample Amazon data ingestion
- state registry creation
- state transitions over time
- agent collaboration
- final recommendations and business actions

## User Types

### 1. Judge / Investor / Viewer

Needs:

- immediate visual clarity
- strong wow factor
- quick understanding of the product story

### 2. Operator / Analyst

Needs:

- evidence-backed state interpretation
- ability to inspect why an action was recommended
- view current state, trend, and transitions

### 3. Internal Team

Needs:

- a presentable control surface for demos
- a structure that can later evolve into a real internal tool

## Product Story

The app should tell this story:

1. Signals arrive from Amazon-like sources.
2. The system stores current state and historical memory.
3. Specialized agents score seven operating dimensions.
4. Transition logic detects what changed.
5. The decision layer produces prioritized actions.
6. The control tower summarizes what the business should do next.

## Core UX Principle

Design for narrative flow, not just utility.

The UI should guide the viewer from:

`signals -> state -> transitions -> actions -> confidence`

This should feel like a journey through the operating system.

## Information Architecture

The web app should have 5 main surfaces.

### 1. Landing / Hero Control Tower

Purpose:

- establish visual identity
- explain what Mini HAIOSA is
- immediately show the live operating-system concept

Sections:

- hero headline
- one-line product pitch
- animated signal-to-decision visual
- quick metric strip
- CTA to enter the control tower

Suggested headline:

`The AI Operating System for Amazon Decisions`

Suggested subheadline:

`Mini HAIOSA turns raw marketplace signals into memory, state, transitions, and decision-grade actions.`

### 2. State Registry View

Purpose:

- show current system state across entities
- make the seven state metrics legible

Must show:

- entity cards or table rows for ASIN/SKU/CAMPAIGN
- overall state
- seven state metrics
- confidence score
- latest recommendation

The seven state metrics must be exactly:

1. `demand_health`
2. `ad_efficiency`
3. `inventory_health`
4. `pricing_margin_health`
5. `listing_health`
6. `promotion_health`
7. `marketplace_position`

Recommended visualization:

- horizontal radar alternative using segmented bars
- or seven-pill state strip per entity
- or a radial state signature if done cleanly

Avoid cluttered tables as the default first impression.

### 3. Timeline / State Transitions View

Purpose:

- make historical memory visible
- show how states evolved over time

Must show:

- daily snapshots across 7 to 14 days
- state changes per entity
- improving vs deteriorating direction
- notable transition events

Recommended visualization:

- timeline with transition markers
- stream or ribbon chart by state dimension
- event cards for critical changes

Key feeling:

The user should feel the system remembers and reasons over time.

### 4. Agent Orchestration View

Purpose:

- make the multi-agent architecture visible
- help judges understand why this is an agentic system and not just a dashboard

Must show:

- macro agents
- micro agents
- stage-by-stage flow
- current run status or simulated run progress

Recommended agent groups:

- `Control Tower Agent`
- `Signal Ingestion Agent`
- `State Builder Agent`
- `State Analyst Agent`
- `Recommendation Agent`
- `Executive Summary Agent`

Micro agents:

- `Ads Metrics Agent`
- `Inventory Agent`
- `Economics Agent`
- `Listing Health Agent`
- `Promotion Agent`
- `Marketplace Position Agent`
- `Transition Agent`
- `Action Policy Agent`
- `Narrative Agent`

Recommended visualization:

- node graph
- swimlane pipeline
- animated orchestration board

This screen should feel alive.

### 5. Recommendations / Action Center

Purpose:

- present final outcomes in a business-ready form
- make the system feel useful, not just analytical

The final outcomes must be exactly:

1. `SCALE`
2. `PROTECT`
3. `REDUCE_SPEND`
4. `PAUSE`
5. `FIX_LISTING`
6. `RESTOCK`
7. `INVESTIGATE`
8. `PROMOTE`

Each recommendation card should include:

- entity
- action
- priority
- confidence
- key evidence
- short rationale
- impacted dimensions

Recommended layout:

- large ranked action cards
- clear color semantics by action type
- compact evidence tags
- optional drill-down drawer

## Key Screens and Components

### A. Hero Signal Strip

Shows:

- active entities
- critical alerts
- recommendation count
- average confidence
- improving vs deteriorating split

### B. Entity State Card

Shows:

- entity name
- entity type
- overall health
- seven metric states
- latest transition
- recommended action

### C. Transition Event Card

Shows:

- dimension changed
- prior label
- current label
- direction
- why it changed

### D. Agent Run Card

Shows:

- agent name
- role
- input artifact
- output artifact
- run status

### E. Action Card

Shows:

- final outcome
- evidence summary
- confidence score
- expected impact

## UX Behavior

The app should support two modes:

### 1. Guided Demo Mode

This is the default mode for the hackathon.

Flow:

- animated landing
- transition into orchestration flow
- reveal state registry
- reveal timeline
- reveal action center

This mode should feel theatrical and controlled.

### 2. Explore Mode

Allows:

- filtering by entity
- filtering by action type
- inspecting state transitions
- opening recommendation details

## Visual Direction

The design should be bold and memorable.

Direction:

- premium control-room aesthetic
- layered panels
- strong typography
- subtle motion
- non-flat background treatment
- color system driven by state severity and action intent

Suggested look:

- deep graphite / carbon base
- electric cyan or teal for system intelligence
- amber for watch states
- red-orange for critical states
- soft off-white text

Avoid:

- generic admin templates
- plain white dashboards
- purple AI gradients
- default Tailwind-demo aesthetics

## Motion Guidance

Use motion deliberately.

Recommended motion:

- signal pulses entering the system
- staged reveal of agent flow
- timeline transitions on filter changes
- subtle glow or sweep on active recommendation cards

Avoid excessive bouncing or gimmicky microinteractions.

## Data Requirements

Frontend should assume the backend exposes structured data for:

### Current State

- entities
- seven state metrics
- overall state
- confidence
- latest recommendation

### State History

- per-day metric values
- prior/current labels
- transition direction

### Recommendations

- action
- evidence
- confidence
- priority
- impacted entity

### Agent Runs

- stage name
- agent name
- status
- timestamps
- artifacts in/out

## Functional Requirements

The web app must support:

1. View current state for all tracked entities.
2. View the seven state metrics for each entity.
3. View historical changes over time.
4. View transition events.
5. View multi-agent orchestration flow.
6. View ranked recommendations.
7. Filter by entity type and action type.
8. Open a detailed view for any recommendation.

## Non-Functional Requirements

The app should be:

- responsive on desktop and laptop first
- acceptable on mobile for quick demo viewing
- fast with local sample data
- modular enough to connect to real APIs later

## Suggested Frontend Stack

Recommended:

- `Next.js` or `React`
- `TypeScript`
- `Tailwind CSS` only if customized heavily
- `Framer Motion` for scene transitions
- `Recharts`, `Visx`, or custom SVG for timeline/state visuals

If the teammate wants speed:

- `Next.js + TypeScript + Tailwind + Framer Motion + Recharts`

But the UI must still look custom.

## Suggested Page Structure

1. `/`
   - hero
   - system story
   - enter control tower CTA

2. `/control-tower`
   - top metric strip
   - orchestration panel
   - current state registry
   - recommendation highlights

3. `/timeline`
   - history and transition exploration

4. `/actions`
   - ranked recommendation center

Optional:

5. `/entity/[id]`
   - detailed entity drill-down

## API Contract Expectations

Even if backed by mock JSON for now, frontend should code against stable contracts.

Suggested endpoints:

- `GET /api/state/current`
- `GET /api/state/history`
- `GET /api/state/transitions`
- `GET /api/recommendations`
- `GET /api/agents/runs`

## Success Criteria

The web app is successful if:

1. a new viewer understands the product story in under 60 seconds
2. the multi-agent system feels real and legible
3. the seven state metrics are clearly visible
4. the final actions feel evidence-backed and useful
5. the visual experience feels premium and memorable

## Handoff Notes For Frontend Teammate

Priority order:

1. build the hero and control-tower shell
2. build the state registry cards
3. build the recommendation center
4. build the orchestration visualization
5. build the timeline/transitions view

If time is tight:

- prioritize design quality over feature count
- ship one polished flow instead of five half-finished screens
- make the action center and orchestration views especially strong

## Final Creative Direction

This should feel like:

- Palantir for Amazon operations
- an AI-native command center
- a memory-driven decision engine

It should not feel like:

- a BI dashboard
- a CRUD admin tool
- a generic analytics template
