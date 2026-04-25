# Mini HAIOSA Demo Script

Total target: 4 minutes plus Q&A. Built for a single presenter with the web app on screen.

---

## One-line pitch (memorize)

`Mini HAIOSA is an AI operating system for Amazon decisions. It turns raw marketplace signals into memory, state, transitions, and decision-grade actions, with evidence and guardrails behind every recommendation.`

---

## Slide 1: Hook (15 seconds)

**On screen:** Hero / landing page of the web app. Tagline visible.

**Say:**

> Every Amazon brand sees activity. Almost none can tell whether the activity is profitable, sustainable, or worth scaling.
>
> The team behind Lush Decor lives in spreadsheets. By the time someone notices that a campaign is burning margin or a hot SKU is about to stock out, the damage is already done.
>
> So we built Mini HAIOSA. Not a dashboard. An operating system.

---

## Slide 2: The problem in one sentence (20 seconds)

**On screen:** A simple visual showing fragmented sources (ads, sales, inventory, pricing, promo, content) feeding a confused operator.

**Say:**

> Amazon decisions today are broken across three axes. Data is fragmented across ads, inventory, pricing, promotions, and content. SKU economics are invisible at the moment of decision. And the response loop is human, manual, and slow.
>
> The result is that ad ROAS looks great while contribution margin is bleeding, or a SKU goes out of stock while a campaign keeps spending against it.
>
> Our hypothesis is simple. Treat the Amazon channel as a system. Sense it. Estimate its state. Decide. Learn.

---

## Slide 3: The system in one diagram (30 seconds)

**On screen:** Agent orchestration view. Show the macro agent flow lighting up:

`Signal Ingestion -> State Builder -> State Analyst -> Recommendation -> Executive Summary`

with the seven micro agents fanning out under State Analyst.

**Say:**

> Mini HAIOSA runs a closed loop across five macro agents and nine micro agents.
>
> Raw signals come in. The Signal Ingestion Agent normalizes them. The State Builder Agent aggregates to ASIN, SKU, and Campaign grain and computes derived economics like ROAS, ACOS, days of cover, and contribution margin.
>
> Then the State Analyst Agent dispatches seven specialized micro agents in parallel. One scores demand. One scores ad efficiency. One scores inventory. One scores pricing and margin. One scores listing health. One scores promotion. One scores marketplace position.
>
> Their outputs flow into the Recommendation Agent, which selects an action under business guardrails. The Executive Summary Agent turns the run into an operator-ready briefing.
>
> Every stage emits a structured artifact. Every action traces back to evidence.

---

## Slide 4: The seven state dimensions (20 seconds)

**On screen:** State registry view. Show one entity card with the seven-pill state strip lit up across CRITICAL, AT_RISK, STABLE, STRONG, LEADING.

**Say:**

> The seven dimensions are not vanity metrics. They are the seven independent ways an Amazon SKU can win or lose.
>
> A SKU can have leading demand and a critical listing. It can have strong ad efficiency and an at-risk margin. We refuse to collapse those into a single ROAS number, because that is exactly the mistake that destroys profitable growth.
>
> Each dimension produces a score, a label, a confidence, a direction, and human-readable evidence. That is the substrate the rest of the system reasons over.

---

## Slide 5: The live walkthrough (60 seconds)

**On screen:** Switch through the four control-tower surfaces in order. Pause on each for ten seconds.

### A. Hero KPIs and state donut

**Say:**

> Twenty-eight days of data. Thirty ASINs, thirty SKUs, ninety campaigns. One hundred fifty live entities. One hundred and six prioritized actions on the latest day.
>
> At a glance, fifty-nine entities are at risk, fifty-eight are stable, thirty-three are strong. That mix is real, not flattering, because the guardrails are doing their job.

### B. Action center

**Pause on a `SCALE` card and a `PAUSE` card side by side.**

**Say:**

> Here is the system telling Lush what to do next.
>
> This SKU has aligned demand, efficient ads, healthy margin, and no inventory issues. The system says scale. Click into it: you see the exact ROAS, the exact margin, the dimension scores, and a one-line rationale.
>
> Right next to it is a SKU where paid spend is destroying value. Same evidence model. The action is pause. No model is allowed to recommend scale on a SKU that fails margin or inventory or listing guardrails.

### C. Timeline and transitions

**Pause on a transition event.**

**Say:**

> The system has memory. It compares today against the trailing window and surfaces what changed and why.
>
> This entity was stable yesterday on listing health. Today it dropped to at-risk. The evidence is in the card. That is how an operator catches a regression in seconds instead of next week.

### D. Agent orchestration

**Say:**

> And here is the part that judges always ask about. The agents are real. Macro agents own stages. Micro agents own narrow business logic. Every stage emits a structured artifact. The execution is auditable end to end.

---

## Slide 6: Why this is not a generic agentic demo (30 seconds)

**On screen:** Three-column visual: Deterministic Core / LLM Control Plane / Guardrails.

**Say:**

