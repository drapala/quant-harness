# Family M (market data without B3 automation): put liquidity and catalog

**The short answer:** 142 underlyings had a put trade on at least half of the 250 sessions in 2025. 137 of them are companies, and 111 had puts on at least 90% of sessions. A stricter bar needs at least 10 put trades and at least R$100k of put volume on at least half the sessions. Only 56 underlyings pass it (53 companies). FIIs have no listed options (0 of 430 FII roots). Only one BDR root reaches the half-days bar: JBSS. A new finding: CVM CDA fund portfolios include a **fund short book** (borrowed shares). It covers 216 share roots in June 2026, and the source is free and allowed, not B3. Market-wide lending and short interest stay B3-only and blocked.

## 1. Deliverable (a): put liquidity from local COTAHIST

Holdout years 2015-2022: I parsed only DATA, TPMERC, CODNEG, NOMRES, ESPECI, CODISI and TOTNEG. I parsed no price field and no VOLTOT, so put volume for those years is "not computed (holdout rule)". No record had TOTNEG = 0 in any year.

**Yearly summary.** "Underlyings" means 4-letter option roots. "≥50%" and "≥90%" mean the share of sessions in that year with at least one put trade.

| year | sessions | puts: any / ≥50% / ≥90% (all) | companies: any / ≥50% / ≥90% | non-company any (index/ETF/BDR) | put records | put trades | put vol R$ | calls ≥50% (all) |
|---|---|---|---|---|---|---|---|---|
| 2015 | 246 | 111 / 21 / 16 | 109 / 19 / 14 | 2 (1/1/0) | 83,778 | 3,340,089 | not computed (holdout) | 26 |
| 2016 | 249 | 102 / 24 / 16 | 100 / 22 / 14 | 2 (1/1/0) | 90,582 | 3,600,557 | not computed | 33 |
| 2017 | 246 | 113 / 34 / 20 | 110 / 32 / 18 | 3 (1/2/0) | 100,061 | 3,635,806 | not computed | 41 |
| 2018 | 245 | 111 / 50 / 27 | 107 / 47 / 25 | 4 (1/3/0) | 126,212 | 4,898,747 | not computed | 57 |
| 2019 | 248 | 116 / 58 / 42 | 112 / 56 / 40 | 4 (1/3/0) | 198,606 | 6,611,094 | not computed | 60 |
| 2020 | 249 | 121 / 67 / 59 | 117 / 65 / 57 | 4 (1/3/0) | 377,241 | 13,783,349 | not computed | 74 |
| 2021 | 247 | 171 / 110 / 77 | 166 / 107 / 75 | 5 (1/4/0) | 631,969 | 23,140,951 | not computed | 119 |
| 2022 | 250 | 191 / 121 / 95 | 181 / 118 / 93 | 10 (1/6/3) | 784,874 | 25,685,222 | not computed | 128 |
| 2023 | 248 | 193 / 141 / 104 | 179 / 136 / 101 | 14 (1/4/9) | 859,808 | 32,802,378 | 76,230,812,677 | 153 |
| 2024 | 251 | 202 / 149 / 110 | 182 / 144 / 107 | 20 (2/6/12) | 1,067,937 | 39,482,464 | 87,276,384,430 | 157 |
| 2025 | 250 | 207 / 142 / 111 | 181 / 137 / 108 | 26 (2/8/16) | 1,307,640 | 49,778,623 | 83,368,390,727 | 151 |
| 2026 YTD (to 2026-11-04) | 210 | 209 / 150 / 127 | 171 / 139 / 120 | 38 (1/8/29) | 1,433,168 | 41,254,278 | 133,864,879,350 | 160 |

**2025 calls, for contrast:**
- All underlyings, any / ≥50% / ≥90%: 210 / 151 / 121.
- Companies, any / ≥50% / ≥90%: 181 / 142 / 118.
- Non-company: 29.

**2025 distribution by put sessions** (the number of underlyings in each band):

| sessions with a put trade | puts | calls |
|---|---|---|
| 1-9 | 28 | 17 |
| 10-49 | 20 | 24 |
| 50-124 | 17 | 18 |
| 125-224 | 31 | 30 |
| 225-250 | 111 | 121 |

79 underlyings had a put trade on all 250 sessions.

**2025 stricter bars for puts:**

