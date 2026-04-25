# HAIOSA Vision

## Purpose

HAIOSA is the Helix AI Operating System for Amazon 1P. Its purpose is to turn Lush Decor's Amazon operation from a manual, fragmented, review-driven process into a continuously learning decision system.

The system should improve Amazon-channel growth while preserving or improving Lush profitability. It should help the team distinguish healthy growth from growth that damages margin, inventory position, or channel health.

HAIOSA is not an ads pipeline alone. Ads are an important sensing layer, but decisions must also consider SKU economics, inventory, pricing, promotions, content quality, 1P/3P context, reorder dynamics, and operational constraints.

## Current Problem

The current Amazon operating model is constrained by:

- Fragmented data across Amazon, ads, inventory, finance, promotions, and operations
- Weak SKU-level profitability visibility
- Slow review and response cycles
- Manual spreadsheet interpretation
- Delayed insight generation
- Incomplete root-cause diagnosis
- Limited understanding of what truly drives reorder, scale, and support within Amazon
- Dependence on experienced people to manually interpret the business

The result is that teams can see activity, but cannot always tell whether growth is profitable, sustainable, or worth scaling.

## Target State

The target state is a tighter Amazon operating model where:

- Growth is managed at SKU and subchannel level
- SKU economics are visible and trusted
- High-priority issues surface early
- The team can explain what is happening and why
- Spend and attention move toward SKUs with the best combined revenue and profit potential
- Recommendations are generated consistently, with evidence and constraints
- Approved actions feed a learning loop
- The system improves decision quality and speed over time

At the highest level, HAIOSA should run this loop:

```text
Observe the world -> Form a belief -> Choose an action -> Observe the result -> Update the belief -> Choose again
```

## Operating Loop

The HAIOSA decision loop is:

```text
Sense -> Estimate State -> Predict / Infer -> Decide -> Recommend / Act -> Evaluate -> Learn
```

Business translation:

```text
Collect Amazon signals -> understand current SKU/channel condition -> estimate likely outcomes
-> choose the best action under constraints -> review or execute -> measure result -> improve the system
```

## Pipeline Components

### 1. Data Ingestion and Normalization

This layer ingests and standardizes the raw signals needed to understand Amazon performance.

Minimum sources:

- Amazon ads data
- Sales and order data
- Inventory and supply data
- Pricing and promotion data
- Finance, cost, and margin data
- Content quality data
- 1P/3P channel context
- Operational data such as chargebacks, allowances, purchase orders, and fulfillment constraints

The purpose is to create canonical entities the rest of the system can reason over:

- SKU
- ASIN
- Campaign
- Ad group
- Target
- Search term
- Inventory state
- Content state
- Pricing state
- Promotion state
- Channel state

This is mainly data engineering and semantic modeling, not heavy ML. Modeling here should be limited to entity resolution, taxonomy normalization, anomaly detection, missing-data handling, and feed-quality scoring.

### 2. Feature and State Layer

This layer turns raw data into the current picture of the business.

It should estimate the state of each decision unit, including SKU, ASIN, campaign, keyword, target, search term, and subchannel.

Important state dimensions:

- Margin profile
- Inventory availability
- Stockout risk
- Conversion rate
- Traffic quality
- Content readiness
- Price competitiveness
- Channel model
- Recent momentum
- SKU fit
- Search discoverability
- Reorder dynamics
- Decision velocity

Example state outputs:

- Inventory risk score
- Content health score
- Margin-at-risk score
- Keyword relevance score
- Buy-box instability risk
- Stockout probability
- Demand spike alert
- SKU health label

This layer prevents ad metrics from driving action in isolation. A keyword may look attractive by clicks or attributed sales, but still be unattractive if margin is weak, inventory is constrained, or channel economics are deteriorating.

### 3. Learning / World Model Layer

This layer forms the system's current hypothesis about how Amazon behaves for Lush.

It estimates likely outcomes such as:

