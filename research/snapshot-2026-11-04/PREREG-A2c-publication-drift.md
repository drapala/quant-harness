# PREREG-A2c: does the stock move after CCEE publishes a month? (frozen 2026-11-04, before any return is computed)

## Question

A2 and A2b gate 2 found no reaction at the earnings release. A2c asks a different question. When CCEE publishes month m, does the same-store YoY electricity change of that month predict the stock's abnormal return over the next month?

This is the third market test on the same data family, so the p threshold is 0.05 / 3 = 0.0167.

## Universe

The 20 companies of A2 and A2b: ABEV3, CSNA3, FESA4, GGBR4, KLBN11, SUZB3, USIM5, VALE3, PETR4, RECV3, CMIN3, EMBJ3, MDIA3, RAIL3, CSMG3, ALPA4, SBSP3, CBAV3, GRND3, SAPR11. Roots follow the A2b subsidiary rule. EMBJ3 prices use EMBR3 in 2023-2024.

## Events

- Months m = 2023-01..2024-12, one event per company and month.
- Publication date P(m) = month end + 33 days (observed CCEE lag 30-35 days). If P falls on a non-trading day, use the next trading day.
- Signal: ΔX(f, m) = same-store YoY for the single month m. Same store means parcels with use > 0 in month m and in month m - 12.
- Return: CAR(f, m) = (close(P+20) / close(P-1) - 1) minus the same ratio for BOVA11, with 20 trading days after P.
- Drop the event if the price is missing, or if an overnight move is above 15% inside the window.

## Scoring (fixed now)

- G1: pooled Spearman ρ(ΔX, CAR) ≥ 0.10. A permutation test that shuffles ΔX across companies inside each month (10,000 runs) must give p < 0.0167.
- G2: inside each month, rank the companies by ΔX. The mean CAR of the top third minus the mean CAR of the bottom third must be positive, averaged over the months, in 2023 and in 2024 separately.
- Verdict:
  - PASS when G1 and G2 both hold.
  - FAIL when ρ ≤ 0.
  - INCONCLUSIVE otherwise, or when fewer than 300 events remain.

## Report only (no effect on the verdict)

- The same test with a 3-month rolling ΔX (months m-2..m against the same months a year earlier).
- A split between companies with an earlier public volume channel and companies without one. Companies with a channel: VALE3 and PETR4 (quarterly production reports), RECV3 (monthly production), RAIL3 (monthly volumes), EMBJ3 (quarterly deliveries), and GGBR4, USIM5 and CSNA3 (Aço Brasil monthly national production).

## Limits fixed now

- P is an approximation. The copy of the CCEE data holds final, revised values.
