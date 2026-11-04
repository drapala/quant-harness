# RESULTS-F1: FII payout change -> 21-day relative return (2026-11-04, audited)

Verdict: REAL but SMALL. The effect passed the search, a locked holdout and a fresh-context audit (4 axes, round 1,
11 real findings, none changes the verdict). It is too small to pay for selling a fund with a gain. It is worth one
rule when buying: do not buy a fund in the 21 trading days after its payout falls, after checking that the "cut" is not
a quota split or a report with DY 0.

## Result

| Sample | Events | rho | Company-block p | Fama-MacBeth | Years positive |
|---|---|---|---|---|---|
| Search 2023-2025 (52 tries, survivor S1) | 4,201 | 0.068 | 0.001 | t 4.5, 76% months positive | 3/3 |
| Holdout 2017-2022 (one run, frozen spec) | 4,382 | 0.124 | 0.0005 | t 7.6, 84% months positive | 6/6 |
| Blind rebuild from the spec (holdout) | 5,093 | 0.111 | 0.0005 | t 7.7 | 6/6 |

Spec: `fishing/SURVIVORS.md` (S1). Holdout result: `fishing/holdout_results.csv`. Audit: `fii/audit-f1/r1/`.

## What the audit found

- The p-values are valid: the effect survives a company-block null, a circular shift in time, and controls for past
  return, price/NAV, yield level and segment. Nothing used information that was not public at the trade date (entry
  at D+2 or D+3 gives the same result; re-filed reports carry their own date).
- The effect starts before the CVM report (funds announce payouts on B3 first) and the post-report part is not a
  continuation of the earlier move (partial rho 0.07 / 0.13). It fades by about 28 trading days.
- Size: the bottom decile (largest cuts) lags the rest by 0.47-0.67 points over 21 days; median -0.25 to -0.34 points.
  The blind rebuild gives -0.31 points. Not significant at 63 days.
- Measurement errors that make false "cuts" (29% of search bottom-decile alerts):
  1. Quota splits: DY is relative to the previous month-end NAV per quota, so a 10:1 split reads as a 90% cut for
     three months (62 of 420 search alerts). Fix: payout = DY x VPC / (1 + Patrimonial).
  2. CVM reports with DY 0 while the fund paid (RBRR11, VGIR11, AFHI11 in 2025; 27-29% of reports in 2025). About
     17-41% of the search bottom-decile gap. The holdout is unchanged.
  3. The amortization field credits cash that was never paid (52 of 77 large entries).
- Spec text and code differ: SURVIVORS.md says "DY + amortization"; the code uses DY only. The code is the safer one.
- Universe look-ahead: a whole-sample P/VP filter dropped 16 distressed funds in the search (works against the result).
- The search result depends on paper (CRI) funds (without them, search p 0.05); the holdout passes without them.

## Practical use (long-only individual)

- Sell after a cut: no. With auction execution the gain before tax is about +0.4 to +0.5 points per event, and the 20%
  tax on the capital gain of an FII sale (no monthly exemption) makes the sale lose money above a gain of about 1-2.5%
  of the price.
- Avoid buying after a cut: yes, a small one-time saving of about 0.3-0.5 points on that purchase, with no tax and no
  extra trade.

## Next

Forward test on 2026 with the fixed measurement: `fishing/FORWARD-S1.md` (frozen before any 2026 price is on disk).