| bar | underlyings with any such day | on ≥50% of sessions | on ≥90% of sessions |
|---|---|---|---|
| ≥10 put trades in the day | 174 | 104 | 79 |
| ≥R$100k put volume in the day | 170 | 56 | 33 |
| both | 147 | 56 (53 companies + BOVA, IBOV, SMAL) | 33 |

**Constraint for the holdout:** few names had liquid puts in 2015-2017. Only 19 to 32 companies had puts on at least half the sessions. A put-price test on 2015-2022 will have a small universe.

The 2026 put volume jump comes mostly from IBOV index options: R$34.9bn in 2026 YTD against R$11.8bn in 2025.

**2025 top 40 by put sessions and calls top 40:** moved to `keranos/out/nowcast-spike/signal-catalog/put_liquidity_2025_top40_from_family_M.md` (per-ticker B3-derived data stays out of quant-harness).

**CSV: 2025, every underlying with at least one put trade (207 rows).** The same data is in `/tmp/m_liq/put_2025_exact.csv`. The version with a kind column is `/tmp/m_liq/put_2025_universe.csv`.
```
(per-underlying list moved to keranos/out/nowcast-spike/signal-catalog/put_liquidity_2025.csv: B3-derived data stays out of quant-harness)
```

## 2. Deliverable (b): family M catalog

"Instrument" counts are 2025 roots with puts on at least half the sessions, from deliverable (a). For CDA rows, the count is the overlap between the June 2026 CDA roots and the 2025 put list. The metaxon grep returned 0 hits for options, implied vol, skew, lending, rights and fund holdings. The same grep run found `procurement-signals-credit-default-prediction.md` (`status: promoted`, line 27), so the 0 hits are real absence.

