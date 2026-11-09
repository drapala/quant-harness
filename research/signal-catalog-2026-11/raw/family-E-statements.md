## Family E: structured financial statements (CVM DFP/ITR)

All 14 candidates can be built from structured CVM data. Two parts are only partly structured:
- **Supplier finance (E11):** CVM has no fixed account for it. Only 45 of 341 listed filers show it as their own balance-sheet line.
- **Going-concern and emphasis paragraphs (E13):** the parecer CSV has no code for them. They exist only as free text in that same CSV.

The auditor opinion type is a structured field (E12). Restatements can be detected and dated from the index file (E14). The statement CSVs keep only the latest version, which makes point-in-time a real trap.

**Shorthand used in the table**
- **DFP pkg:** dataset page https://dados.cvm.gov.br/dataset/cia_aberta-doc-dfp. Data files are `/dados/CIA_ABERTA/DOC/DFP/DADOS/dfp_cia_aberta_YYYY.zip`, which hold the index, BPA, BPP, DRE, DRA, DFC_MD, DFC_MI, DMPL, DVA (con and ind), composicao_capital and parecer. META is `/dados/CIA_ABERTA/DOC/DFP/META/meta_dfp_cia_aberta_txt.zip` (Last-Modified 2026-11-08 10:34 GMT).
- **ITR pkg:** the same layout under `/DOC/ITR/`. The ITR META parecer file has `TP_RELAT_ESP` (type of review report) instead of `TP_RELAT_AUD`.
- **Terms-CVM:** paced. robots.txt sets Crawl-Delay 10 and disallows `/api/` (blocked-sources.md, 2026-11-03). The dataset page states the ODbL licence.
- **Lake-E:** "in audit". The CVM mirror (branch `ingest-cvm-cia-aberta`, whole `/dados/` tree) is still in audit; the latest folder is `out/cvm-audit/round3-fixcheck`. In the lake, `gs://keranos-lake/cvm-raw-smoke/` has VLMO, CGVN, CDA and RECOMPRA objects but no DFP or ITR object (387 objects). On disk, `cvm-cache/itr/` holds only the ITR index plus BPA_con and BPP_con for 2020-2026. No DFP, no ITR DRE/DFC/DVA, no parecer.
- **Lag-DFP:** DT_RECEB minus DT_REFER for FY2025, version 1, listed firms, n=341. Median 77 d, p10 55, p90 90, max 280. 321 of 341 filed within 90 d. The open-data copy is refreshed weekly ("atualizados semanalmente com as eventuais reapresentações" on the dataset page). Archived evidence: the Wayback capture `web.archive.org/web/20260326223611/https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/DFP/DADOS/dfp_cia_aberta_2025.zip` is 8,024,426 bytes. The same file is 12,863,166 bytes today, so on 2026-03-26 (day 85) FY2025 was only partly there. The capture comes from the on-disk `out/cvm-audit/archive-probe/analysis.json`.
- **Lag-ITR:** Q2-2026 version 1 from the on-disk `itr_cia_aberta_2026.csv` (mtime 2026-11-05). n=330, median 43 d, p90 45, max 101. The 2025 quarters are the same shape (median 43, p90 45).
- **U:** firms in the FCA 2025 valor_mobiliario file with Mercado = Bolsa and ordinary or preferred shares: 370 CNPJs. 341 of them have an FY2025 DFP. 322 of those have the standard non-financial layout, meaning DRE 3.01 is "Receita de Venda de Bens e/ou Serviços". 288 file consolidated statements; the others use the individual statements.
- **Lit:** metaxon has no coverage for family E, so every row cites a primary paper.
- **Known:** quant-harness `research/INDEX.md` has no family-E row. The closest is B2 (new PGFN group tax debt over 21 d), which FAILED in the search.

