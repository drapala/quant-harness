# Practical rules: what the tests support for real use

One line per rule that a test supports, with its evidence level. A rule here is an avoidance or a preference, not a
trade signal. Nothing here replaces AGENTS rule 6 (fresh-context audit and forward test before money).

| Rule | Kind | Evidence | Status |
|---|---|---|---|
| Do not buy a FII in the 21 days after a payout cut | avoid | F1: real but small in search, holdout and audit; forward 2026 Jan-Oct INCONCLUSIVE (rho 0.056, block p 0.084, bottom decile did not lag). About 0.5 points over 21 days, under the bid-ask spread plus the 20% FII gain tax (LESSON 10) | weak preference; re-read with full 2026 in 2027-01 (T-009) |
| Inside small and mid caps, leave out the lowest interest-coverage quintile | avoid | E8: rank PASS in search and holdout; the book without the bottom quintile beat the full universe on 16 of 16 seen dates (+5.9 pp search, +4.2 pp holdout), but those dates were seen before the design, so they are not evidence. The book beat BOVA11 on 1 of 9 and 3 of 7 dates | candidate; forward test frozen (T-026, FORWARD-E8-LONGONLY.md), first read about 2027-01 |
| Buying the highest interest-coverage names is not a selection rule | none | E8: top quintile -9.5% vs BOVA11 in 2023-2025, about equal to quintiles 2 to 4 | no rule |

Neither rule makes a small-cap book beat BOVA11 when small caps fall as a group (2023-2025). The rules choose
inside a market the operator already decided to hold.
