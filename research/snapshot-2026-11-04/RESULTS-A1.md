# RESULTS-A1: new SPEs against homebuilder launches (2026-11-04)

Verdict under PREREG-A1: FAIL on the full universe (15 companies with target data, 177 pairs). R1 is 0.265, below the 0.30 bar. The first read on 7 companies (0.412, partial) was higher than the full universe. Under the pre-registration, this signal stops here.

## Full universe (2026-11-04, all 16 eligible companies extracted)

- Targets for EVEN3, LAVV3, PLPL3, MDNE3, MRVE3, MELK3, GFSA3, TCSA3 and AVLL3 were added without opening the signal. The 7 earlier companies kept identical rows.
- 177 pairs, 15 companies. GFSA3 has only 2 pairs in the scored window (its launches stop being published after 2023Q1), so it drops by the 3-pair floor. MRVE3 has 3 pairs (consolidated launches stop after 2023Q2).
- R1: pooled within-firm Spearman 0.265, circular-shift p 0.0009. Fail (rho below 0.30).
- R2: YoY sign agreement 61% against persistence 55%. Fail (needs +10 points).
- R3: without DIRR3 and CYRE4, 0.234, p 0.004. Fail.
- Within-firm Spearman: CYRE4 0.69, CURY3 0.55, PLPL3 0.54, MRVE3 0.50, TRIS3 0.47, EVEN3 0.39, DIRR3 0.21, LAVV3 0.18, AVLL3 0.17, TCSA3 0.16, MELK3 0.03, MTRE3 -0.15, EZTC3 -0.16, HBOR3 -0.10, MDNE3 -0.23.
- Output: `a1/score_a1_16firms.out`.
- Reading: new SPEs and launches move together inside a company (the link is not zero), but the link is weaker than the bar set before the test, and it does not beat persistence on YoY changes. The companies extracted first had the strongest links. Do not tune the CNAE list, the lag or the window.

## First read on 7 companies (kept for the record)

Verdict on the 7 companies: partial. R1 and R3 pass, R2 fails. The level link is mostly a shared growth trend. The change link is weak.

## Data

- Signal: 5,153 SPEs linked at birth (partner entry no more than 180 days after formation) to 22 listed homebuilders. Sources are Base dos Dados `br_me_cnpj.socios` (56 snapshots, 2021-11..2026-08) and `estabelecimentos` (2026-01).
- V1 partner stability: 5.8% of the links first seen from 2022-01 are gone in the latest snapshot (limit 10%). Pass.
- V3 eligibility: 16 companies have at least 20 linked SPEs formed 2020-2026. TEND3 (6), JHSF3, CALI3, VIVR3 and PDGR3 are out.
- V2 positive control: not run. Releases name SPEs without CNPJs. This is a deviation.
- Target: launches per quarter from operational previews (`gt/a1-launches.csv`), first published. A quarter without its own preview takes the prior-year column of the preview a year later. Rules exist for 7 of the 16 eligible companies: CURY3, CYRE4, DIRR3, EZTC3, HBOR3, MTRE3, TRIS3. The other 9 were not extracted (format changes, YTD-only figures, or garbled PDF text in MELK3). This choice depends on extraction effort, not on the signal.
- Scored window: 2022Q4..2026Q1. The estabelecimentos snapshot of 2026-01 misses SPEs formed in 2026, so 2026Q2-Q3 are out.

## Pre-registered rules

- 76 pairs, 7 companies.
- R1: pooled within-firm Spearman 0.412, circular-shift p = 0.0019. Pass.
- R2: YoY sign agreement 61% against persistence 61% (needs +10 points). Fail.
- R3: without DIRR3 and CYRE4, 0.404, p = 0.024. Pass.
- Within-firm Spearman: CYRE4 0.69, CURY3 0.55, TRIS3 0.47, DIRR3 0.21, EZTC3 -0.16, HBOR3 -0.10, MTRE3 -0.15.

## Post-hoc checks

- Time trend alone: launches against the quarter index give 0.53, and X against the quarter index gives 0.50. Both series grow over the window, so most of the level link (0.41) is the shared trend. The circular-shift test does not remove a shared trend.
- YoY changes (trend-robust): within-firm Spearman 0.26, p = 0.046, 63 pairs. This is weak and post-hoc.

## Reading

New SPEs go up when launches go up, but most of that is growth that both series share. After the trend is removed, a small positive link remains, at the edge of significance. This is not yet a usable lead. The next step would be the 9 companies without extraction and the market test, and both need more work than the expected value justifies right now.