| id | signal (quantity and its base) | event the market learns later (channel) | class | source | terms | in the lake | publication lag | universe (latest year) | instrument | commodity | known results | literature | look-ahead risk |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | Sloan balance-sheet accruals: [(ΔCA 1.01 − Δcash and ST investments 1.01.01+1.01.02) − (ΔCL 2.01 − ΔST debt 2.01.04 − Δtax payable 2.01.03) − dep. DVA 7.04.01] / **average total assets** (1, t and t−1) | earnings reversal in later ITR/DFP; restatement (ENET re-presentation); CVM inquiry (IPE fato relevante) | slow | DFP pkg | Terms-CVM | Lake-E | Lag-DFP | 314 of 322 non-financial U firms | see family M | accruals: no BR vendor found this session (not verified) | Known: none | Sloan 1996, The Accounting Review 71(3) | Statement CSVs keep only the latest version. 40 U firms re-presented FY2025. The as-of date must be the version-1 DT_RECEB plus 7 d, with version-1 values from an archive. 2.01.03 holds all taxes, not only income tax, so the prereg must pin the definition. |
| E2 | Cash-flow accruals: (net income 3.11 − CFO 6.01 from DFC_MI, or DFC_MD 6.01 as fallback) / **average total assets** | same as E1 | slow | DFP pkg | Terms-CVM | Lake-E | Lag-DFP | 314 (t, also 314 with t−1 CFO) | see family M | not verified | Known: none | Hribar & Collins 2002, JAR; Sloan 1996 | Same version trap as E1. 3.11 includes discontinued operations (3.10), so the prereg must pin 3.09 or 3.11. |
| E3 | Beneish M components, all from fixed codes: DSRI (1.01.03/3.01) 298; GMI (3.01, 3.02) 294; AQI (1, 1.01, 1.02.03, 1.01.02) 314; SGI (3.01) 299; DEPI (DVA 7.04.01 and 1.02.03) 294; SGAI (3.04.01+3.04.02 over 3.01) 298; LVGI (2.01+2.02 over 1) 314; TATA ((3.09 − CFO) over 1) 320. Base for each ratio: as named. | restatement; CVM sanction (PAS); fraud fato relevante (IPE) | slow | DFP pkg | Terms-CVM | Lake-E | Lag-DFP | all 8 components: 286 | see family M | **control, not edge**: Partnr.ai sells the B3 M-score; GuruFocus publishes the Beneish M-score per B3 ticker (BSP:PETR4 page, web search 2026-11-09) | Known: none | Beneish 1999, FAJ; Beneish, Lee & Nichols 2013, FAJ | No component is missing from the structure. Depreciation is a fixed code only in the DVA. 1.02.03 includes right-of-use 1.02.03.02 since IFRS 16, which biases DEPI and AQI. Banks and insurers have no 3.02. |
| E4 | Dechow F-score inputs. RSST accruals (WC, NCO, FIN from 1.01, 1.01.01, 1.01.02, 1.02.01.01-03, 1.02.02, 2.01, 2.01.04, 2.02, 2.02.01) over avg TA. ΔRec/avg TA, ΔInv/avg TA, soft assets (1 − 1.02.03 − 1.01.01)/1, %Δ cash sales (3.01 − Δ1.01.03), ΔROA, issuance (DMPL 5.04.01 ≠ 0) | misstatement or restatement (AAER-like): CVM PAS, re-presentation | slow | DFP pkg | Terms-CVM | Lake-E | Lag-DFP | ΔRec/ΔInv/soft/Δcash sales: 299. Issuance: 122 of 295 listed firms in DMPL_con have a nonzero 5.04.01. RSST: not computed (needs its own pass). ΔROA: not computed (needs t−2 assets from a second zip) | see family M | no vendor found this session | Known: none | Dechow, Ge, Larson & Sloan 2011, CAR; Richardson et al. 2005, JAE | Debt issuance is only in non-fixed DFC lines, so it is text-matched. The keyword list must be frozen. Same version trap as E1. |
| E5 | (a) receivables growth (1.01.03, plus 1.02.01.04 long-term) minus revenue growth (3.01). (b) inventory growth (1.01.04) minus COGS growth (abs 3.02). Base: own t−1 value. | allowance for doubtful accounts / write-off, revenue reversal, or inventory write-down in a later ITR | slow | DFP pkg (ITR quarterly variant possible) | Terms-CVM | Lake-E | Lag-DFP | (a) 298, (b) 228 | see family M | not verified | Known: none | Thomas & Zhang 2002, RAS; Abarbanell & Bushee 1998, TAR | Growth on small bases explodes, so the prereg needs a floor. A seasonal quarter-end must use year-over-year comparisons. |
| E6 | Intangibles growth (1.02.04) minus revenue growth (3.01). Alternative: 1.02.04 / total assets 1. Proxy for capitalized costs. | impairment 3.04.03 in a later DFP | slow | DFP pkg | Terms-CVM | Lake-E | Lag-DFP | 283 | see family M | not verified | Known: none | Lev & Sougiannis 1996, JAE; Cooper, Gulen & Schill 2008, JF (asset growth) | Acquisitions and concession assets (ICPC 01) move 1.02.04 with no capitalization choice. Development-cost capitalization is only in the notes. |
| E7 | Capex / depreciation. Capex = non-fixed DFC_MI 6.02 lines matched by text (acquisitions or additions to PP&E or intangibles, disposal words excluded). Depreciation = DVA 7.04.01. | asset quality shows up later: impairment, or lower revenue after underinvestment | slow | DFP pkg | Terms-CVM | Lake-E | Lag-DFP | 231 (both nonzero) | see family M | not verified | Known: none | Titman, Wei & Xie 2004, JFQA | The label is a text match (C-068). 180 distinct line names; disposal lines like "Compra e venda de Imobilizado" had to be excluded. The pattern must be frozen and ≥2 matches checked. |
| E8 | Interest coverage: EBIT 3.05 / abs(financial expenses 3.06.02). Alternative base: DVA 7.08.03.01 "Juros". | covenant breach or waiver, downgrade, restructuring, RJ/RE request (IPE fato relevante) | slow | DFP pkg | Terms-CVM | Lake-E | Lag-DFP | 299 (3.06.02); 276 (DVA Juros) | see family M | Status Invest publishes Dív. líquida/EBIT; GuruFocus and InvestingPro publish Altman Z per B3 ticker (web search) | Known: closest is B2 (PGFN tax debt), FAIL | Campbell, Hilscher & Szilagyi 2008, JF; Altman 1968, JF | 3.06.02 includes FX and derivative losses, so the prereg must pin which base. The level is public, so the trend or stress interaction is the candidate. |
| E9 | Net debt / EBITDA and its change: (2.01.04 + 2.02.01 − 1.01.01 − 1.01.02) / (3.05 + DVA 7.04.01) | same as E8 | slow | DFP pkg | Terms-CVM | Lake-E | Lag-DFP | 322 (t and t−1) | see family M | **commodity level**: Status Invest publishes Dív. líquida/EBITDA free per ticker (web search 2026-11-09) | Known: B2 closest, FAIL | Dichev 1998, JF; Campbell, Hilscher & Szilagyi 2008 | The debt lines include lease debt (2.01.04.03 / 2.02.01.03 "Financiamento por Arrendamento"). The prereg must decide to include or exclude it. Use only the trend, never the level. |
| E10 | Short-term debt share: 2.01.04 / (2.01.04 + 2.02.01). Base: total loans and debentures. | refinancing failure, rollover at stress terms, RJ (IPE) | slow (quarterly from ITR possible) | DFP pkg; ITR pkg BPP on disk | Terms-CVM | Lake-E (ITR BPP_con local) | Lag-DFP; Lag-ITR | 284 (debt > 0 in t and t−1). ITR 2026-03-31: 281 firms with debt lines | see family M | not verified | Known: none | Diamond 1991, QJE; Almeida et al. 2012, Critical Finance Review | A covenant breach reclassifies long-term to short-term debt. That reclassification is itself the event (IAS 1), so the prereg must decide whether it is signal or label. |
| E11 | Supplier finance (risco sacado / forfait / confirming / fornecedores convênio) balance / (Fornecedores 2.01.02 + that line), and its change | reclassification to debt, banks cut lines, RJ (IPE). Americanas is an illustration only, not a test. | slow | DFP pkg and ITR pkg BPP, **non-fixed lines only**. The fixed chart has only 2.01.02.01 Nacionais and 2.01.02.02 Estrangeiros. Full disclosure (terms, ranges, amounts) is in the notes only (ENET document/PDF). | Terms-CVM | Lake-E | Lag-DFP; Lag-ITR | 45 of 341 U firms in FY2025 (BPP con or ind, nonzero matched line); 43 in the FY2024 comparative column. ITR 2026-06-30: 40 | see family M | none found | Known: none | IASB IAS 7/IFRS 7 amendments "Supplier Finance Arrangements" (May 2023). CPC Revisão 24 / Res. CVM 197/2023: taken from the brief, **not verified** | Splitting out the line is the firm's choice, so absence is not zero. The text label had false positives ("Convênio de Cooperação Técnica"); those were removed. Firms that do not split the line need the notes. |
| E12 | Auditor opinion type `TP_RELAT_AUD` from `dfp_cia_aberta_parecer_YYYY.csv`: Sem Ressalva / Com Ressalva / Negativa de Opinião / Adverso. **Structured.** | next opinion, delisting, RJ, CVM action | both (dated at DT_RECEB) | DFP pkg parecer file (META `meta_dfp_cia_aberta_parecer.txt`). ITR equivalent: `TP_RELAT_ESP` | Terms-CVM | Lake-E | Lag-DFP (same document) | 341 filled. FY2025 U: 325 clean, 11 qualified, 4 disclaimer, 1 adverse | see family M | free in CVM open data, so anyone can compute it | Known: none | Dopuch, Holthausen & Leftwich 1986, JAE | Only 16 non-clean opinions in a year, so power is small. A re-presentation can change the opinion; use the version-1 row from an archive. |
| E13 | Material uncertainty about going concern (NBC TA 570 heading) or emphasis paragraph in `TXT_PARECER_DECL`. A text field inside the structured CSV; not coded. | RJ/RE request, default (IPE fato relevante) | both | DFP pkg parecer file | Terms-CVM | Lake-E | Lag-DFP | going concern: 34 (strict heading regex), 39 (loose); "ênfase" in any case: 92. Positive control "principais assuntos de auditoria": 333 of 341 | see family M | not verified | Known: none | Kausar, Taffler & Tan 2009, JAR ("The going-concern market anomaly") | Text label (C-068). 3 matches were checked and are genuine. The standard auditor-responsibility boilerplate also contains "incerteza relevante ... continuidade operacional", so the 40-character window must stay frozen. |
| E14 | Re-presentation event: a row with `VERSAO` ≥ 2 in the index file, which carries its own `ID_DOC` and `DT_RECEB` | the restatement itself (RAD/ENET); the reason ("motivo da reapresentação") is only inside the ENET document | both (event, and a label for E1-E5) | DFP pkg and ITR pkg index CSV | Terms-CVM | Lake-E (ITR index local) | V2+ DT_RECEB, FY2025: median 90 d, max 275 d (49 rows) | FY2025 DFP: 40 U firms. ITR: Q1/Q2/Q3-2025 = 39/31/15; Q1/Q2-2026 = 16/19 | see family M | RAD shows versions publicly; no vendor score found | Known: none | Palmrose, Richardson & Scholz 2004, JAE | Many re-presentations are clerical and quick (Energisa filed versions 1-3 between 2026-03-12 and 2026-03-13). The prereg must filter on lag, or on a value change measured against archived version-1 values. |

