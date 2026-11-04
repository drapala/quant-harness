# RESULTS-A2b: new companies and the pooled read (2026-11-04)

Verdict: electricity tracks volume out of sample, but it does not predict the stock reaction at the release. Under the pre-registration rules, A2b gate 2 is FAIL, so A2 stops as a release-event alpha signal.

## Universe

- In (13): VALE3, PETR4, RECV3, CMIN3, EMBJ3, MDIA3, RAIL3, CSMG3, ALPA4, SBSP3, CBAV3, GRND3, SAPR11.
- Out by rule, decided before any CCEE value was read: BRAV3 (2024 merger), VULC3 (releases are images), RAIZ4 (fiscal quarters offset; main line is fuel), ETER3 (judicial recovery), BEEF3 (2024 acquisition of Marfrig assets), CAML3 (fiscal quarters offset), PTBL3 (no physical volume line). RANI3, POMO4, EUCA4 were not downloaded in time.
- Vale and Petrobras volumes come from their quarterly production reports, which come out before the earnings release.

## Gate 1 (A2b companies only)

- 89 pairs, 11 companies with at least 6 pairs.
- R1: Spearman 0.400, within-quarter permutation p < 0.0001. Pass.
- R2: sign agreement 69% against persistence 62% (needs +10 points). Fail.
- R3: without VALE3 and CBAV3, Spearman 0.370, p = 0.0001. Pass.
- PREREG-A2 defines PASS (all three) and FAIL (R1 fails), but not this case. Read it as a partial replication: the level link holds, the sign rule does not beat persistence by 10 points.

## Gate 2 (A2b companies only)

- 80 events (24 dropped: 23 without the prior-quarter YoY, 1 without a release date). EMBJ3 prices use its 2023-2024 ticker EMBR3.
- G1: Spearman(surprise, CAR) -0.091, p = 0.81. Fail.
- G2: top minus bottom CAR -1.41 points. Fail.
- Verdict: FAIL.

## Pooled A2 + A2b (secondary, no effect on the verdict)

- Gate 1: 145 pairs, 18 companies. Spearman 0.497 (p < 0.0001), sign 71% against persistence 60%, holds without the top two. All three rules pass.
- Gate 2: 129 events. Spearman -0.004, p = 0.66; top minus bottom -1.32 points. Verdict FAIL (rho <= 0). With 129 events, a true rho of 0.20 would show p < 0.05 (one-sided) about 75% of the time, so the absence is informative.

## Reading

1. CCEE electricity per plant is a good volume proxy: pooled rho 0.50 over 18 companies.
2. The market already has this volume by the results date, from production reports, monthly sector data and company previews. The release reaction does not follow the volume surprise.
3. The remaining open question is a different one: does the stock move when the volume information first becomes public, weeks before the release? That needs a new pre-registration and a correction for the extra test.

## Limits

- The CCEE values come from a third-party copy (2022-2024), not from CCEE.
- EMBJ3 was EMBR3 in COTAHIST 2023-2024. The first run dropped those 7 events. The second run maps the old ticker; both runs give FAIL.
- The 2023Q1 events miss the prior-quarter YoY for most A2b companies (2021Q4 comparatives were not extracted). PREREG-A2b asked for them, so this is a deviation. It removes events, and it cannot move the result in a chosen direction.