> A lot of agentathon projects are a chain of prompts. We deliberately did not build that.
>
> Mini HAIOSA is hybrid. The deterministic core handles ingestion, scoring, transitions, and guardrails. That is the trust layer. It is reproducible, auditable, and cannot be hallucinated away.
>
> The LLM control plane handles orchestration reasoning, evidence synthesis, narrative explanation, and operator conversation. The prompt library is already wired in [agentic/prompt_library.py](src/mini_haiosa/agentic/prompt_library.py) with model routing for each agent role.
>
> Models reason over state. Deterministic layers protect correctness. That is the industry-grade shape.

---

## Slide 7: Guardrails moment (20 seconds)

**On screen:** Pull up an entity that has strong ROAS but a margin guardrail flag.

**Say:**

> One thing I want to highlight. This entity has a beautiful ROAS. Most ad tools would tell you to spend more.
>
> Our system flags it. The contribution margin is negative. The overall state is capped. The action is investigate, not scale.
>
> That single behavior, refusing to optimize ROAS in isolation, is the entire reason HAIOSA exists.

---

## Slide 8: Roadmap and what is next (20 seconds)

**On screen:** Crawl / Walk / Run roadmap visual.

**Say:**

> Today we are at Crawl. State intelligence with ranked recommendations.
>
> Next is Walk. Causal and uplift modeling, contextual bandits, demand forecasting. We replace heuristic scoring with learned scoring while keeping the same contract.
>
> Then Run. Bounded autonomous actuation back into Amazon Ads, with human-in-the-loop approval and full rollback. Same agents, same guardrails, more autonomy.
>
> The architecture does not change. Only the depth of intelligence behind each agent changes.

---

## Slide 9: Close (15 seconds)

**On screen:** Back to hero. Tagline.

**Say:**

> So that is Mini HAIOSA.
>
> Raw signals come in. Memory and state come out. Decisions follow with evidence. Guardrails make sure the system is never optimizing for the wrong thing.
>
> Not a dashboard. A decision substrate for Amazon.
>
> Happy to take questions.

---

## Q&A: Likely judge questions and crisp answers

**Q: Are the agents real or are you just calling functions?**

> Today the agents are deterministic Python with structured contracts. The prompt library and model routing for each agent role are already in the repo. We chose this order on purpose. The hard part of an agentic system is not the model call. It is the state, memory, and guardrails the model has to reason over. We built the substrate first so the LLM control plane can be wired in without breaking auditability.

**Q: Why not just use ChatGPT to look at the data?**

> Because a free-form LLM cannot guarantee that a recommendation is consistent with margin floors, inventory thresholds, or content readiness. Our deterministic core enforces those rules. The LLM only reasons within the envelope we allow.

**Q: How does it scale to real Lush data?**

> The contract at every stage is grain agnostic. The current run handles fifteen thousand rows on CSV. The same pipeline can target a warehouse. Ingestion is the only stage that changes.

**Q: How do you know the recommendations are right?**

> Two answers. First, every recommendation carries evidence and confidence and is reproducible from the stored artifacts. Second, the validation report shows the action mix tracks the synthetic scenarios we designed. Inventory-constrained entities get restock. Wasteful spend pauses. Listing-broken SKUs get fix listing. Healthy promotions get promote. We can show that mapping live.

**Q: What is the moat?**

> The state and decision substrate. Anyone can prompt a model. Almost nobody has built the seven-dimension state layer, the transition memory, the guardrail-aware action policy, and the evidence trail behind it. Once that exists, swapping models or adding new actions is the easy part.

**Q: How long did this take?**

> The architecture was scoped against the full HAIOSA vision. The mini implementation, including the seven micro agents, the guardrails, the recommendation policy, and the dashboard payload, was built in the agentathon window. The web frontend integrates against the same payload contract.

---

## Demo dry-run checklist

Run the night before. Five minutes.

- API server running on `http://127.0.0.1:8090`
- `POST /api/input/run` returns success in under ten seconds
- `GET /api/output/dashboard` returns the full payload
- Frontend connected and pointing at the local API
- Each of the four web surfaces loads cleanly
- One SCALE entity, one PAUSE entity, one RESTOCK entity, one FIX_LISTING entity, one PROMOTE entity identified for live click-through
- One transition event with clear before/after labels identified
- One guardrail-flagged entity identified for the "high ROAS, capped state" moment
- Backup screenshots of every surface saved locally in case the live run fails

---

## Speaker rules

- No filler words. If you lose your place, pause.
- Never say "basically" or "kind of".
- Point at the screen with the cursor, not your finger.
- Read the numbers off the screen, not from memory. It is more credible.
- If a judge interrupts, answer their question first, then return to the script.
- Do not apologize for anything. Demo bugs are the demo.

---

## Backup elevator pitch (60 seconds, if cut short)

> Mini HAIOSA is a hybrid multi-agent operating system for Amazon decisions.
>
> Raw marketplace data goes in. Five macro agents and nine micro agents convert it into a seven-dimension state for every SKU, ASIN, and campaign, with full memory of how that state changed over time.
>
> A guardrail-aware policy then produces ranked actions like scale, restock, pause, fix listing, and promote, each with evidence, confidence, and a one-line rationale.
>
> The deterministic core gives it trust and auditability. The LLM control plane gives it intelligence and operator dialogue.
>
> It is a decision substrate, not a dashboard, and it is the foundation for an autonomous Amazon operating system.