### Operator decisions
- AGUARDA-OP: choose the history source for DFP and ITR 2010-2025. Option 1: wait for the CVM mirror audit to converge. Option 2: approve a one-off local download, paced at 10 s. The directory listing shows 16 DFP yearly zips of 8-13 MB each, about 170 MB.
- AGUARDA-OP: choose the point-in-time source for version-1 values. The statement CSVs keep only the latest version: 0 of 442 firm-periods in BPA_con have more than one version. Options: (a) Wayback captures of the yearly zips (2023 and 2024 each have 3 captures, the 2025 zip has 2), (b) the mirror's archive stage, (c) per-version ENET documents through `LINK_DOC` on rad.cvm.gov.br. That host is not in blocked-sources.md and its terms are not checked.
- AGUARDA-OP: for E11, decide between the 45-firm voluntary-line subset and a notes extractor (keranos already has `modules/chunking-engine`). Without the notes, there is no measure for the other firms.
- AGUARDA-OP: universe. Choose between the FCA 2025 snapshot and the FCA of each year (2021-2025 are on disk). 16 of the 370 firms have an end date on every share row.
- AGUARDA-OP: lease debt in E9 and E10, include or exclude, pinned in the prereg.
- AGUARDA-OP: the brief allowed one yearly zip "of a few MB". The DFP 2025 zip I downloaded is 12.9 MB, about the size of every recent DFP zip. Please confirm this is acceptable.

