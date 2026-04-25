# Mini HAIOSA Pipeline Validation Report

## Validation Scope

This report reflects the latest corrected dry run after:

- recalibrating guardrails and scoring
- rebalancing the input source
- introducing a healthy promo cohort
- removing weak-margin noise from the restock scenario

Validated input:

- [amazon_input_source_28d_15120.csv](/Users/cashify/Desktop/Lyzr%20Agent/data/raw/amazon_input_source_28d_15120.csv:1)

Validated outputs:

- [current_state.csv](/Users/cashify/Desktop/Lyzr%20Agent/data/processed/current_state.csv:1)
- [state_history.csv](/Users/cashify/Desktop/Lyzr%20Agent/data/processed/state_history.csv:1)
- [state_transitions.csv](/Users/cashify/Desktop/Lyzr%20Agent/data/processed/state_transitions.csv:1)
- [recommendations.csv](/Users/cashify/Desktop/Lyzr%20Agent/data/processed/recommendations.csv:1)
- [executive_summary.json](/Users/cashify/Desktop/Lyzr%20Agent/data/processed/executive_summary.json:1)

## Dry Run Result

The pipeline executes successfully end to end on the corrected source.

Run summary:

- raw rows: `15,120`
- aggregated snapshots: `4,200`
- state records: `4,200`
- latest current-state rows: `150`
- transition events: `1,344`
- latest recommendations: `106`

Entity coverage on latest date:

- `30` ASIN records
- `30` SKU records
- `90` CAMPAIGN records

## Current Action Mix

Latest action distribution:

- `RESTOCK: 20`
- `PAUSE: 20`
- `FIX_LISTING: 20`
- `INVESTIGATE: 22`
- `REDUCE_SPEND: 3`
- `SCALE: 12`
- `PROMOTE: 8`
- `PROTECT: 1`

Scenario alignment:

- `scale_ready -> SCALE`
- `inventory_constrained -> RESTOCK`
- `wasteful_spend -> PAUSE`
- `listing_recovery -> FIX_LISTING`
- `promo_margin_pressure -> INVESTIGATE`
- `promo_ready -> PROMOTE`
- `competitive_decline -> INVESTIGATE / REDUCE_SPEND / PROTECT`

## What Is Now Correct

### 1. Unsafe growth is blocked

Previous problem:

- negative-margin entities could still receive `SCALE`

Current result:

- `negative_margin_scaled = 0`

Effect:

- scale actions now only occur on entities with healthy economics and no blocking guardrails

### 2. Listing issues surface correctly

Current result:

- `listing_health` now produces meaningful downside states
- `FIX_LISTING` now appears with `20` recommendations

Effect:

- listing-recovery entities are no longer mislabeled as healthy

### 3. Promotions now separate healthy from unhealthy promo behavior

Current result:

- unhealthy promo entities remain in `promo_margin_pressure` and route to `INVESTIGATE`
- healthy promo entities now exist in `promo_ready` and route to `PROMOTE`
- `PROMOTE = 8` on the latest run

Effect:

- the system now demonstrates both sides of promotion decisioning, which is important for the demo story

### 4. Restock outcomes are no longer contaminated by margin-watch noise

Previous problem:

- some `RESTOCK` outputs still carried `margin_watch`

Current result:

- `restock_margin_watch_count = 0`

Effect:

- the restock scenario is now cleanly driven by inventory constraints, not accidental weak economics

### 5. Executive summary transition counts are accurate

Current result:

- [executive_summary.json](/Users/cashify/Desktop/Lyzr%20Agent/data/processed/executive_summary.json:1) reports `transition_count = 26`
- latest-date transition count in [state_transitions.csv](/Users/cashify/Desktop/Lyzr%20Agent/data/processed/state_transitions.csv:1) matches the summary

## Current Output Quality

Latest overall-state mix:

- `STRONG: 33`
- `STABLE: 58`
- `AT_RISK: 59`

This is now a believable operating-state distribution:

- healthy entities remain visible
- unstable entities are not washed upward
- risk-heavy scenarios degrade clearly

## Remaining Notes

### 1. `PROTECT` is still low-volume

Current count:

- `PROTECT: 1`

Interpretation:

- this is acceptable for now
- most competitive-decline cases also have weak economics, so `INVESTIGATE` or `REDUCE_SPEND` is the right call
- if you want more `PROTECT` examples for demo variety, the input source should include a few competitive-defense cases with healthy economics

### 2. The current system is semantically much healthier than before

The important change is not only that the pipeline runs.

The important change is that the final outcomes now match the business logic:

- healthy entities scale
- inventory-constrained entities restock
- listing-broken entities fix listing
- wasteful spend pauses
- unhealthy promos investigate
- healthy promos promote

## Bottom Line

The major pipeline issues are fixed.

The current workflow now behaves like a decision system rather than a mechanically successful demo:

- unsafe scale is blocked
- state labels are more faithful
- action coverage is broader and more credible
- input scenarios produce the intended final outcomes

This is a strong base for the next step, whether that is:

- API exposure
- frontend integration
- or wiring live LLM agents on top of the deterministic core
