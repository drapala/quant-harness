# Research index

Files are in `~/projects/personal/keranos/out/nowcast-spike/` (BASE) until the running jobs end.

| Id | Signal -> target | Verdict | Files |
|---|---|---|---|
| v1/v2 | Government contracts and payments -> company revenue | FAIL (payments cover <= 1.2% of revenue for the panel) | BASE/bd/, BASE/subnational/ |
| A2 | CCEE electricity per plant -> reported volume | gate 1 PASS (rho 0.64); gate 2 market FAIL | BASE/a2/RESULTS-A2.md, RESULTS-A2b.md |
| A2c | CCEE monthly YoY -> 20-day return after publication | WITHDRAWN after audit (bought before publication) | BASE/a2/RESULTS-A2c.md, BASE/audit-a2c/ |
| A1 | New SPEs (partner graph) -> homebuilder launches | FAIL (rho 0.265, bar 0.30, 15 companies) | BASE/a1/RESULTS-A1.md |
| F1 | FII payout change -> 21-day relative return | REAL but SMALL: holdout PASS (rho 0.124, 6/6 years), audit r1 kept the verdict; selling does not pay after tax; use = do not buy for 21 days after a cut; forward 2026 frozen (fishing/FORWARD-S1.md), waits for COTAHIST_A2026 | BASE/fii/RESULTS-F1.md, BASE/fii/audit-f1/ |
| B1 | Insider and controller trades (CVM art. 11 forms) -> return | data check passed; download running | BASE/b1/ |

Queue of untested ideas: BASE/PLAN-alt-signals.md (groups A, B, C, F).
Search ledger: BASE/fishing/ledger.csv.
