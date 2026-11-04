# PREREG-A1: new SPEs as a leading signal of homebuilder launches (frozen 2026-11-04, before any join)

## Question

When a listed homebuilder opens a new SPE (one company per project), does the count of new SPEs lead the launches (VGV lançado) that the company reports later?

Why this test comes first:

- The data is point-in-time by construction. The RFB CNPJ dumps are dated monthly copies: `gs://keranos-lake/rfb-raw/` holds 2023-05..2026-10, and Base dos Dados `br_me_cnpj.socios` holds 56 snapshots from 2021-11-23 to 2026-08-09.
- To link an SPE to a listed company, you must walk the partner graph, sometimes two steps. This costs work, so the market probably does not price it.
- An SPE opens months before the launch, so the signal can lead by more than one quarter.

## Universe (rule, not a hand pick)

A company is in the universe when all three conditions are true:

1. Its CVM sector is "Construção Civil, Mat. Constr. e Decoração" in `layerA/universe_full.csv`.
2. It reports launches (VGV lançado) in at least 8 quarters from 2021Q1 to 2025Q4.
3. It is not in judicial recovery during the scored window.

## Signal

1. Linked SPE: a CNPJ root where the main establishment has CNAE 4110-7/00, 4120-4/00 or 6810-2/01. One of its partners (identificador_socio = 1) must be the listed company's root, or a root whose own partner is the listed company's root (two steps at most).
2. Formation date: `data_inicio_atividade` of the main establishment.
3. Point-in-time link: the partner link comes from the first snapshot that contains the SPE. If the SPE is older than the first snapshot (2021-11-23), the link comes from that first snapshot, and the partner's `data_entrada_sociedade` must be no more than 180 days after the formation date.
4. Quarterly signal: S(f, q) = number of linked SPEs of company f with a formation date in quarter q.
5. Predictor: X(f, q) = S(f, q-4) + S(f, q-3) + S(f, q-2) + S(f, q-1).

## Target

Y(f, q) = launches in quarter q as first published by the company: the operational preview or the earnings release, whichever comes first. Use the %company figure. If that figure is not published, use 100%. Record the value, the release date and the source URL in `gt/<ticker>-launches.csv`. Collect the target without looking at X.

## Validity checks (run before scoring)

- V1, partner stability: look at linked SPEs first seen from 2022-01 onward. Count the share whose listed company in the latest snapshot differs from the first-seen link. If this share is above 10%, drop the pre-2021-11 history. In that case, score only quarters where every X input is point-in-time.
- V2, positive control: three SPEs that each company names in a release or a DFP note must appear as linked SPEs. Pick them from documents, not from the signal.
- V3, eligibility: a company needs at least 20 linked SPEs from 2020 to 2026. If it has fewer, it does not use SPEs enough for this signal, and it leaves the universe.

## Scoring (fixed now)

- Scored window: 2022Q4..2026Q3, or the shorter window that V1 forces.
- R1: pooled within-firm Spearman ρ(X, Y) ≥ 0.30. A circular-shift test inside each firm must give p < 0.05. This test keeps the autocorrelation of X.
- R2: the sign of the YoY change of X must match the sign of the YoY change of Y. The match rate must beat the persistence baseline by at least 10 points. The baseline is the sign of the YoY change of Y one quarter earlier.
- R3: R1 must still hold after you remove the two companies with the most linked SPEs.
- Verdict:
  - PASS when R1, R2 and R3 all hold.
  - FAIL when R1 does not hold.
  - INCONCLUSIVE when fewer than 6 companies pass V3, or when there are fewer than 60 scored pairs.

## What follows

- PASS: gate 2 is the market test. Gate 2 asks whether the X surprise predicts the abnormal return on the operational-preview date. It needs prices (operator decision).
- FAIL: stop this signal. Do not tune the CNAE list, the lag or the window after seeing the result.
