# PREREG-<id>: <question in one line> (frozen <date>, before any join of signal and return)

## Question

## Universe (a rule, not a hand pick)

## Signal
- Definition:
- Point-in-time rule: the value a trader could read on the event date. Name the source version.

## Event dates (evidence, not a schedule)

| Period | Earliest archived evidence it was public | Source (capture URL, file metadata) |
|---|---|---|

If a period has no evidence, drop it or use the latest plausible date. Never use an offset from a schedule.

## Return
- Window, entry price (open or close of which day), exit.
- Total return: dividends, bonus issues and splits inside the window. Benchmark and whether it reinvests dividends.
- Drop rules.

## Scoring (fixed now)
- Statistic, null (company-block permutation and Fama-MacBeth Newey-West), sidedness, threshold.
- Multiple-testing count: other tests on the same data family, and the corrected threshold.
- Verdict rules: PASS / FAIL / INCONCLUSIVE, with the minimum event count.

## Report only

## Limits fixed now