| id | signal (quantity and its base) | event the market learns later (and channel) | class | source | terms | in the lake | publication lag (ONE dated evidence) | universe (from a command) | instrument (puts on ≥ half of 2025 sessions) | commodity | known results | literature | look-ahead risk |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | Put liquidity per underlying = sessions with at least one put trade / sessions in the year. Filter "tradable insurance" = at least 50% of sessions. Stricter variant: at least 10 trades and R$100k on those days. | None by itself. It is the instrument filter. The event is the one the paired integrity signal predicts (default, RJ, restatement), learned through fato relevante, results or news. | both (filter) | COTAHIST_A{yyyy}.TXT, TPMERC 070/080, local only (`~/Downloads` 2023-2026, `fishing/holdout-data` 2015-2022) | restricted: B3 forbids automated collection, personal use only, manual download only (blocked-sources.md line 9) | no (local only, must stay local under personal-use terms) | D+0. `COTAHIST_A2026.TXT` mtime 2026-11-04T20:34 holds DATA up to 20261104. | 325 company roots with cash trades in 2025 (BDI 02, ESPECI ON/PN/UNT), 276 of them on at least 125 sessions. 181 company roots with at least one put trade. | 142 (137 companies + BOVA, IBOV, SMAL, IVVB, BOVV). 111 at ≥90% of sessions. Strict bar: 56 (53 companies). | B3 market data (paid), OpLab, opcoes.net.br publish option chains (not verified this session). A filter, not an edge. | none in quant-harness research/INDEX.md | metaxon wiki/concepts: no coverage. Scout `scout-2026-11-09-forensic-accounting-short-seller-method.md` (`status: raw`) line 58 names the Cornwall question. | Whole-year liquidity used to pick a universe at the year start is look-ahead. Use trailing 250-session liquidity at each rebalance. Renames split one issuer across two roots (see method notes). |
| M2 | "Is insurance cheap": IV of OTM puts (for example 0.9 moneyness, 30-60 days) / trailing 63-session realized vol of the same stock. Alternative: put skew = OTM put IV minus ATM IV. Base: the same issuer's realized vol. | Tail event (default, RJ, restatement, fraud reveal), learned through fato relevante, results or news. The put pays at that event. | slow (rank flagged against clean names, hold 12-24 m). Timing is possible around events. | COTAHIST options (PREULT, PREOFC/PREOFV, PREEXE, DATVEN) + cash close. CDI/Selic from BCB SGS. Dividends from CVM IPE. | restricted (COTAHIST, as M1). BCB SGS and CVM allowed. | no | D+0 prices (as M1). COTAHIST has no IV field, so IV must be computed. | 137 companies with puts on at least half the 2025 sessions | 137 (53 under the strict bar) | OpLab, opcoes.net.br, B3 market data publish or sell IV per series (not verified). The edge is only the join of IV with keranos integrity flags. | none | no coverage (the "implied vol", "skew", "put option" greps returned 0 files). Scout raw line 58. | The closes are not synchronous (see the note after the table). Strikes are adjusted for dividends in place, so PREEXE changes. For 2015-2022, IV may be computed only inside holdout.py. |
| M3 | Put/call trade ratio = put trades / call trades over 21 sessions. Base: the same underlying's call trades. | As M2 | timing | COTAHIST TOTNEG for TPMERC 070/080 | restricted (as M1) | no | D+0 (as M1) | 181 company roots with at least one put trade in 2025 | 137 | Commodity: brokers and OpLab publish it (not verified) | none | no coverage | Low (same-day counts). Market-maker series inflate counts: NOMRES contains "FM" on 183,954 of 1,307,640 put records in 2025. Expiry weeks spike. Exclude FM series or normalize. |
| M4 | FII and BDR daily prices. FII close and volume (BDI 12, codes ending 11). BDR close (ESPECI DR*, BDI 34/35/36) against the foreign share × FX. | FII: payout cut, learned through the CVM monthly report and B3 notices (F1). BDR: issuer results abroad (SEC 6-K / 10-Q). | FII: timing. BDR: slow. | COTAHIST cash market, TPMERC 010 | restricted (as M1) | no | D+0 (as M1) | FII: 430 roots (446 codes) traded in 2025, 300 codes on at least 125 sessions. BDR: 1,087 roots (1,091 codes), 441 codes on at least 125 sessions. | FII: 0 (0 of 430 FII roots appear in any option record). BDR: 1 (JBSS). 23 BDR roots have any option trade. | Every broker, Status Invest, Funds Explorer, Economatica (not verified) | F1 FII payout change: REAL but SMALL in search, holdout and audit. Forward 2026 INCONCLUSIVE (INDEX.md). | no coverage | COTAHIST prices are not adjusted for distributions or quota splits (F1 found splits that read as 90% cuts). BDR ratio changes happen in place (FATCOT). |
| M5 | Fund long positioning = shares held by investment funds / shares outstanding (CVM FRE/FCA), and its 3-month change | Institutional flows finish later. The information behind them becomes public through results or fato relevante. | slow | CVM FI CDA `cda_fi_BLC_4_YYYYMM.csv` (TP_APLIC "Ações"), `dados.cvm.gov.br/dados/FI/DOC/CDA/DADOS/`. META: `meta_cda_fi_txt.zip` (field DT_CONFID_APLIC "Prazo de confidencialidade da aplicação"). | allowed with robots rules: Crawl-Delay 10, no /api/ (blocked-sources.md line 29) | yes, partial: `gs://keranos-lake/cvm-raw-smoke/files/FI/DOC/CDA/` (HIST 2022, monthly 2026-01..2026-09, CONFID 2026-10, META). History 2005-2021 and 2023-2025 is missing. | Lake manifest for `cda_fi_202609.zip`: last_modified "Tue, 03 Nov 2026 03:57:12 GMT" (M+34), 15,630,868 bytes against 26,961,205 for the mature 202606 file. In 202606 BLC_4, 26,114 of 41,169 "Ações" rows have DT_CONFID_APLIC = DT_COMPTC + 90 d (public from 2026-09-28). | 296 share roots held by funds (June 2026, 2,400 fund classes) | 128 of 296 | Quantum Axis, Economatica, Mais Retorno, Comdinheiro sell fund portfolios (not verified) | none. Nearest test: B1 insider forms (VLMO), FAIL. | no coverage (the "fund holdings / 13F / institutional ownership / CDA" grep hit only unrelated files) | DT_COMPTC is the month end, not the publication date. CVM rewrites the file in place: it grows as confidential rows open and late filings arrive. Date each row as max(first lake version that holds it, DT_CONFID_APLIC). Never use the current file for a past month. Rule number "Res. CVM 172" comes from sayari-br-source-map line 80 and is not verified here. The data confirms the 90-day and 180-day periods. |
| M6 | Fund short book = shares under "Obrigações por ações e outros TVM recebidos em empréstimo" / shares outstanding, per issuer. Companion: shares lent out ("Ações e outros TVM cedidos em empréstimo"). | The short thesis (bad news), learned through results, fato relevante or a short report | slow (also timing at the reveal) | CDA BLC_4, as M5 | allowed (as M5) | yes, partial (as M5) | June 2026: 10,347 of 12,917 short-book rows had a 90-day confidentiality date. `cda_fi_CONFID_202606.csv` holds 8,689 rows, all at 180 days, with no asset id. Evidence of a 90-day hide: `cda_fie_CONFID_202610.csv` (lake v=20261103T035106Z) holds DT_COMPTC 2026-10-31 with DT_CONFID_APLIC 2027-01-29. | 216 share roots in fund short books (582 fund classes). Lent side: 213 roots, 573 classes. | 127 of 216 | No product seen (not verified). The keranos-only edge is the join with group integrity flags. | none | no coverage (the "short interest / short sell" grep hit only `deep-learning-statistical-arbitrage.md`, which has no `status:` line and is off-topic). Scout raw lines 22 and 39. | As M5. It covers investment funds only, not 4373 foreign investors or bank books, so it is a partial short-interest measure. About 80% of rows become visible only at M+90. |
| M7 | Market-wide short interest and lending fee per stock (B3 BTB open positions, daily) | As M6 | both | B3 BTB statistics | blocked: B3 forbids automated collection, personal use (blocked-sources.md line 9) | no | not computed (blocked) | not computed (blocked) | unknown (blocked) | B3 itself and data vendors | none | no coverage | not applicable |
| M8 | Rights discount d = 1 − right close / (base close − S). Base: intrinsic value. Reference test G1. | Offer settlement. The market learns the final take-up through the Anúncio de Encerramento. | timing | COTAHIST rights (ISIN class Dnn, TPMERC 010) + CVM SRE offers + IPE | restricted (COTAHIST) + allowed (CVM) | no (local `out/nowcast-spike/rights/`) | D+0 prices. S comes from point-in-time offer documents (PREREG-G1). | 249 rights (`rights/rights.csv`, 2023-2025), 515 right-days (`right_days.csv`) | not applicable (the right is the instrument) | No product seen (not verified) | G1 PREREG frozen 2026-11-04 (`PREREG-G1.sha256`). There is no RESULTS file and no ledger row for family "rights", so no verdict is recorded. | no coverage (the "rights offering / subscription right" grep returned 0) | Handled in PREREG-G1: S is point-in-time, and 2026 is the forward sample. |