### Excluded and why
- **Altman Z, Ohlson O, Merton DD:** they need the market value of equity. The price source is blocked (B3). The book-only Altman Z'' is a commodity (GuruFocus, InvestingPro). Keep it as a control.
- **Piotroski F:** a commodity (InvestingPro, TradingView, GuruFocus). Control only.
- **Revenue, EBITDA and margin levels:** public level series that the market already prices.
- **Bank and insurer metrics:** 19 of the 341 filers use a non-standard layout. Bacen IF.data is a better source.
- **Covenant, waiver and debt-maturity schedules:** only in the notes.
- **Quarterly ITR variants of E1-E9:** ITR DRE, DFC and DVA are not on disk. Not computed.
- **ITR review-report type (`TP_RELAT_ESP`):** the field exists, but the ITR zip was not downloaded. Not computed.

### Method notes
Commands run for counts (verbatim, heredoc bodies included; /tmp/famE holds the downloads):

Network requests (dados.cvm.gov.br, ≥11 s apart; no B3 host; no /api/):
```
cd /tmp/famE && ... curl -sS -A "keranos-research/0.1 (personal, paced 10s)" -o dfp_dataset.html ... https://dados.cvm.gov.br/dataset/cia_aberta-doc-dfp; sleep 11; ... -o dfp_dadosdir.html .../dados/CIA_ABERTA/DOC/DFP/DADOS/; sleep 11; ... -o dfp_metadir.html .../dados/CIA_ABERTA/DOC/DFP/META/
UA=...; curl -sS -A "$UA" -D meta_dfp.hdr -o meta_dfp_cia_aberta_txt.zip .../DFP/META/meta_dfp_cia_aberta_txt.zip; sleep 11; curl ... -D dfp2025.hdr -o dfp_cia_aberta_2025.zip .../DFP/DADOS/dfp_cia_aberta_2025.zip; sleep 11; curl ... -D meta_itr.hdr -o meta_itr_cia_aberta_txt.zip .../ITR/META/meta_itr_cia_aberta_txt.zip
```
Results: 200 6794 / 200 12863166 / 200 6792. Six requests in total.

