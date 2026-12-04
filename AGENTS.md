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
8. Before you download or parse documents, enumerate the open-data datasets of the same regulator and read their
   META files. Use the structured file when it holds the same fields (LESSONS 11).
9. Keep `research/TASKS.md` current in every session. Never start work right away: first add it there as a task,
   then do it, then update its status and next step.
10. Decisions are delegated (operator, 2026-11-11): the agent follows its own recommendation and logs it in
   `research/DECISIONS-LOG.md`. Decision rule: pick the option that best protects the evidence (no tuning after a
   result, no holdout for a non-survivor or for a spec changed after the freeze, prefer a forward test, sign a
   pre-registration only before any data join). Hard stops that still go to the operator: money or paid data, B3
   COTAHIST downloads, anything public. One new thesis in flight at a time.
11. Before you sign a pre-registration, run `lib/power.py` on the signal panel and `lib/ledger_bar.py` on the ledger,
   and paste both outputs into the PREREG (LESSON 23). Do not sign a thesis whose plausible effect is below the MDE.
   At the build step, run `lib/return_state.py` on the panel and apply the missing-input rule the PREREG fixed
   (LESSON 22). Every PREREG fixes an operational long-only read (LESSON 10, templates/PREREG.md).
12. Any signal extracted from unstructured text by an LLM (CVM IPE notices, AGDEB minutes, Fatos Relevantes, DFP/ITR
   footnotes) must prevent temporal memory contamination: mask company name, ticker, CNPJ, dates, and identifying
   entity strings before sending text to the model; freeze the exact model ID, prompt, and output schema (sha256
   snapshot) before any join with returns; date strictly by earliest `Data_Entrega` / `DT_RECEB` (rule 2, LESSON 20);
   and verify a random sample of masked inputs in the look-ahead audit (`axes/lookahead.md`).

## Where things live

| What | Where |
|---|---|
| Signal data (CCEE, CVM, RFB, PGFN, ...) | keranos mirrors, `gs://keranos-lake/`, and `keranos/out/nowcast-spike/` (spike copies) |
| Search and forward prices | parsed panels `nowcast-spike/j9/px.parquet` (2015-2020 + 2023-2025 after T-034, Option B, D-135) and `b1/px_acn.parquet`; raw COTAHIST files go to `~/Downloads` (T-028, monthly). `lib/price_status.py` shows coverage |
| Locked holdout prices 2021-2022 | `keranos/out/nowcast-spike/fishing/holdout-data/` (sha256 in MANIFEST.txt; 2015-2020 opened to search by Option B, D-135 / T-034) |
| Task queue (agents and operator) | `research/TASKS.md`; unattended runs log to `~/.local/state/quant-harness/` |
| Search ledger (every try) | `keranos/out/nowcast-spike/fishing/ledger.csv` (move here when the running jobs end) |
| Method tools | `lib/power.py` (MDE before signing), `lib/ledger_bar.py` (global bar), `lib/return_state.py` (unknown inputs), `lib/price_status.py` |
| Practical rules for real use | `research/PRACTICAL-RULES.md` |
| Skills made from these lessons | `~/.claude/skills/permutation-test-validation`, `~/.claude/skills/stock-event-study-car` |