**M2 feasibility (IV is not in COTAHIST).** You can compute IV from these pieces:
- Option price and strike: PREULT, or the close quotes PREOFC/PREOFV. Both quotes are above 0 on only 386,785 of 1,307,640 put records in 2025 (29.6%).
- Expiry: DATVEN.
- Underlying: the cash close.
- Rate: CDI from BCB SGS.
- Dividends: an estimate up to expiry.

All 1,307,640 put records in 2025 have a NOMRES first token that ends in "E". This fits European style, but I did not check it against B3 documents. If it holds, the closed-form Black-Scholes formula fits.

The main limit: COTAHIST does not give the underlying price at the time of the option trade. The option's last trade and the stock close are not synchronous, so IV will be noisy.

A clean IV needs one of these:
- Intraday synchronized quotes.
- A licensed IV or option-chain feed.

## 3. Operator decisions

- **AGUARDA-OP(B3 price source 2026 forward):** COTAHIST is personal-use and manual download only. Any forward sample (puts, FII, BDR, rights) needs one of these:
  - The owner keeps downloading COTAHIST by hand.
  - A licensed feed (B3 UP2DATA or a vendor). I did not check the cost.
- **AGUARDA-OP(IV data):** Choose between two routes for M2:
  - Compute IV locally from COTAHIST. It costs nothing, but it is noisy: close bid/ask exists on 29.6% of put records and the closes are not synchronous.
  - License a source with synchronized underlying prices. I did not check the price.
- **AGUARDA-OP(holdout read):** `fishing/holdout-data/MANIFEST.txt` says "Only holdout.py may read this folder." I read the 2015-2022 files under the explicit count-only authorization in this task. I parsed only DATA, TPMERC, CODNEG, NOMRES, ESPECI, CODISI and TOTNEG, plus cash NOMRES for names. I parsed no prices and no VOLTOT, and I made no join. Either ratify this read, or move the count into holdout.py.
- **AGUARDA-OP(securities lending / short interest):** This data is B3-only and blocked. The only path is a license. M6 (the CDA fund short book) is a free partial substitute.
- **AGUARDA-OP(CDA backfill):** The lake holds only a smoke subset (2022 HIST and 2026-01..09). M5 and M6 need the 2005-2025 history with dated versions. This goal does not build mirrors.
- **AGUARDA-OP(G1 verdict):** PREREG-G1 is frozen and its data is built, but no result is recorded. Decide whether G1 runs.

