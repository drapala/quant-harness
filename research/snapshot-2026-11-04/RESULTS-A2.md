# RESULTS-A2: CCEE electricity use against reported industrial volume (2026-11-04)

Verdict under PREREG-A2: PASS on R1, R2 and R3. Gate 1 is cleared. Gate 2 (market test) needs prices.

## Numbers

- Pairs: 56 (7 companies x 8 quarters, 2023Q1..2024Q4).
- R1: pooled Spearman 0.636. The within-quarter permutation (10,000 runs) gives p = 0.0004. Pass.
- R2: sign agreement 76% against the persistence baseline 57%, on 49 pairs. Pass.
- R3: without CSNA3 and KLBN11 (the two largest users), Spearman 0.643, p = 0.0038. Pass.

Within-firm Spearman (report only):

| Company | Volume line | rho |
|---|---|---|
| KLBN11 | total production | 0.98 |
| FESA4 | ferroalloy production | 0.90 |
| USIM5 | Ipatinga crude steel production | 0.90 |
| ABEV3 | Brazil beer + NAB volume | 0.81 |
| GGBR4 | ON Brasil crude steel production | 0.62 |
| SUZB3 | pulp sales | 0.33 |
| CSNA3 | total steel sales | 0.00 |

The two weak cases have known causes. Suzano generates most of its own power, and its line is sales, not production. CSN total sales include its foreign subsidiaries (LLC, SWT, Lusosider, about 28% of 4Q23 sales) and purchased slabs.

## Timing

CCEE publishes each month about 33 days after the month ends. For 38 of the 56 pairs, all three months were public before the release date. For the other 18, two months were public.

## Limits

1. The signal comes from a third-party copy of `PARCELA_CARGA_CONSUMO`, not from CCEE. CCEE blocks automated access from this machine.
2. The yearly CCEE files are rewritten every month. The copy holds the final values, so the signal can be slightly better than the values that were public in real time.
3. The sample is small: 7 companies and 8 quarters.
4. A placebo that pairs dX(q) with dY(q+4) gives -0.27, not 0. This is the base effect of year-over-year changes, not a null. The proper null is the within-quarter permutation.
5. This test shows that electricity tracks volume. It does not show that the market prices the volume late. Gate 2 must answer that.

## Files

- `PREREG-A2-ccee-industrial.md` (frozen before the join), `gt/a2-volumes.csv` (target, with links to each release).
- `a2/extract_volumes.py`, `a2/score_a2.py`, `a2/score_a2.out`.

## Gate 2: market reaction (PREREG-A2-gate2-market.md, scored 2026-11-04)

Verdict: INCONCLUSIVE. The signal tracks volume, but this sample shows no reliable link to the stock reaction at the release.

- Events: 49 of 56. The 7 events of 2023Q1 have no prior-quarter YoY volume, because 2021Q4 was not collected.
- G1: Spearman(surprise, CAR) 0.132, within-quarter permutation p = 0.20. Fail.
- G2: top-half minus bottom-half CAR, mean over quarters, -0.70 points. Fail.
- Report only: Spearman(dX_pre, CAR) 0.083. On the 31 events with all 3 months public, Spearman(surprise, CAR) 0.168.
- Prices: COTAHIST 2023-2025, downloaded by hand. Check: BOVA11 102.63 on 2023-01-02, GGBR4 CAR +5.7% on the 1Q24 release (2024-05-02).
- Power: with 49 events, a true rho of 0.20 gives p < 0.05 (one-sided) only about 40% of the time. For 80% power at rho = 0.20, about 150 events are necessary.

Reading: the market may learn volume before the release (monthly sector data such as Aço Brasil, company previews), or the release reaction may follow price and margin more than volume. The sample cannot tell these apart.
