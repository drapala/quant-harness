# PREREG-<id>: <question in one line> (frozen <date>, before any join of signal and return)

## Question

## Universe (a rule, not a hand pick)

## Signal
- Definition:
- Point-in-time rule: the value a trader could read on the event date. Name the source version.
- Unstructured text / LLM extraction (if used, AGENTS rule 12): exact model ID, frozen prompt + schema (sha256 snapshot),
  entity/date masking rules (company name, ticker, CNPJ, dates, subsidiaries), and deterministic decoding settings.
  No unmasked document may reach an LLM trained after the event window.

## Event dates (evidence, not a schedule)

| Period | Earliest archived evidence it was public | Source (capture URL, file metadata) |
|---|---|---|

If a period has no evidence, drop it or use the latest plausible date. Never use an offset from a schedule.

## Return
- Window, entry price (open or close of which day), exit.
- Horizon: name it and why. A new event thesis defaults to 21 to 63 trading days, so its forward read completes in
  months. Use 12 months only for a slow trait, and say that its forward read waits a year (LESSON 23).
- Total return: dividends, bonus issues and splits inside the window. Benchmark and whether it reinvests dividends.
- Drop rules.

## Missing inputs (LESSON 22: unknown is never zero)
- Run `lib/return_state.py` on the built panel. For each state that is not `complete` (`truncated`,
  `dividends_unknown`, `missing`), fix now: drop with a named counter, or keep in a marked branch.
- The primary uses the rule fixed here. Report the read with and without the non-complete rows.

## Power (run before signing, signal side only)
- `uv run -q --with numpy --with scipy python lib/power.py <signal panel> --company .. --period .. --signal .. --profile 12m|21d --bar <bar>`. Paste the curve
  and the MDE (the smallest true rank correlation with 80% power at the bar).
- The plausible effect and its source (literature, a prior test on other data). Not this test's data.
- Do not sign when the plausible effect is below the MDE. Change the design (shorter horizon, more dates, a larger
  universe) or drop the thesis, and log the decision (LESSON 23).

## Scoring (fixed now)
- Statistic, null (company-block permutation and Fama-MacBeth Newey-West), sidedness, threshold.
- Multiple-testing count: run `lib/ledger_bar.py` and paste the line it prints. The primary bar is the stricter of
  the thesis bar and the global bar (alpha / (families + 1)). Set fish.score n_perm so the smallest p resolves it.
- Verdict rules: PASS / FAIL / INCONCLUSIVE, with the minimum event count.

## Operational read (fixed now, report only, LESSON 10)
- Long-only book that the operator can hold: name the rule (for example the top quintile, or the universe without
  the worst quintile), equal weight, the rebalance dates of the test.
- Compare it with the equal-weight universe AND with BOVA11, net of a 1% round trip and the tax on a positive gain.
- Say whether the effect comes from the names you would buy or only from the names you would avoid. A ranking that
  passes while the long-only book loses to both comparators is not a trade.

## Report only

## Limits fixed now
