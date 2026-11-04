# quant-harness: control card

This repo holds the method for personal alpha research on Brazilian public data: the rules, the gates, the audit axes
and the record of every test. It holds no data. Signals come from keranos (`~/projects/personal/keranos`), prices from
B3 COTAHIST files that the operator downloads by hand (personal use, never uploaded).

## Read order

1. `LESSONS.md`: what failed and why. Read it before you design a test.
2. `research/INDEX.md`: every test so far, its verdict and its files.
3. `protocol/`: the pre-registration route and the search route.
4. `templates/`: start every new test from these.

## Rules (each one exists because a test went wrong without it)

1. Write the pre-registration before any join of signal and return. Freeze it (record its sha256 in the results).
2. Date every event from archived evidence of the real publication date. Never from a schedule or a fixed offset.
3. Score with nulls that keep the dependence in the data: company-block permutation and Fama-MacBeth with
   Newey-West. Do not shuffle a persistent signal inside each month.
4. Returns are total returns: adjust the stock for dividends, bonus issues and splits when the benchmark reinvests
   dividends (BOVA11 does).
5. Search only through `lib/fish.py score()`. It logs every try. The holdout stays locked until the survivors are frozen.
6. Before any money decision, run a fresh-context audit with the axes in `axes/` plus the canonical
   `audit-convergence` correctness axis, and a forward test.
7. When a test fails, do not tune it on the same data. Record it and move on.

## Where things live

| What | Where |
|---|---|
| Signal data (CCEE, CVM, RFB, PGFN, ...) | keranos mirrors, `gs://keranos-lake/`, and `keranos/out/nowcast-spike/` (spike copies) |
| Search prices 2023-2025 | `~/Downloads/COTAHIST_A2023..A2025.TXT` |
| Locked holdout prices 2015-2022 | `keranos/out/nowcast-spike/fishing/holdout-data/` (sha256 in MANIFEST.txt) |
| Search ledger (every try) | `keranos/out/nowcast-spike/fishing/ledger.csv` (move here when the running jobs end) |
| Skills made from these lessons | `~/.claude/skills/permutation-test-validation`, `~/.claude/skills/stock-event-study-car` |