- Expected CTR
- Expected CPC
- Expected conversion rate
- Expected revenue
- Expected contribution margin
- Expected stockout risk
- Reorder likelihood
- Support likelihood in 1P
- Economic value of investing behind a SKU, target, or campaign

The world model should support belief updating. It starts with priors about SKU classes, keyword classes, campaign types, inventory conditions, and channel behavior, then updates those beliefs as new evidence arrives.

This matters because Amazon is noisy, partially observed, and non-stationary. HAIOSA must account for uncertainty around content, price, inventory, promo effects, reorder drivers, and platform behavior that Lush cannot fully control.

### 4. Causal and Uplift Layer

This layer separates true incremental value from observed correlation.

It should answer questions like:

- Did increased ad spend drive incremental sales or capture demand that already existed?
- Did a content improvement actually lift conversion?
- Did a promo create profitable incremental volume or pull demand forward?
- Did better in-stock position improve reorder continuity?
- Did price or promo depth change demand materially?

Useful model families:

- Uplift models
- Elasticity models
- Causal inference models
- Experiment readouts

This layer is critical because raw attributed revenue can overstate value and cause the system to fund growth that weakens margin.

### 5. Decision Policy Layer

This layer turns the learned state of the world into recommended actions.

Near-term decisions:

- Harvest a search term
- Add a negative target
- Raise, lower, or hold a keyword bid
- Flag a campaign as budget constrained
- Expand or protect budget for healthy demand
- Throttle a SKU because inventory, content, or economics do not support more demand
- Escalate inventory, content, or economics issues instead of increasing spend

The policy must optimize for Lush's real objective:

```text
Improve Amazon top-line sales while preserving or improving Lush profitability,
subject to inventory, pricing, channel, data, and operating constraints.
```

### 6. Guardrail and Business-Rules Layer

This layer prevents locally attractive but globally bad decisions.

Core guardrails:

- Margin floors
- Inventory thresholds
- Weeks-of-cover thresholds
- Stockout-risk limits
- Content-readiness checks
- 1P/3P channel constraints
- Buy-box and channel-health constraints
- Promo conflict checks
- Budget limits
- Escalation logic
- Human approval for higher-risk actions

No model should be allowed to optimize purely for clicks, raw sales, attributed revenue, or ROAS without checking economic and operational reality.

### 7. Recommendation and Experiment Layer

This layer produces structured recommendations and controlled experiments before full automation.

Each recommendation should include:

- Action
- Reason code
- Evidence
- Expected impact
- Confidence
- Constraint status
- Approval status
- Outcome tracking

High-value initial recommendation types:

- Search-term harvest suggestions
- Negative-target suggestions
- Bid-change suggestions
- Budget-opportunity flags
- SKU throttling warnings
- Inventory-risk escalations
- Content-remediation recommendations

Important experiment areas:

- Promo elasticity
- Content uplift
- Availability improvement
- Assortment focus
- Amazon economics improvement
- 1P vs 3P strategy comparison
- Faster review cadence

This layer builds organizational trust and sharpens decision logic before autonomy.

### 8. Actuation Layer

This is the eventual control surface. It translates approved decisions into actions inside Amazon Ads and related workflows.

Possible actions:

- Campaign bid edits
- Campaign budget edits
- Target additions
- Negative-target additions
- Search-term harvest execution
- Budget protection
- SKU throttling
- Internal tickets or escalations for inventory, content, pricing, or finance issues

Actuation must sit downstream of learning, policy, and guardrails. The goal is not a faster media robot. The goal is a bounded operating system that acts quickly only when evidence and constraints support action.

### 9. Feedback and Evaluation Layer

Every recommendation and action should produce learning.

This layer evaluates:

- Expected vs observed outcome
- Commercial impact
- Margin impact
- Inventory impact
- KPI health
- Confidence accuracy
- Model drift
- Reporting latency
- Issue detection time
- Action closure rate
- Manual effort reduction

