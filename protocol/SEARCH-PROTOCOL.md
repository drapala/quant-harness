# Search protocol: search freely on one sample, confirm once on a sample the search never saw (frozen 2026-11-04; amended 2026-12-04 Option B, D-135)

The operator asked for an open search: try many signals first, then check which ones hold. This is valid only when the
check runs on data the search never touched. A check on the same data always "works": A1 read 0.41 on the first 7
companies and 0.265 on all 15.

## Samples (amended 2026-12-04, Option B, D-135)

Original 2026-11-04 split (used by all pre-D-135 theses through T-033): Search `2023-01..2025-12`, Holdout `2015-01..2022-12`, Forward `2026-01+`. Amended for new theses only (D-135, LESSON 24) after the 9-date 2023-2025 grid exhausted all slow-trait ideas at the Rule 11 power gate (MDE 0.15-0.20, D-134). No frozen PREREG, ledger row, or prior holdout read changes.

| Sample | Event months | Use |
|---|---|---|
| Search | `2015-01..2020-12` and `2023-01..2025-12` | try anything; every try is logged |
| Holdout | `2021-01..2022-12` | one confirmation run per survivor; locked (sha256 in MANIFEST.txt) |
| Forward | `2026-01` onward | final check before money |

- The holdout (`2021-01..2022-12`) stays locked in `fishing/holdout-data/` (re-hashed MANIFEST, T-034); only `holdout.py` reads that folder. Prices for `2015-01..2020-12` become readable for search once T-034 completes, and `2015-2020` stops being out-of-sample for all future theses.
- CCEE signals have no holdout before 2023 in the third-party copy (it starts in 2022, and the YoY change needs a year).
  Their holdout is the official CCEE history 2019-2022 (needs CCEE access) or the forward sample.

## Rules

1. Every statistic computed during the search goes through `fish.score()`. It writes one row to `fishing/ledger.csv`.
   A number computed outside the ledger does not exist for this protocol.
2. `fish.score()` refuses any event month in the locked holdout (`2021-01..2022-12`) or before `2015-01`.
3. The test statistic is the pooled Spearman of (signal, return). The p-values come from nulls that keep the dependence
   in the data: a company-block permutation (each company's signal series moves whole to another company) and a
   Fama-MacBeth mean of monthly Spearman with Newey-West lag 2. The within-month shuffle is not used: dX-type signals are
   persistent inside a company, and that shuffle gave p 0.008 where the valid p was about 0.011 (A2c audit).
4. Returns: stock minus BOVA11 over the window. Stock prices must be adjusted for dividends and splits before the
   holdout run (BOVA11 reinvests dividends). Price-only returns are allowed in the search and are marked in the ledger.
5. A survivor needs, in the search sample: company-block p < 0.01, Fama-MacBeth p < 0.05, the same sign in each
   calendar year, and the result holds when the company with the largest contribution is removed.
6. The holdout run happens once per survivor, with the signal definition, window and universe frozen in
   `fishing/SURVIVORS.md` before the run. Pass = same sign, company-block p < 0.05 / (number of survivors sent), and at
   least half of the search-sample effect.
7. A holdout pass goes to the forward sample. Only a forward pass is a money decision.