Universe, filing lag and re-presentations:
```
python3 - <<'EOF'
import zipfile,csv,io,collections,datetime as dt,statistics as st
F='/Users/drapala/projects/personal/keranos/out/nowcast-spike/cvm-cache/cvmref/fca_cia_aberta_valor_mobiliario_2025.csv'
U=set(); Uactive=set()
for r in csv.DictReader(open(F,encoding='latin1'),delimiter=';'):
    if r['Mercado']=='Bolsa' and r['Valor_Mobiliario'] in ('Ações Ordinárias','Ações Preferenciais'):
        U.add(r['CNPJ_Companhia'])
        if not r['Data_Fim_Negociacao']: Uactive.add(r['CNPJ_Companhia'])
...
fy=[r for r in idx if r['DT_REFER']=='2025-12-31']
v1=[r for r in fy if r['VERSAO']=='1' and r['CNPJ_CIA'] in U]
lags=sorted((dt.date.fromisoformat(r['DT_RECEB'])-dt.date(2025,12,31)).days for r in v1)
multi=collections.Counter(r['CNPJ_CIA'] for r in fy if r['CNPJ_CIA'] in U)
rep=[r for r in fy if r['CNPJ_CIA'] in U and r['VERSAO']!='1']
EOF
```
Output: U 370 (354 with an empty end date) | 341 with FY2025 DFP | V1 lag n 341 min 34 p10 55 p50 77 p90 90 max 280, ≤90 d: 321 | >1 version: 40 | re-presentation rows 49, p50 90, max 275.

Version check: `vers[(CNPJ,DT_REFER)]` over BPA_con, compared with the index max VERSAO. Output: 442 firm-periods, 0 with more than one version, 442 of 442 equal to the index max.