Outputs from this layer should update the feature layer, world model, policy layer, and guardrails.

## Model Stack

HAIOSA should be built as a stack of model types, not one model.

| Stage | Objective | Model Types |
| --- | --- | --- |
| Data ingestion and normalization | Unify fragmented data into canonical entities | Entity resolution, mapping rules, deterministic reconciliation, anomaly detection, imputation, field-quality scoring |
| Feature and state layer | Estimate current business condition | Rule-based scoring, probabilistic state estimation, anomaly detection, short-term forecasting, classification |
| Learning / world model | Predict likely outcomes under current conditions | Supervised prediction, Bayesian models, hierarchical models, time-series models, demand forecasting |
| Causal and uplift layer | Estimate true incremental impact | Uplift modeling, elasticity modeling, causal inference, experiment analysis |
| Recommendation / decision support | Convert knowledge into ranked actions | Classification, ranking, rule-augmented decision models |
| Online policy / learning | Learn better actions over time | Contextual bandits first, constrained reinforcement learning later |
| Guardrails and governance | Keep optimization safe | Rule-based constraints, risk scoring, confidence calibration, action-failure prediction |
| Actuation | Translate decisions into channel actions | Optimization solvers, policy engines, pacing logic, action-selection logic |
| Feedback and evaluation | Learn from results and monitor quality | Experiment readouts, attribution, drift detection, calibration, error decomposition |

## Recommended Build Order

### Phase 1: Foundations

Build the useful recommendation engine quickly.

Scope:

- Data normalization
- Feature and state scoring
- Supervised prediction
- Recommendation classification
- Rule-based guardrails
- Human review workflow

### Phase 2: Learning Depth

Improve robustness and decision quality.

Scope:

- Bayesian and hierarchical models
- Causal and uplift models
- Ranking models
- Better demand and inventory forecasting
- Better economics-aware recommendation logic

### Phase 3: Adaptive Policy

Start bounded agentification.

Scope:

- Contextual bandits
- Policy evaluation
- Controlled auto-execution in narrow, low-risk lanes
- Strong approval and rollback workflows

### Phase 4: Full Operating Intelligence

Move toward portfolio-level optimization where justified.

Scope:

- Constrained reinforcement learning
- Portfolio-level budget optimization
- Integrated cross-lever decisions across ads, pricing, promotions, inventory, and content
- Expanded actuation under mature guardrails

## First Build

Do not start with full autonomy.

The first build should focus on:

1. A clean read-only sensing layer that unifies Amazon ads data, SKU-level economics where available, inventory state, and core channel-performance signals.
2. A recommendation engine around high-value decision types: search-term harvest, negative-target suggestions, bid-change suggestions, and budget-opportunity flags.
3. A review workflow where the team can inspect recommendations, approve or reject them, attach reason codes, and learn from outcomes.

This fits the current maturity: partial visibility, fragmented ownership, slow response loops, and heavy dependence on manual interpretation.

## Success Criteria

HAIOSA is working when Lush can:

- See Amazon performance at SKU and subchannel level
- Understand not only what is happening, but why it is happening
- Detect high-priority issues earlier
- Distinguish profitable growth from margin-damaging growth
- Allocate spend and attention toward the best combined top-line and profitability opportunities
- Review recommendations with evidence, confidence, and guardrail status
- Act faster on high-confidence opportunities and risks
- Learn from every recommendation and action
- Reduce manual analysis and improve decision consistency

## Bottom Line

The Lush Amazon pipeline is a layered learning-and-decision system.

It should sense the channel, estimate business state, predict outcomes, identify true incremental drivers, recommend the next best actions under business guardrails, support human review, eventually actuate approved actions, and learn from results.

The first high-value layers are:

- State estimation
- Supervised prediction
- Recommendation classification
- Rule-based guardrails
- Human review and feedback

Then HAIOSA can mature into causal learning, contextual bandits, bounded actuation, and eventually full operating intelligence.
