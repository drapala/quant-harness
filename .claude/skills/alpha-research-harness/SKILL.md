---
name: alpha-research-harness
description: Use when encoding research: rules, gates, holdout.
category: research
---

When a research finding survives initial evidence, encode the methodology as a harness: rules extracted from each failure case, lessons grounded in evidence, audit axes that catch each failure class, templates that freeze the spec before looking at results, a scorer that logs every attempt, and a research index.

Structure:
- **AGENTS.md** — one rule per failure the research overcame.
- **LESSONS.md** — failure case, impact, and how the rule prevents it.
- **axes/** — audit scripts: (1) pre-registration (spec frozen, sha256 recorded before results examined), (2) look-ahead (are event dates real publication dates?), (3) stats validity (p-values model dependence, practical costs included), (4) concentration robustness (leave-one-out company sensitivity, sector bootstrap, winsorize-at-different-tails, does the effect rest on outliers?), (5) blind replication (rebuild from spec alone, reconcile event-by-event).
- **templates/** — PROTOCOL.md (structure), SURVIVORS.md (frozen spec), PREREG.md (requires evidence).
- **lib/** — scorer that logs every attempt and locks holdout sample.
- **research/INDEX.md** — all tests with verdicts.

Load-bearing invariant: holdout sample is read-only and locked by hash until final verification. Search ledger documents every attempt. Survivors frozen BEFORE any hypothesis result examined. Forward test continuous (daily); fishing rate-limited by holdout budget (few verifications per year).