Coverage per signal: one script over the DFP 2025 zip. For each U firm with FY2025 it uses con if the firm appears in BPA_con, else ind. It loads fixed (`ST_CONTA_FIXA=='S'`) values for ÚLTIMO (t) and PENÚLTIMO (t−1). Non-financial means `DS_CONTA` of 3.01 equals "Receita de Venda de Bens e/ou Serviços". The helper `has(c, accounts, years, nonzero)` requires the rows to exist and the listed accounts to be nonzero. Output lines:
`UF 341 | consolidated 288 | nonfin 322`; E1 314; E2 314; E2b 314; DSRI 298; GMI 294; AQI 314; SGI 299; DEPI 294; SGAI 298; LVGI 314; TATA 320; all 8: 286; Dechow set 299; Rec−Rev 298; Inv−COGS 228; Intangibles 283; E9(3.06.02) 299; E9b(DVA Juros) 276; NetDebt/EBITDA 322; ST debt share 284; lease lines 322.

Capex, tightened:
```
capre=re.compile(r'(aquisi|adiç|adic|compra|investimento).{0,30}(imobilizado|intang)',re.I); neg=re.compile(r'venda|aliena|baixa|recebimento',re.I)
```
over DFC_MI 6.02 rows plus DVA 7.04.01 ≠ 0. Output: 244 capex, 303 dep, 231 both.

DMPL: `r['CD_CONTA']=='5.04.01' and float(r['VL_CONTA'])!=0`. Output: 295 U firms in DMPL_con, 122 nonzero.

Supplier finance:
```
pat=re.compile(r'risco sacado|sacado|forfait|confirming|fornecedor(es)?\s*(-|–)?\s*conv[eê]nio|reverse factoring', re.I); neg=re.compile(r'cooperação|empreiteiro', re.I)
```
over BPP_con and BPP_ind with `VL_CONTA != 0`. Output: FY25 45, FY24 43, union 46. The first, wider pass also matched "Convênio de Cooperação Técnica"; that is why `neg` was added. All matches had `ST_CONTA_FIXA` N. Positive control: lines named exactly "Fornecedores" in BPP_con, 285 firms. ITR 2026 BPP_con from disk: 2026-03-31 has 281 firms with debt lines and 39 with a supplier-finance line; 2026-06-30 has 279 and 40.

Parecer:
- `TP_RELAT_AUD` counter over all rows: '' 2064, Sem Ressalva 1608, Com Ressalva 51, Negativa de Opinião 19, Adverso 5.
- Per U firm, FY2025: Sem 325, Com 11, Negativa 4, Adverso 1.
- Going concern: `re.search(r'incerteza (relevante|significativa) relacionada (com|à) a? ?continuidade operacional',t,re.I)` gives 34. On auditor-report rows only, `r'incerteza (relevante|significativa)[^.]{0,40}continuidade operacional'` gives 39. The control `principais assuntos de auditoria` gives 333. `ênfase` (case-insensitive) gives 92.

ITR lag, from on-disk `itr_cia_aberta_{2025,2026}.csv`, V1, U firms: per DT_REFER the median is 42-43 and p90 is 45; maxima are 443/414/372/192/101. Firms with V≥2: 39/31/15/16/19.

Lake: `CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com gcloud storage ls "gs://keranos-lake/cvm-raw-smoke/**" | grep -i -E "DFP|ITR"` returned no lines. The control path summary showed CIA_ABERTA/DOC/VLMO 14, CGVN 10 and so on, out of 387 objects.

Commodity checks: two WebSearch queries on 2026-11-09. They found the GuruFocus BSP:PETR4 page (Beneish M, Altman Z, Piotroski F), Status Invest (Dív. líquida/EBITDA, Dív. líquida/EBIT), InvestingPro (Piotroski, Altman) and Partnr's M-score blog.

### metaxon coverage
No coverage for family E. A word-boundary grep over 353 files in `metaxon/wiki/concepts/` found no accruals, Beneish, Dechow, Sloan, Altman, going concern, risco sacado or DFP. It matched only unrelated statistical "z-score", ML "F-score" and a non-accounting "restatement". The nearest file is `procurement-signals-credit-default-prediction.md` (status: promoted), which covers procurement signals, not statements.

Files used: everything sits in `/tmp/famE/`: `dfp_cia_aberta_2025.zip`, the two META zips, the directory and dataset HTML pages, and the `.hdr` header files. I wrote nothing else; I only deleted my own temporary META extractions in that folder.
