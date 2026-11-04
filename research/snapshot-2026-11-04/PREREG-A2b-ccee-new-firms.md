# PREREG-A2b: replicate A2 on new companies (frozen 2026-11-04, before any CCEE value of these companies is read)

## Question

Does the A2 result (electricity use tracks reported volume) hold on companies that A2 did not use? Then, with about 4 times more events, does the signal predict the stock reaction at the release (gate 2)?

A2 stays frozen. A2b is a separate test with new companies.

## Universe (rule)

A company is in A2b when all five conditions are true:

1. It is listed in `layerA/universe_full.csv`, it is not an electricity utility, and it is not in A2.
2. Its 2024 CCEE use is at least 0.05 TWh, counting its own root and its subsidiary roots after rule 5.
3. Its quarterly release has one physical volume line (tons, cubic meters, barrels, hectoliters, pairs or units) that covers most of its Brazilian operation, in every quarter from 2022Q1 to 2024Q4.
4. It had no merger, judicial recovery or perimeter change that breaks that line from 2022 to 2024.
5. Subsidiary rule: when a subsidiary root belongs to another listed company in `universe_full.csv` (its own root), the root counts only for that listed company. Holding companies whose own root equals a listed operating company's root (GOAU and GGBR) count once, under the operating company.

Candidates to check against rule 3, decided from one release per company before any CCEE value is read:
VALE3, CBAV3, PETR4, SBSP3, CSMG3, SAPR11, BRAV3, CMIN3, MDIA3, EMBJ3, CAML3, GRND3, ALPA4, VULC3, RANI3, POMO4, RECV3, ETER3, PTBL3, EUCA3, BEEF3, RAIL3, RAIZ4.

## Volume line choice (fixed before CCEE)

- Production of the Brazilian operation when the release reports it in every quarter. Otherwise sales volume, with the same scope for every quarter.
- Water utilities: billed volume (m³) when produced volume is not reported.
- Oil producers: production (boe/d or bbl/d) times the days of the quarter.
- Petrobras: refinery throughput (feedstock processed), because offshore production does not draw grid power.
- Record the line name per company in `gt/a2b-volumes.csv` before computing any signal for that company.

## Signal, target, scoring

Same as PREREG-A2 (same-store ΔX, ΔY = Y(q)/Y(q-4) - 1, R1/R2/R3, quarters 2023Q1..2024Q4), applied to A2b companies only. Same as PREREG-A2 gate 2 (surprise, CAR d-1..d+2 against BOVA11, G1/G2), applied:

- primary: to A2b companies only;
- secondary, reported without effect on the verdict: pooled A2 + A2b, with the A2b subsidiary rule applied to all companies.

For gate 2, the 2023Q1 events need the 2022Q4 YoY volume. Take Y(2021Q4) from the comparative column of the 2022Q4 release.

## What follows

- Gate 1 PASS on A2b: the A2 result replicates out of sample.
- Gate 2 PASS on A2b: start the forward record (timestamped ΔX_pre before each release).
- FAIL on either: report it as is. Do not change companies, lines or windows after the result.