## 4. Method notes

**Layout check.** Positions match the spec. Verified on PETR puts of 2025-06-02:
- `PETRS285`: TPMERC 080, PREEXE 0000000002777 (strike 27.77), DATVEN 20250718, TOTNEG 1, VOLTOT 33000 (R$330.00), CODISI BRPETRACNOR9.
- Files are 245 characters per line plus CR.

**Underlying mapping rule.**
- Root = CODNEG[0:4].
- Option records carry the underlying's ISIN in CODISI, not their own ISIN. On 2025-06-02, PETR put records split into 21 with BRPETRACNOR9 (the PETR3 ISIN) and 277 with BRPETRACNPR6 (the PETR4 ISIN).
- Root equals CODISI[2:6] in every (root, type, year) group from 2015 to 2026: 0 mismatches, and 0 groups with more than one ISIN root.
- Issuer name = the most frequent cash NOMRES among codes made of the root plus digits (for example PETR3 and PETR4).
- Kind = the top ESPECI of the option records: CI = ETF, IBO = index, DR* = BDR, anything else = company.

**Known failure cases.**
1. One root covers several share classes: PETR ON+PN, BBDC, ITUB, CPLE ON/PNA/PNB. Counts are per issuer. Use CODISI for class-level counts.
2. Renames split one issuer across two roots inside a year: MRFG 182 / MBRF 68 (both MARFRIG), EMBR 211 / EMBJ 39, CCRO 81 / MOTV 169, NTCO 123 / NATU 127, ELET 216 / AXIA 34. Year-over-year joins on the root break.
3. A redomicile changes the kind. In 2025, JBSS records split into ESPECI "ON NM" 9,264 and DR2 2,833. In 2026 the top ESPECI is DR2, so JBSS counts as a BDR. This lowers the 2026 company count.
4. Non-company roots: index IBOV/SMLL, ETFs (BOVA, SMAL, BOVV, IVVB, GOLD and others), BDRs (XPBR, ROXO, INBR, NVDC and others). Brazilian-operating issuers listed abroad, such as XP, Nu, Inter and Aura, appear as BDR roots.
5. The denominator is every session of the year. Firms listed or delisted mid-year (BRFS, MRFG) look less liquid than they were.
6. I did not map roots to CNPJs. The robust path is CODISI to the CVM registry.
7. The CDA overlap compares June 2026 holdings with 2025 put liquidity. Renames between the two periods (ELET to AXIA, MRFG to MBRF) cause misses: BPAN, BRFS, ELET, GUAR, JBSS, MRFG, NEOE, ODPV and PETZ have liquid puts but are not in the June 2026 CDA long list.

**Commands (verbatim).** The full scripts are kept at `/tmp/m_liq.py` and `/tmp/m_sum.py`.
```
LC_ALL=C awk 'substr($0,1,2)=="01" && substr($0,25,3)=="080" && substr($0,13,4)=="PETR" && substr($0,3,8)=="20250602" {printf "DATA=%s BDI=%s COD=[%s] TPM=%s NOM=[%s] ESP=[%s] PREULT=%s TOTNEG=%s VOLTOT=%s PREEXE=%s DATVEN=%s ISIN=%s\n", substr($0,3,8),substr($0,11,2),substr($0,13,12),substr($0,25,3),substr($0,28,12),substr($0,40,10),substr($0,109,13),substr($0,148,5),substr($0,171,18),substr($0,189,13),substr($0,203,8),substr($0,231,12); n++} n>=3{exit}' ~/Downloads/COTAHIST_A2025.TXT
LC_ALL=C awk 'substr($0,1,2)=="01" && substr($0,13,4)=="PETR" && substr($0,3,8)=="20250602" {tp=substr($0,25,3); k=tp" "substr($0,231,12)" "substr($0,40,10); if(tp=="010") k=k" "substr($0,13,12); c[k]++} END{for(k in c) print c[k], k}' ~/Downloads/COTAHIST_A2025.TXT | sort -k2
LC_ALL=C awk 'substr($0,1,2)=="01" && (substr($0,25,3)=="070"||substr($0,25,3)=="080") && substr($0,148,5)+0==0 {z++} substr($0,1,2)=="01" && (substr($0,25,3)=="070"||substr($0,25,3)=="080"){n++} END{print "opt recs",n,"zero-trade",z}' ~/Downloads/COTAHIST_A2023.TXT
for y in 2015 2016 2017 2018 2019 2020 2021 2022 2023 2024 2025 2026; do python3 /tmp/m_liq.py $y & done; wait
python3 /tmp/m_sum.py summary ; python3 /tmp/m_sum.py dist ; python3 /tmp/m_sum.py top40 ; python3 /tmp/m_sum.py csv > /tmp/m_liq/put_2025_universe.csv
awk -F';' 'BEGIN{OFS=";"} {print $1,$2,$4,$5}' /tmp/m_liq/put_2025_universe.csv > /tmp/m_liq/put_2025_exact.csv
for y in 2015..2026: awk -F'\t' 'NR>1 {split($8,a,":"); if(a[1]!=$1) n++; if(index($8,",")>0) m++} END{print y, "mismatch_top", n+0, "multi_isin_root", m+0}' $y.tsv
LC_ALL=C awk 'substr($0,1,2)=="01"{d=substr($0,3,8); if(d>m)m=d} END{print "max date 2026:",m}' ~/Downloads/COTAHIST_A2026.TXT
stat -f "%Sm %N" -t "%Y-%m-%dT%H:%M" ~/Downloads/COTAHIST_A2026.TXT
```

