# Mini HAIOSA — 2 Minute Feature Walkthrough Script

A mechanism-by-mechanism explanation of what is happening inside the system. The viewer should leave understanding how every AI feature actually works, not just what it looks like.

Total runtime: 120 seconds. Word budget: about 310 words at 155 words per minute. Voiceover over screen recording.

---

## Section 1 — Intake and canonical state (0:00 to 0:15)

**Visual:** CSV file opens. Rows fly into a pipeline. They land grouped by `snapshot_date x ASIN x campaign x target`. Counter shows `15,120 rows. 4,200 entity-day snapshots.`

**Voiceover:**

> The Signal Ingestion Agent reads the canonical CSV, casts every field into typed Python, and hands off to the State Builder Agent. The builder aggregates raw rows into entity-day snapshots at three grains: ASIN, SKU, and Campaign. Additive fields like spend and units sum up. Context fields like price and content scores are carried forward.

---

## Section 2 — Derived metrics (0:15 to 0:27)

**Visual:** Inside one snapshot card, derived fields populate one by one. `ROAS. ACOS. CVR. days_of_cover. stockout_risk. contribution_margin_pct. freshness_score.`

**Voiceover:**

> From those snapshots the system computes operational metrics deterministically. ROAS, ACOS, conversion rate, days of cover, stockout risk, contribution margin after fees and ad cost per unit, and a freshness score derived from how stale each source feed is.

---

## Section 3 — Seven specialized scoring agents (0:27 to 0:50)

**Visual:** Seven agent nodes light up in parallel: Demand Health, Ad Efficiency, Inventory Health, Pricing and Margin Health, Listing Health, Promotion Health, Marketplace Position. Each emits a score, a label, a confidence, a direction, and an evidence string.

**Voiceover:**

> The State Analyst Agent dispatches seven specialized micro agents in parallel. Each one scores its dimension on a one-to-five scale using band thresholds calibrated to Lush Decor economics. Demand uses unit ratio, traffic share, organic rank, and cart rate. Ad Efficiency uses ROAS, ACOS, conversion, and budget pacing. Inventory uses days of cover, stockout risk, lead time, and inbound support. Pricing weights margin at seventy percent, with a hard cap when contribution turns negative. Listing collapses to critical the moment suppression triggers. Every score becomes a label from CRITICAL to LEADING, plus a confidence from feed freshness, plus a direction from the prior day delta, plus a one-line evidence string.

---

## Section 4 — Guardrails (0:50 to 1:05)

**Visual:** A weighted overall score forms by combining the seven dimensions. Then guardrail caps fire. A red `margin_critical` flag appears, the score drops, the label changes from STRONG to AT_RISK.

**Voiceover:**

> The seven scores combine into a weighted overall score, where inventory and margin carry more weight than promotion. Then guardrails fire. Negative margin caps the overall at two point one. Inventory critical caps at two point two. Suppression caps at two point two. Every cap attaches a flag to the entity, and those flags travel with every downstream artifact.

---

## Section 5 — Transition detection (1:05 to 1:18)

**Visual:** Two consecutive day cards side by side. The Transition Agent diffs them per dimension. Where the label changed or the score moved by zero point five or more, an event is emitted with magnitude and direction.

**Voiceover:**

> The Transition Agent walks the entity history and compares each day to the previous day, dimension by dimension. If the label changes or the score moves by zero point five or more, it emits a transition event tagged minor, moderate, or major, and labeled favorable or unfavorable.

---

## Section 6 — Action Policy (1:18 to 1:38)

**Visual:** A decision tree fires top-down. `FIX_LISTING. RESTOCK. PAUSE. INVESTIGATE. REDUCE_SPEND. PROMOTE. PROTECT. SCALE.` First match wins.

**Voiceover:**

> The Action Policy Agent applies a strict priority order against the latest state. Listing critical with live demand becomes FIX_LISTING. Inventory critical with strong demand becomes RESTOCK. Ad efficiency critical with real spend becomes PAUSE. Margin or promotion critical becomes INVESTIGATE. Weak ROAS at meaningful spend becomes REDUCE_SPEND. Healthy active promotion with strong margin becomes PROMOTE. Slipping marketplace with stable economics becomes PROTECT. And only when nothing breaks and margin clears five percent does the system allow SCALE.

---

## Section 7 — Narrative and evidence (1:38 to 1:50)

**Visual:** The Narrative Agent stitches the dimension evidence strings into a one-line rationale. The recommendation card finalizes with action, priority, confidence, reason code, impacted dimensions, and rationale.

**Voiceover:**

> The Narrative Agent then converts the structured signals into a one-line operator rationale, joined to the raw dimension evidence. Every recommendation carries action, priority, confidence, a reason code, the impacted dimensions, and a human-readable explanation.

---

## Section 8 — Hybrid execution (1:50 to 2:00)

**Visual:** Architecture frame. Left column: deterministic core in cyan. Right column: LLM control plane in amber. Arrows show models reasoning over structured state but never replacing it.

**Voiceover:**

> Today the core runs deterministically for trust and audit. The prompt library and model routing for every agent is already wired in, so the LLM control plane can take over orchestration, narrative, and operator dialogue without touching the business truth layer.

---

## Production notes

- **Pacing:** Sections 3 and 6 are the heaviest. Slow down by ten percent when reading them. Speed back up on Sections 1, 2, and 8.
- **On-screen text:** Mirror the technical terms exactly as spoken. ROAS, ACOS, days_of_cover, contribution_margin_pct, FIX_LISTING, RESTOCK, PAUSE, etc. Mismatches between voice and screen kill credibility.
- **Visual rule:** Every voiceover claim should be visible on screen the moment it is spoken. If the system says it computes contribution margin, the formula or the value must appear.
- **No animation flourishes that slow the explanation.** This script is dense. Keep transitions hard cuts.

---

## Optional 30 second compression

Drop Sections 1, 2, 7, 8. Keep:

- Seven scoring agents (10 seconds)
- Guardrails (8 seconds)
- Transition detection (5 seconds)
- Action Policy priority ladder (7 seconds)

That preserves the four mechanisms that make the product feel real.
