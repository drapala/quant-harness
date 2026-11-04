# PREREG-A2 gate 2: does the CCEE volume signal predict the stock reaction to results? (frozen 2026-11-04, before any price is read)

## Question

Gate 1 showed that CCEE electricity use tracks reported volume. Gate 2 asks whether the market had not yet priced that volume when the results came out.

## Events

- Companies: ABEV3, CSNA3, FESA4, GGBR4, KLBN11, SUZB3, USIM5. These are the same companies as gate 1.
- Quarters: 2023Q1..2024Q4, 56 events.
- Release date d = the earliest CVM delivery date of the quarter's release in `gt/a2-volumes.csv`.

## Signal known before the release

1. A CCEE month counts as public on (month end + 33 days), from the observed CCEE lag.
2. ΔX_pre(f, q) = the PREREG-A2 same-store ΔX, using only the months of q that were public on d - 1, and the same months of q-4.
3. Surprise S(f, q) = ΔX_pre(f, q) - ΔY(f, q-1). ΔY(f, q-1) is the last YoY volume change that the company reported before d. The naive market expectation is that the last trend continues.

## Return

- Prices: daily closing prices (PREULT) from B3 COTAHIST annual files 2023, 2024 and 2025, downloaded by hand for personal use.
- Market: BOVA11 from the same files.
- CAR(f, q) = (close(d+2) / close(d-1) - 1) - (the same ratio for BOVA11). The window covers releases before the open and after the close. The days are trading days.
- If a dividend ex-date or a split falls inside the window, drop the event and report it. The source is the COTAHIST price factor and an overnight move greater than 15%.

## Scoring (fixed now)

- G1: pooled Spearman ρ(S, CAR) ≥ 0.20. A permutation test that shuffles S across companies inside each quarter (10,000 runs) must give p < 0.05.
- G2: within each quarter, rank the companies by S. The mean CAR of the top half must be above the mean CAR of the bottom half, averaged over the 8 quarters.
- Verdict:
  - PASS when G1 and G2 both hold.
  - FAIL when ρ ≤ 0.
  - INCONCLUSIVE otherwise, or when fewer than 40 events stay after the drops.
- Report also, without effect on the verdict: ρ(ΔX_pre, CAR), and ρ(S, CAR) on the 3-month events only.

## What follows

- PASS: run the signal forward for real. Record each quarter's ΔX_pre before the release, with a timestamp, and score it after the release. Grow the company list with the same rules.
- FAIL: the market already prices this volume, probably through monthly sector data (Aço Brasil, company previews). Stop A2 as an alpha signal.