**`m_liq.py` core.** It streams each file in bytes and keeps only TIPREG 01 lines.
- For TPMERC 070/080: key = (CODNEG[0:4], TPMERC).
- It counts distinct DATA where TOTNEG > 0, sums TOTNEG, and records the top values of CODISI[2:6], NOMRES and ESPECI.
- It sums VOLTOT/100 only when the year is outside 2015-2022.
- Sessions = distinct DATA over all type-01 lines.

**Inline Python passes** (heredocs, run on `~/Downloads/COTAHIST_A2025.TXT` only):
1. Strict pass. Per (root, day) it sums put TOTNEG and VOLTOT, then counts days with ≥10 trades, ≥R$100k, or both. Output: `/tmp/m_liq/2025_strict.tsv`.
2. Style and quote pass. Per type it reads the last character of the NOMRES first token, counts NOMRES that contain "FM", and counts records with PREOFC>0 and PREOFV>0.
3. Cash universe pass. On TPMERC 010 it collects distinct codes by BDI and ESPECI prefix, and counts codes with at least 125 sessions.
4. Overlap pass. It intersects FII roots (BDI 12), BDR roots (ESPECI DR*) and CDA roots with the 2025 put roots.

**CDA commands** (lake only, account `CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com`):
```
gsutil ls -l -r gs://keranos-lake/cvm-raw-smoke/files/FI/DOC/CDA/
gsutil cat "gs://keranos-lake/cvm-raw-smoke/manifest/FI/DOC/CDA/DADOS/cda_fi_202609.zip/v=20261103T035712Z-48e77deb5c06edd2.json"
gsutil -q cp <META zip, cda_fie_CONFID_202610.csv, cda_fi_202606.zip> /tmp/mcda/ ; unzip -o -q cda_fi_202606.zip cda_fi_BLC_4_202606.csv cda_fi_CONFID_202606.csv
```
A Python pass over `cda_fi_BLC_4_202606.csv` (latin-1, `;`) does three things:
- It counts rows per TP_APLIC.
- It counts the DT_CONFID_APLIC − DT_COMPTC days.
- It counts distinct CD_ATIVO roots that match `[A-Z0-9]{4}(3|4|5|6|11)`.

**Literature grep:**
```
cd ~/projects/personal/metaxon/wiki/concepts/ && for t in "implied vol" "volatility skew|vol skew|smirk" "put option|options market|option-implied" "short interest|short sell|short-sell" "securities lending|stock lending|borrow fee|lending fee" "fund holdings|mutual fund holding|13F|institutional ownership|CDA" "FII|REIT|fundo imobili" "BDR|depositary receipt" "rights offering|subscription right|direito de subscri" "variance risk premium|crash risk|tail risk" "Cornwall|Burry|short seller"; do rg -l -i -e "$t" .; done
```

**Compliance.**
- I contacted no B3 host.
- I wrote files only in `/tmp`: `/tmp/m_liq/`, `/tmp/mcda/`, `/tmp/m_liq.py`, `/tmp/m_sum.py`.
- I computed no return and no price statistic from the 2015-2022 files.
- I joined no signal with returns.
- Time used: about 30 minutes.
