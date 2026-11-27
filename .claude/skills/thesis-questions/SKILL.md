---
name: thesis-questions
description: Use when thesis-drain asks for operator decisions.
category: research
---

Operator half of thesis-drain. Reads queue state and surfaces ONLY the decisions agents cannot make — thesis approval/defer, priority rank, holdout approval, pre-registration signature. Asks via 4-option multiple choice (a = recommended). Operator responds "1a 2c 3b...", skill applies to TASKS.md and records in research/DECISIONS-LOG.md.

## Process

1. **Read state:** TASKS.md (owner, status, holdout), thesis-drain.log (where worker stopped), INDEX.md + LESSONS.md (history), DECISIONS-LOG.md (no repeats), PLAN-alt-signals.md (queue).
2. **Ask questions:** Thesis approval/defer, priority, holdout open/defer, pre-registration, purchased data, stopping rule, economic premise. Grouped by theme, blocking-first. Up to 100 questions, four options each, (a) = recommendation.
3. **Apply answers:** Maps response to TASKS.md change (status, owner, holdout, rank). Pre-registration signature only on explicit "sign" — records sha256 + date in `.signature`. Holdout: write "holdout: approved" only when answer says so.
4. **Record:** Append to research/DECISIONS-LOG.md (date, question, answer, change).

## Never

- Do NOT run search, holdout, or test — that is the worker's job.
- Do NOT fabricate "approve all" — each thesis decides alone.
- Do NOT re-ask questions from earlier rounds (check DECISIONS-LOG.md).

## Output

One line per decision, then "Next task the worker will pick: T-NNN. Ready to run."
