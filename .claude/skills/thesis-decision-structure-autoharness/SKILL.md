---
name: thesis-decision-structure-autoharness
description: Use when recording thesis research methodology decisions.
category: research
---

Document methodology choices (holdout splits, signal redesigns, forward-test scope) with these elements to prevent projection/measurement confusion and surface operational constraints.

## Structure

- **Problem statement:** What grid size / time span / data coverage is currently blocking thesis work, and why.
- **Options table:** Each option with what changes, metric impact (MDE), and cost. Mark empirical vs. estimated explicitly — "measured 0.12 at 30 dates" vs. "estimate, not run", never conflate.
- **Data facts:** Operational constraints discovered — broken data sources (ToS, rate limits, auth walls, staleness with date), missing ground-truth (file absent, prices end DATE, missing % rows). Pin to source.
- **Recommendation:** Which option protects evidence (no post-holdout-read tuning, no post-freeze spec changes). Do not hide tradeoffs.
- **Operator boundary:** Mark AGUARDA-OP with choices that belong to operator alone (money, paid data, public announcement). Operator decides; agent recommends.
- **Decision log:** DECISIONS-LOG.md entry records decision ID, every tool integrated, every file touched, and every task queued with next step.

Write the decision doc after empirical tools run, before code lands. The structure forces the boundary between measured and optional to surface visibly, preventing future sessions from treating projections as fact.
