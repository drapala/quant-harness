# Lessons (2026-11-04 onward)

Each lesson names the evidence and the rule in AGENTS.md that enforces it.

## 1. A public series about volume is already in the price (rule 7)

CCEE electricity per plant tracks reported industrial volume well (A2 gate 1, Spearman 0.64, 18 companies). The
surprise at the results date does not move the stock (A2b and pooled gate 2, rho -0.004 over 129 events). The market
learns volume from production reports and previews first. Single series that analysts can read (ANATEL, ANS, ANAC,
ANP) are in the same class.

## 2. A schedule is not a publication date (rule 2)

A2c used P = month end + 33 days, taken from the 2024-25 CKAN schedule. In 2023 the same CCEE table was only in the
InfoMercado files, 37 to 59 days after month end (Internet Archive captures, xlsx and PDF dates). The trade bought
before the data existed in 19 of 22 dated months. At the evidenced dates, the PASS became a FAIL (rho 0.116 to 0.082).
A blind replication matched the code bit for bit, so only a dating check could find this.

## 3. A persistent signal breaks the usual permutation test (rule 3)

A YoY growth rate has a lag-1 autocorrelation near 0.6 inside a company. Shuffling it inside each month treats 439
company-months as 439 independent draws. The valid company-block p was 0.011, not 0.008, and the firm means carried
most of the correlation (19 points, rho 0.64 between firm means). Test the within-company part on its own.

## 4. An effect that does not depend on the event date is not an event effect (rule 2)

A2c gave the same correlation when the window ended 60 days before the data existed. Always plot the result against
the event date. A real reaction peaks at the real date.

## 5. The first companies extracted are the easy ones (rule 7)

A1 read Spearman 0.41 on the first 7 homebuilders and 0.265 on all 15 (bar 0.30). Extraction effort selects the
cleanest reporters, and they had the strongest links. Score only the full pre-registered universe.

## 6. Price-only stock returns against a total-return benchmark bias the result (rule 4)

85 of 439 A2c windows held an ex-dividend day or a bonus issue. Two bonus issues (GGBR4 2023-03-22, KLBN11
2024-05-07) stayed under the 15% gap filter. The adjusted result moved from p 0.008 to p 0.013.

## 7. A search is valid only with a holdout it never saw (rule 5)

Checking a search result on the same data always "works". The search route logs every try, freezes survivors, and runs
each survivor once on a locked sample.

## 8. Fresh-context audits find what self-checks miss (rule 6)

The A2c result passed every self-check. Four parallel auditors (code, look-ahead, statistics, blind replication)
and a false-positive evaluator found 9 real issues in one round, 2 of them blocking.

## 9. Check what a "change" in a report field really is (rule 2)

F1 read quota splits as 90% payout cuts, because the CVM yield field is relative to the previous month's NAV per quota.
CVM also reports DY 0 for funds that paid (27-29% of 2025 reports). Together they were 29% of the strongest search
alerts. Before trusting a signal built from a reported ratio, find its base and look at the 20 most extreme values.

## 10. A real effect can still be worth nothing to you (rule 6)

F1 passed search, holdout and audit, and the effect is about 0.5 points over 21 days. Selling after a cut loses money
after the bid-ask spread and the 20% tax on FII capital gains. Price the practical use (costs, taxes, how the operator
really trades) before calling a result alpha.
