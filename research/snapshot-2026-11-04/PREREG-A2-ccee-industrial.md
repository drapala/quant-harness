# PREREG-A2: free-market electricity use as a signal of industrial volume (frozen 2026-11-04, before any join)

## Question

Does the year-over-year change in a company's free-market electricity use (CCEE) match the year-over-year change in the physical volume that the company reports for the same quarter?

This is the necessary condition for alpha. If the condition holds, gate 2 tests whether the market already prices the signal, and gate 2 needs prices.

## Data

- Signal source: `PARCELA_CARGA_CONSUMO` (monthly MWh per load parcel, with `CNPJ_CARGA`), 2022-01..2024-12. The copy comes from the third-party repo `RafaelBorgesC/consumidores_repositorio` (files `base_de_dados_nacional_{2022,2023,2024}.parquet`). Its schema matches the CCEE data dictionary. Its values were not compared with CCEE, because CCEE blocks automated access from this machine. Every result inherits this limit.
- Target source: the company's quarterly earnings release on CVM IPE (`cvm-cache/ipe/press.csv`). Use the value as first published.

## Universe (rule)

A company is in the universe when all four conditions are true:

1. It is a non-utility company with CCEE as its core regulator in `layerA/coverage.csv`.
2. Its 2024 CCEE use is at least 0.5 TWh, counting its own root and `subsidiary_roots`, as computed on 2026-11-04.
3. It publishes one physical volume line in tons, hectoliters or cubic meters that covers most of its Brazilian operation.
4. It had no merger that changed its reporting perimeter from 2022 to 2024.

Expected by the rule: BRKM, CSNA, KLBN, GGBR, USIM, FESA, UNIP, SUZB, ABEV, TUPY. GOAU is out, because it is the holding of GGBR. MBRF is out, because of the merger. DXCO is out, because it has no single volume line.

## Signal

1. Parcels of company f: rows where the root of `CNPJ_CARGA` is the company's root or one of its `subsidiary_roots` (frozen list in `layerA/universe_full.csv`).
2. Same-store set for quarter q: parcels with `CONSUMO_TOTAL` > 0 in all three months of q and in all three months of q-4. This removes jumps from free-market migration.
3. ΔX(f, q) = (sum of `CONSUMO_TOTAL` over the same-store set in q) / (the same sum in q-4) - 1.

## Target

- Y(f, q) = production volume of the Brazilian operation, when the release reports it. Otherwise use sales volume, with the same scope for all quarters of that company.
- ΔY(f, q) = Y(f, q) / Y(f, q-4) - 1.
- Record the value, the unit, the line name, the release date and the link in `gt/a2-volumes.csv`. Fix the line name per company before reading any CCEE value for that company.

## Scoring (fixed now)

- Scored quarters: 2023Q1..2024Q4.
- R1: pooled Spearman ρ(ΔX, ΔY) ≥ 0.30. A permutation test that shuffles ΔX across companies inside each quarter must give p < 0.05. This test removes the shared macro trend and keeps only the company-specific part, which is the part that matters for picking stocks.
- R2: the sign of ΔX must match the sign of ΔY in a share of pairs that beats the persistence baseline by at least 10 points. The baseline is the sign of ΔY(f, q-1).
- R3: R1 must still hold after you remove the two companies with the largest CCEE use.
- Verdict:
  - PASS when R1, R2 and R3 all hold.
  - FAIL when R1 does not hold.
  - INCONCLUSIVE when fewer than 6 companies have at least 6 scored pairs.
- Also report, without effect on the verdict, the within-firm Spearman for each company and the pooled ρ without the permutation.

## What follows

- PASS: gate 2. Test whether ΔX, known about 33 days after each month ends, predicts the stock return around the results date. This needs prices (operator decision).
- FAIL: stop this signal for these companies. Do not change the same-store rule, the threshold or the volume line after you see the result.
