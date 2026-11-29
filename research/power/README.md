# Power of the company-block test on the current grids (2026-11-28)

Tool: `lib/power.py` (vectorized fish.block_p statistic, self-check against fishing/fish.py: max difference 0).
MDE = the smallest grid value of the true correlation (signal normal score vs return) at which p_block < 0.01 with
rho > 0 in 80% of simulations (100 simulations per point, 999 permutations, early stop at the bar). The observed
Spearman at that point is a little lower (see the curves). Power covers the block-test leg only; the other PASS legs
of a PREREG (same sign each year, without the top company) lower it. Rerun everything: `research/power/run_all.sh`.
Review 2026-11-28 (fresh context): the first run used 199 permutations and ignored the lower variance of tied normal
scores; both are fixed, and these numbers are the second run. Return noise profiles come from earlier panels:
12-month grid date share 0.03 and company share 0.40 (E8, E10, E5, J9 search panels); 21-day grid 0.02 and 0.28 (I10).

| Panel | Events | Companies | Dates | Horizon | MDE | Observed rho of the test |
|---|---|---|---|---|---|---|
| E8 (real) | 1,624 | 211 | 9 | 12 months | 0.20 (power 0.78 at 0.15) | 0.245, PASS |
| E10 (real) | 1,592 | 203 | 9 | 12 months | 0.15 | 0.085, INCONCLUSIVE |
| J9 (real) | 1,879 | 217 | 10 | 12 months | 0.15 | 0.049, INCONCLUSIVE |
| I10 (real) | 1,593 | 212 | 9 | 21 days | 0.10 | 0.050, INCONCLUSIVE |
| synthetic trait (lag-1 0.92) | 1,800 | 200 | 9 | 12 months | 0.15 | control, matches the real panels |
| synthetic trait (lag-1 0.92) | 6,000 | 200 | 30 | 12 months | 0.12 (power 0.78 at 0.10) | what 2015-2022 search history would give |
| synthetic flow (lag-1 0.48) | 7,200 | 200 | 36 monthly | 21 days | 0.05 | a monthly event grid over 3 years |

Reading:
1. On the 12-month grid with 9 to 10 dates, only an effect of about 0.15 to 0.20 passes. Published factor effects are
   0.03 to 0.08.
2. More dates help. 30 dates bring the MDE to about 0.10 to 0.12. The simulation treats each date's noise as independent
   apart from the company effect, so for heavily overlapping 12-month windows it is optimistic.
3. A short horizon on a monthly grid with a signal that changes month to month reaches 0.05, inside the range of
   real effects. This is the design class with a chance to pass. I10 shows the persistence of the signal matters
   more than the return profile: under the 12-month noise profile its MDE stays 0.10 (I10_profile12m.txt).

Files: `<panel>.txt` (curve) and `<panel>.json` (curve + parameters) in this directory. `ledger_bar.json` holds the
global bar on the same date (155 tries, 16 families, next family bar p < 0.0029).
