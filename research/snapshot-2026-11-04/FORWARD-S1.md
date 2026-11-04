# Forward test of S1 with fixed measurement (frozen 2026-11-04, before any 2026 price is on disk)

Rules: fishing/PROTOCOL.md rule 7. The S1 definition in SURVIVORS.md stays the reference. The forward run reports both
S1 as frozen and S1-fixed below. Only S1-fixed decides the practical rule.

## S1-fixed: changes against S1 (each from the 2026-11-04 audit, fii/RESULTS-F1.md)

1. Payout per quota = DY x VPC / (1 + Patrimonial) of the same report (DY is relative to the previous NAV per quota).
2. A report with DY = 0 or DY missing gives no event and does not count as a lag (drop the event if any of the 3 lags
   has DY 0 or missing).
3. Distribution cash in the return window = DY part only (no amortization field).
4. No whole-sample P/VP filter. The fund-to-ticker map: exact ISIN named in a report delivered on or before the event
   date; when several funds name one ticker, the fund whose latest such report names it most often.
5. Duplicate (fund, month, version) rows that disagree on DY, VPC or Data_Entrega: drop that report.
Everything else as S1: event date Data_Entrega, entry at the open of the first trading day after it, 21 trading days,
equal-weight universe benchmark, 15% spike rule, universe (80% of days, R$ 200k mean daily volume, 21 days before).

## Sample and pass rule

- Delivery dates 2026-01-01 until the last date with 21 full trading days of 2026 prices.
- Prices: COTAHIST_A2026 (operator download), stored with sha256 in fishing/forward-data/ before the run.
- One run. Pass = rho > 0 and company-block p < 0.05 for S1-fixed. Report the bottom decile against the rest.
- The 2026 sample is small (about 10 months). A FAIL with rho > 0 is INCONCLUSIVE, not a refutation.
