# RESULTS-A2c: stock drift after CCEE publication (2026-11-04, audited)

Verdict after the fresh-context audit: WITHDRAWN. The pre-registered rules gave PASS, but the trade bought before the
data was public in 19 of 22 dated months. At the evidenced publication dates, G1 fails. The effect that remains is a
slow co-movement between a company's electricity growth and its stock over 2023-2024. It is not a reaction to the
publication, and it is not a usable trade. No money decision follows from A2c.

The pre-audit version is kept in `audit-a2c/RESULTS-A2c.before-audit.md`. Audit evidence: `audit-a2c/r1/`.

## Pre-registered result (as computed, before the audit)

- 439 events, 19 companies with events (SAPR11 has no CCEE parcels in 2022, so it has no YoY change), months
  2023-01..2024-12.
- G1: Spearman(single-month dX, CAR P-1..P+20) 0.116, within-month permutation p 0.008. G2: +1.92 points in 2023,
  +3.04 points in 2024.
- A blind rebuild from the pre-registration alone matched every event bit for bit. The code computes what the
  pre-registration says.

## Audit findings that change the reading

| Finding | Effect |
|---|---|
| Entry before publication. P = month end + 33 days came from the 2024-25 CKAN schedule. In 2023 the data was only in the InfoMercado files, 37 to 59 days after month end (Internet Archive captures, xlsx and PDF dates). | Entry at the evidenced date: rho 0.082, p 0.027. G1 fails. Entry one day later: 0.070, p 0.053. |
| The effect does not depend on P. | rho 0.113 when the window ends 60 days before month end, before the data exists. It falls to 0.050 at +45 days, which is where the 2023 data became public. |
| Firm-level, not month-level. dX is persistent inside a company (lag-1 autocorrelation 0.64). | Firm means of dX against firm means of CAR: 0.64. Company-demeaned rho: 0.056, p 0.11-0.14. |
| The within-month shuffle is the wrong null for a persistent signal. | Company-block permutation p 0.011, Fama-MacBeth (Newey-West lag 1) p 0.017. |
| Two companies carry the result. | Without CBAV3: rho 0.088. Without EMBJ3: 0.079. Each single removal fails G1. CBAV3 gives 46% of the G2 spread. |
| Stock prices are not adjusted for dividends and bonus issues, but BOVA11 reinvests dividends. 85 windows hold an ex-day. | Adjusted: rho 0.111, p 0.013, G2 2024 +2.32 points. |
| G2 2023 is not different from zero. | Bootstrap 95% interval [-0.83, 4.74], 7 of 12 months positive. |
| Minor coverage losses: 96 rows with a 13-digit CNPJ (Transpetro, PETR4) and the CSN Cimentos root 38282487 (140,530 MWh in 2023) are not mapped. | No change to rho, p or G2. |

Checked with no effect: revisions between first and final values (rho 0.1165 against 0.1164 with early values),
subsidiaries acquired or sold inside the window (none), overlap of consecutive windows (p 0.0098 under a company-block
null).

## Reading

1. CCEE electricity tracks industrial volume well (A2 gate 1, rho 0.64). The market already prices that volume, at the
   results (A2, A2b) and at the CCEE publication (A2c).
2. The pooled A2c correlation means: companies whose electricity use grew in 2023-2024 also beat BOVA11 over 2023-2024.
   That is visible about 20 times (one per company), not 439 times.
3. Do not re-test this data family with a new window or a new P. That would be a search on burned data. New
   electricity ideas go through `fishing/PROTOCOL.md`, with the official CCEE history 2019-2022 or the forward sample as
   the holdout.

## Audit record

- `audit-ledger` scope `a2c-publication-drift`, round 1: 9 real findings (1 blocking on the verdict, 1 blocking on the
  p-value, 4 medium, 3 low), 4 latent, 1 false positive.
- The audit stops after round 1. The claim it was testing is withdrawn, so there is no PASS left to converge on.
