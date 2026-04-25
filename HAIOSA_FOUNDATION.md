# HAIOSA Foundation

## North Star

HAIOSA is the Helix AI Operating System for Amazon 1P. It is not a dashboard, chatbot, or single AI model. It is a closed-loop, AI-native decision system for Lush Decor's Amazon business.

The system should continuously:

```text
Sense -> Estimate -> Infer -> Decide -> Act -> Learn
```

Its business purpose is:

```text
Revenue growth + margin protection + operating leverage
```

HAIOSA must optimize the Amazon 1P business as a whole, not ads in isolation.

## Core Principle

Every recommendation or action must consider the combined state of:

- Sales and demand
- Advertising performance
- Inventory and availability
- Pricing and promotions
- Listing and content health
- SKU economics and margin
- Chargebacks, allowances, and operational leakage
- Purchase orders, replenishment, and fulfillment constraints

A campaign may look efficient by ROAS, but HAIOSA should know whether the SKU is profitable, stocked, content-ready, and strategically worth pushing.

## Transformation Roadmap

### Crawl: State Intelligence OS

Goal: create a unified, decision-grade picture of the Amazon business at SKU, ASIN, campaign, promo, and sub-channel level.

The Crawl phase should build a machine-readable business state layer, not just reports.

Key outputs:

- Canonical SKU/ASIN/UPC identity layer
- Unified sales, ads, inventory, promo, content, and economics signals
- SKU-level state classification
- Current risks and opportunities
- Leadership-visible operating picture

Example states:

- Growth-ready
- Inventory-constrained
- Margin-risk
- Content-blocked
- Ad-waste
- Promo-candidate
- Operational-leakage-risk

### Walk: Decision Intelligence OS

Goal: interpret the current state and generate ranked, explainable recommendations.

Each recommendation should answer:

```text
What should be done?
Why should it be done?
What evidence supports it?
What is the expected impact?
What constraints or risks exist?
What priority and confidence does it have?
```

Example recommendations:

- Shift budget toward healthy, profitable, available SKUs
- Reduce or pause spend when inventory, margin, or content conditions are weak
- Harvest converting search terms
- Add negative targets for waste
- Flag budget-constrained campaigns
- Recommend content fixes where listing health limits conversion
- Recommend promo actions only when margin and inventory guardrails pass

### Run: Autonomous Optimization OS

Goal: execute selected low-risk, high-frequency actions within business guardrails.

Initial autonomy should be bounded and human-governed.

Possible actions:

- Bid adjustments
- Negative targeting
- Budget protection for healthy campaigns
- Pause or reduce spend when inventory or listing conditions create risk
- Escalate replenishment or content issues instead of pushing demand

Run should only expand after the system has proven data quality, recommendation quality, and operating trust.

## Minimum System Components

### Data Sources / Signals

Amazon 1P sales, ads, inventory, pricing, promotions, content, purchase orders, chargebacks, allowances, forecasts, and operations.

### Feature Engineering + Ontology

Normalizes fragmented data into a common model for SKU, ASIN, campaign, promo, inventory state, economics state, content state, recommendation, action, and outcome.

### State Estimators

Infer the current condition of the business, rather than only displaying raw metrics.

### World Model

The internal representation of how Amazon 1P behaves for Lush Decor. It should learn relationships between demand, ads, inventory, content, promos, pricing, margin, and operations.

### Causal Inference Layer

Separates true drivers from coincidental correlation. It should help determine whether performance changes were caused by ads, inventory, promo, content, seasonality, pricing, or other factors.

### Decision Policy Layer

Turns state, predictions, constraints, and business objectives into recommended actions.

### Guardrails Layer

Prevents harmful optimization. Core guardrails include:

- Margin floors
- Inventory and weeks-of-cover thresholds
- Promo conflict rules
- Content readiness requirements
- Budget limits
- Channel health constraints
- Human approval requirements by risk level

### Contextual Bandits

Future layer for sequential optimization under uncertainty, such as bid levels, budget allocation, promo variants, content tests, and action prioritization.

### Actuation Layer

Agents that translate approved decisions into Amazon channel actions or internal workflow actions.

### Feedback Loop + Learning Agents

Evaluate what happened after recommendations and actions. Update state estimation, decision policies, and the world model over time.

## Existing Data Backbone

The current database can support the Crawl foundation.

Priority sources:

- `product_identifier_bridge`: canonical UPC/SKU/ASIN identity
- `salesAllData` and daily sales tables: demand, revenue, units, returns, ASP
- `advertisementsMerged`: campaign, ad group, spend, clicks, ACOS, ROAS, attributed sales
- `promotionsMerged` and promo/coupon tables: promo windows, discount depth, promo context
- `LDSKULandedCostForQuoting`: landed cost and product cost context
- `chargebacksMergedMaster`: vendor and operational cost leakage
- Inventory tables: availability, sellable inventory, inbound units, stockout risk
- Forecast tables: expected demand and future risk
- Purchase order tables: replenishment, PO status, ETA, fulfillment constraints
- Catalog/content tables: title, bullet, listing, and content-readiness signals
- PPM, allowances, MAP/MSRP, and margin tables: true SKU economics

## First Build Focus

The first real milestone should be:

```text
Build the HAIOSA State Intelligence OS:
a SKU-level Amazon 1P business state layer that unifies sales, ads, inventory,
promotions, content, operations, and economics, then surfaces priority risks
and opportunities for leadership and operators.
```

Initial build sequence:

1. Create canonical SKU/ASIN/UPC ontology.
2. Define semantic views for sales, ads, promo, inventory, forecast, PO, content, and economics.
3. Build SKU-level state classification.
4. Add evidence for every state label.
5. Define early guardrail rules.
6. Expose the current state through a cockpit/API.
7. Add ranked recommendations only after the state layer is trusted.

## Non-Negotiables

- Do not build HAIOSA as a normal dashboard.
- Do not optimize advertising without inventory, margin, content, and operational context.
- Do not use mock or prototype numbers as business truth.
- Do not automate actions until guardrails, evidence, and auditability exist.
- Every recommendation must carry evidence, priority, confidence, and constraints.
- Every executed action must feed a learning loop.
