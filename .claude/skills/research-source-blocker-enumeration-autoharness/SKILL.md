---
name: research-source-blocker-enumeration-autoharness
category: research
description: Use when a data source has multiple independent blockers.
---

When a source is blocked on multiple independent axes (legal, technical, infrastructure), enumerate each blocker as a separate operator decision point instead of collapsing to one all-or-nothing verdict.

This enables the operator to decide and resolve each axis independently, make incremental progress, and route each decision to the right stakeholder without false dependencies.

**Example (debenture vetting, 2026-11-28):**

debentures.com.br has three independent blockers: ANBIMA-free rates hold only 5 business days (legal terms), B3 Cetip trade-rights status is unclear (data-rights verification), and the site announced shutdown with no date (infrastructure risk).

Instead of "debentures blocked", enumerate as three separate decisions: (1) ask ANBIMA for terms clarification, (2) verify B3 data-rights with engineering, (3) assess shutdown-date risk and decide acceptance threshold.

**How to apply:**
- Record each blocker separately in research/DEBENTURES-FACTS.md (or equivalent evidence file)
- Log each as a distinct decision in research/DECISIONS-LOG.md
- Register the source in keranos/docs/blocked-sources.md with decision-pending state on each axis
- Let the operator decide each axis independently (maybe solve #2, defer #1, accept #3 risk)

**Outcome:** Operator decision velocity increases; no blocker is false all-or-nothing.
