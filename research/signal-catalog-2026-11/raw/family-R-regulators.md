## Family R (sector regulators, layer A): stress and integrity catalog

I found 15 candidate rows. Three have a source that is per company, dated, and fresh: **R8 (ANEEL fines)**, **R5 (ANS fines)** and **R4 (SUSEP solvency)**. R8 has the only publication lag I proved with an archived copy: about 3 days.

The Bacen capital rows (R1, R2) are probably already in the price for the listed banks. IF.data publishes 51 days after the quarter ends. The banks publish their own capital ratios with their results, which comes earlier.

ANM answered 403 today, and CCEE, ANTAQ and e-MEC stay blocked. I wrote no files outside /tmp, and I deleted the /tmp samples.

### 1. Catalog

Some cells read "FACTS.md". These quote the 2026-11-03 FACTS files in layerA/<regulator>/. I did not run those numbers again, so they are not my own counts.

| id | signal (quantity and its base) | event the market learns later (channel) | class | source | terms | in the lake | publication lag (one dated piece of evidence) | universe | instrument | commodity | known results | literature | look-ahead risk |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Basel ratio minus its floor. Formula: IF.data report 5 "Índice de Basileia (n)=(e)/(j)" minus (8% + the "Adicional de Capital Principal" column). Per institution and quarter. Base: RWA. | Capital raise, dividend cut or deleveraging. Channel: results, Pillar 3, fato relevante, Bacen act. | slow | `olinda.bcb.gov.br/olinda/servico/IFDATA/versao/v1/odata/IfDataValores(...Relatorio='5')`. Index: `www3.bcb.gov.br/ifdata/rest/relatorios2025a2030` | ODbL (CKAN, per FACTS.md) | no. bacen-raw/files holds 80 objects, all COSIF, 0 IF.data | 51 days. The index field `ge` reads 20/08/2026 for 202606 "Informações de Capital". For 202512 it reads 31/03/2026, so 90 days. | 17 own root, 34 with subsidiaries. The 34 includes the finance arms of non-banks: ABEV3, LREN3, CPFE3, RDOR3, AMER3, BHIA3 and others. | see family M | The IF.data web app itself. Listed banks publish their own Pillar 3 capital ratio at results, before IF.data. | none. COVERAGE core match for banks and financial: 20. | no coverage | High. In December, Bacen republishes the last 4 quarters in place: the index shows 202503 and 202506 regenerated on 17/04/2026. OData has no vintage field. Forward test, or keep our own dated copies. |
| R2 | (a) High-liquidity asset share: cash + interbank liquidity + securities, over total assets (report 2). (b) Funding cost: funding expense (report 4) over the funding stock (report 3). | Funding stress, deposit outflow, rating action | slow | IF.data reports 2, 3, 4 (same API). I did not read the column names in this run. | ODbL | no | 51 days (same index as R1) | 17 own, 34 with subsidiaries | see M | IF.data app, bank results | none | no coverage | Same as R1 |
| R3 | Share of funding in FGC-eligible instruments: CDB/RDB, LCI, LCA, LC, savings, over total funding. Also 3-month time-deposit growth minus the peer median. This is a proxy only: COSIF has no per-depositor R$ 250k split. | Funding backed by FGC-insured deposits, then intervention or forced sale. Example only: Banco Master 2025, not in the universe. Channel: Bacen act, press. | both | COSIF 4010/4060 files `www.bcb.gov.br/content/estabilidadefinanceira/cosif/<Folder>/<YYYYMM><SUFFIX>.csv.zip`. List them through `www.bcb.gov.br/api/servico/sitebcb/...` (allowed host). | ODbL | yes, prefix `gs://keranos-lake/bacen-raw/files/www.bcb.gov.br/content/estabilidadefinanceira/cosif/` (80 objects; full history not checked) | not computed in this run. FACTS.md says 2 to 5 months (quarterly batches). The listing field `DataPublicacao` dates each file. | 14 own, 21 with subsidiaries (cosif_4060 prudential) | see M | None found. FGC publishes no per-bank share. | none | no coverage | Medium. Revised files replace old ones. DataPublicacao gives a date per file. |
| R4 | SUSEP solvency: adjusted equity over required capital, or the solvency margin (`Ses_pl_margem.csv`). Also reserve build: technical provisions (`Ses_prov.csv`) growth over retained premium. | Capital shortfall, reinsurance restructuring, dividend cut (IRB 2020 as an example only). Channel: results, SUSEP act. | both (monthly) | `www2.susep.gov.br/download/estatisticas/BaseCompleta.zip` (577 MB, weekly) | cc-by (dados.gov.br record, per FACTS.md) | no | 50 days. The Wayback capture 20240520220745 reads "atualizada até 202403 (gerada em 20/05/2024)". The capture 20260807134453 reads "202605 (gerada em 03/08/2026)", so 64 days. | 1 own, 9 with subsidiaries: BBAS3, BBSE3, BEES3, BMGB4, CXSE3, IRBR3, PEAB3, PSSA3, RDOR3 | see M | SES online query. Listed insurers publish solvency at results. | none. COVERAGE core match: SUSEP 4. | no coverage | Medium. Weekly rebuild with no vintages. FACTS.md measured 0.02% value revisions against the 2022 Wayback copy. CDX lists 23 page captures since 2023. Keep weekly copies. |
| R5 | ANS fines: VL_TOTAL_APLICADO_1A per operator CNPJ, dated by DT_PUBLICACAO_1A (the DOU date), over ICB beneficiaries | Fine published in the DOU. A pattern of fines comes before a sales suspension, an IDSS drop and churn. | both | `dadosabertos.ans.gov.br/FTP/PDA/penalidades_aplicadas_a_operadoras/penalidades_aplicadas_a_operadoras.csv` (39M, listing date 2026-10-05) | cc-by. The ANS page asks for attribution and share-alike (FACTS.md). | no | The event date is the DOU date in each row. I did not compute the lag from the DOU date to the file. The tail rows decided 2015-2020 carry NR_COMPETENCIA_CARGA 202503, so that field does not date first appearance. | not computed: the file was not downloaded. Upper bound: 13 with subsidiaries (the ANS NIP set). | see M | ANS publishes it. I did not check vendors. | none. Nearest test: B2 (PGFN debt) FAIL, a between-company effect only (LESSONS 15). | procurement-signals-credit-default-prediction.md `status: promoted` (sanctions predict credit default; it says nothing on equity returns) | Medium. One file is rewritten in place: the status, payment and dívida-ativa fields change. The DOU date stays fixed. Keep dated copies so that late rows show. |
| R6 | ANS solvency from DIOPS quarterly accounts: equity against regulatory capital, and guarantee assets against technical provisions | Capital deficit leads to direção fiscal or a portfolio transfer. Channel: ANS act. | slow | `.../FTP/PDA/demonstracoes_contabeis/<YYYY>/<Q>T<YYYY>.zip`. I did not read the zip contents. | cc-by | no | 78 days. `2T2026.zip` is dated 2026-09-16 in the listing. `1T2026.zip` is dated 2026-06-09, so 70 days. | 3 own, 10 with subsidiaries (ICB set) | see M | Listed operators publish their ITR first | none | no coverage | High. The 2001-2006 year folders were rewritten on 2026-03-03, so old quarters get reissued. |
| R7 | ANS service quality: NIP complaints per 10,000 beneficiaries (monthly), and the change in IDSS (annual) | Sales suspension, IDSS drop, churn | both | `.../demandas_dos_consumidores_nip/`, `.../historico_idss-020/`. An `IGR/` folder also sits in the PDA root. | cc-by | no | FACTS.md: the 2026 NIP file (Last-Modified 2026-10-16) holds data through 2026-09, so 16 days. Not re-run. | 5 own, 13 with subsidiaries | see M | High. The official ANS IGR complaints index publishes the same ratio. | none | no coverage | High. Each release rewrites every yearly NIP file (FACTS.md). |
| R8 | ANEEL fines: VlrPenalidade and VlrMultaAposDiretoria per CNPJ root, dated by DatLavraturaAutoInfracao, over revenue | A provision or a cash outflow. Repeated quality fines come before tariff-review penalties or caducidade. | timing + slow | `dadosabertos.aneel.gov.br/dataset/auto-de-infracao`, file `.../download/auto-infracao.csv` (713,364 bytes, Last-Modified 2026-11-02) | ODbL (dataset page). robots.txt: `/api/` disallowed, Crawl-Delay 10. | no | 3 days. The Wayback capture 20240706190756 (DatGeracaoConjuntoDados 2024-06-24) holds a notice issued 2024-06-21. It holds 13 of 13 notices issued 31-90 days before the capture, and 2 of 4 issued in the last 30 days. | 16 own, 34 with subsidiaries. 1,629 rows, 1,097 roots, 2018-06-08 to 2026-10-29. | see M | ANEEL publishes it. Material fines can also come out as a fato relevante. | none. Nearest test: B2 FAIL. | procurement-signals... `status: promoted` | Low to medium. Rows are appended: 0 of the 745 capture IDs are missing now. Decision fields change in place. 2 captures exist (2022-08-16, 2024-07-06). Fines are small: median R$ 269,738, max R$ 165.8 M. Apply a size filter (lesson 10). |
| R9 | ANEEL continuity: DEC/FEC above the regulatory limit, and compensation paid to consumers, per distributor | Tariff-review penalty (Fator Q), caducidade, intervention | slow | `dadosabertos.aneel.gov.br/dataset/indicadores-coletivos-de-continuidade-dec-e-fec`: `indicadores-continuidade-coletivos-2020-2029.zip`, `...-compensacao-2020-2029.csv/.parquet`, `dm-02-indicadores-limite-continuidade.pdf` | ODbL (portal facet) | no | not computed: no capture read | not computed: no CNPJ map built. The electricity sector has 28 listed companies. | see M | High. ANEEL publishes a continuity ranking. | none | no coverage | High. The decade files are rewritten in place. |
| R10 | ANATEL final fines ("multas constituídas"): value per CNPJ over accesses | Cash outflow or dívida ativa after the appeals end | slow | `www.anatel.gov.br/dadosabertos/paineis_de_dados/arrecadacao/arrecadacao.zip` (5,268,246 bytes, Last-Modified 2026-11-09, member `multas_constituidas.csv`) | cc-by (dados.gov.br d0ff0615-...) | no. anatel-raw holds the access files and the group map only. | not computed. The file is daily, and I read no capture. | not computed. ANATEL entities: 6 own, 9 with subsidiaries. | see M | Telecoms disclose litigation provisions | none | no coverage | High. Daily overwrite. A fine is "constituted" years after the infraction. |
| R11 | ANP fines, and the share of fines "Encaminhado para Dívida Ativa" (arrears) | Compliance trouble in distribution (VBBR3, UGPA3, RAIZ4) and in exploration and production | slow | dados.gov.br 23d91558-..., `www.gov.br/anp/.../arquivos/mav/multas-aplicadas-<YYYY>.csv` | cc-by | no | About 1 year. The 2025 file reads "Relatório extraído em janeiro/2026". The record was updated 24/08/2026. | 7 own, 12 with subsidiaries. 2025: 3,395 rows, 2,722 roots, 827 sent to dívida ativa. | see M | none found | none. Overlaps with B2 (ANP dívida ativa ends up in PGFN). | procurement-signals... `status: promoted` | Medium. Annual extracts. The status column changes. The only date is "Vencimento GRM" (due date). |
| R12 | ANM CFEM audit notices and arrears per CNPJ (the CFEM collection itself is a LEVEL) | Royalty assessment or dispute | slow | `dadosabertos.anm.gov.br/CFEM/CFEM_Autuacao.csv` | cc-by (FACTS.md) | no | not computed. HTTP 403 (35,042-byte HTML) on one range request, 2026-11-09. No retry. | 8 own, 17 with subsidiaries (CFEM payers). Audit-notice coverage not computed. | see M | none found | none | no coverage | High. 96,455 rows for 2024 vanished between 2026-02-06 and 2026-11-03 (FACTS.md). Forward test only. |
| R13 | Transport: ANAC fines (folder `fiscalizacao/`, dated 29-Nov-2024) and punctuality. ANTT concession penalties and rebalancing requests. | Penalty, caducidade or rebalancing decision | slow | ANAC `sistemas.anac.gov.br/dadosabertos/fiscalizacao/` (not opened). ANTT: `dados.antt.gov.br/dataset/?q=multa` gave no dataset link. I had no positive control, so this does not prove absence. | cc-by (FACTS.md) | no | not computed | ANAC: 0 own, 1 with subsidiaries (AZUL3). ANTT: 2 own, 7 with subsidiaries. | see M | none found | none | no coverage | not computed |
| R14 | Sanitation: water loss % and investment against plan, per provider | Target miss leads to a tariff or contract penalty | slow | dados.gov.br "SNIS - Série Histórica" (ministerio-das-cidades, 6fe74559-...). Found by search, not opened. | not read | no | not computed (annual) | not computed. The sector has 9 listed companies. | see M | SNIS panel. Companies publish their losses. | none | no coverage | not computed |
| R15 | CNES closures: a listed group's establishments that drop out of ST month to month, or beds that fall by more than X% (a closure, not a level) | Network cuts, then churn | both | DATASUS FTP `CNES/200508_/Dados/ST/` | cc-by (OpenDataSUS) | yes, prefix `gs://keranos-lake/datasus-cnes-raw/` (9 objects under files/; months not checked) | FACTS.md: median 16 days, not re-run | core-business match 19, with subsidiaries 82 | see M | DATASUS TabNet | none | no coverage | High. Old files are rewritten (FACTS.md). Keep our own monthly copies. |

### 2. Operator decisions

- AGUARDA-OP: CCEE answered 403 on all hosts (blocked, pending your decision). I did not retry it.
- AGUARDA-OP: ANM `dadosabertos.anm.gov.br` answered 403 today. It served the 2026-11-03 run. Options: wait and retry once later, or file a LAI request.
- AGUARDA-OP: ANTAQ and e-MEC are behind Cloudflare. Options: `/browser-cell-realfire` or LAI.
- AGUARDA-OP: Bacen R1 and R2 for listed banks probably repeat the banks' own Pillar 3, which comes out first. Should family R target the listed banks, or their peers, subsidiaries and counterparties?
- AGUARDA-OP: approve full downloads beyond the one-sample limit. That means ANS penalties (39 MB) and ANATEL fines (5.3 MB zip). Without them, the universe cells for R5 and R10 stay empty.
- AGUARDA-OP: start dated snapshots now for every source that rewrites in place: IF.data, SUSEP, ANS, ANATEL, DEC/FEC, CNES. Only R8 can be partly backtested from Wayback (2 captures).
- AGUARDA-OP: set the fine-size threshold against EBITDA before any test (lesson 10).

### 3. Excluded and why

- Levels already in the price (lessons 1 and 9, A2 gate 2 FAIL): CCEE load, ANATEL accesses, ANS beneficiaries (ICB/VDA), ANAC RPK/ASK, ANTT toll and rail volume, ANP production and sales, ANM CFEM value and quantity, CNES bed counts, IF.data and COSIF assets and credit, SUSEP premiums. CFEM is also broken: PGRM payments are missing since 2026-07, and history was deleted.
- Bacen fines (`olinda .../SGM/.../ObterMultas`): the data is summed by year, legal basis and fact type. No institution is named.
- ANS prudential class (S1-S4): this is a size class, not a stress measure. The file dated 2026-10-30 already holds rows for 2026-12-31.
- ANS special regime (direção técnica): 118 rows since 2002, and 0 match the listed universe. The PDA root has no direção fiscal folder.
- ANP royalty arrears and decommissioning: I found no per-company dataset. I searched only the dados.gov.br "multas" query.

### 4. Method notes

All network commands ran on 2026-11-09. Inside one command, gov.br requests had a 10 s gap and web.archive.org requests had 5 to 6 s. I did not time the gaps between separate tool calls.

Two pacing problems:
- ANS: `demonstracoes_contabeis/2026/` and `/2025/` went out back to back with no gap.
- www3.bcb.gov.br: the second index call waited only 5 s.

The first ANEEL Wayback call failed on a Python syntax error after curl had sent the request. I wrote a gsutil listing to /tmp/bacen_ls.txt and deleted it. I downloaded these samples to /tmp and deleted them: the ANEEL fines file, the ANS special-regime file, the ANP 2025 fines file.

Verbatim commands:
```
sed -n '1,200p' ~/projects/personal/quant-harness/LESSONS.md | head -150; echo ----; ls ~/projects/personal/keranos/out/nowcast-spike/layerA/
cat ~/projects/personal/keranos/out/nowcast-spike/layerA/COVERAGE.md
cd ~/projects/personal/keranos/out/nowcast-spike/layerA/; cat BRIEF.md | head -80; echo ----; cat checks.md | head -60; echo; for d in anac anatel anm anp ans antaq antt bacen ccee cnes cno emec susep; do echo "== $d"; ls -la $d | head -15; done
cat ~/projects/personal/keranos/docs/blocked-sources.md
cd ~/projects/personal/keranos/out/nowcast-spike/layerA/; cat bacen/FACTS.md; echo ====; head -3 bacen/entities.csv; wc -l bacen/entities.csv
cd ~/projects/personal/keranos/out/nowcast-spike/layerA/; head -2 coverage.csv; wc -l coverage.csv universe_full.csv; head -2 universe_full.csv
cd ~/projects/personal/keranos/out/nowcast-spike/layerA/; python3 - <<'EOF'
import csv,collections
own=collections.Counter(); subs=collections.Counter(); core=collections.Counter()
rows=list(csv.DictReader(open('coverage.csv')))
for r in rows:
    for k,c in (('monthly_own',own),('monthly_with_subs',subs),('core_hits',core)):
        for x in filter(None,r[k].split('|')): c[x]+=1
print('n',len(rows)); print('own',dict(own)); print('subs',dict(subs)); print('core',dict(core))
sec=collections.Counter(r['sector'] for r in rows); print(sec.most_common())
EOF
cd ~/projects/personal/keranos/out/nowcast-spike/layerA/; for d in susep ans; do echo "=================== $d"; cat $d/FACTS.md; done
cd ~/projects/personal/keranos/out/nowcast-spike/layerA/; for d in anatel anp anm; do echo "=================== $d"; cat $d/FACTS.md | cut -c1-400; done
cd ~/projects/personal/keranos/out/nowcast-spike/layerA/; for d in anac antt cnes; do echo "=================== $d"; cat $d/FACTS.md | cut -c1-300 | head -90; done
ls ~/projects/personal/quant-harness/; find ~/projects/personal/quant-harness -name 'INDEX.md' | head; 
CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com gsutil ls gs://keranos-lake/ 2>&1 | head -80
cat ~/projects/personal/quant-harness/research/INDEX.md | head -80
export CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com; gsutil ls gs://keranos-lake/bacen-raw/ 2>&1 | head -30; echo ---; gsutil ls gs://keranos-lake/datasus-cnes-raw/ 2>&1 | head -20; echo ---; gsutil ls gs://keranos-lake/anatel-raw/ 2>&1 | head; echo; gsutil ls gs://keranos-lake/_ops/ 2>&1 | head -20
export CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com; for p in files named individual derived manifest bundles; do echo "== $p"; gsutil ls gs://keranos-lake/bacen-raw/$p/ 2>&1 | head -12; done
export CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com; gsutil ls gs://keranos-lake/bacen-raw/files/www.bcb.gov.br/ 2>&1 | head -20; echo; gsutil ls gs://keranos-lake/bacen-raw/files/www.bcb.gov.br/** 2>/dev/null | sed -E 's#.*/files/www.bcb.gov.br/##' | awk -F/ '{print $1"/"$2"/"$3}' | sort | uniq -c | sort -rn | head -30; echo; gsutil ls gs://keranos-lake/bacen-raw/files/www.bcb.gov.br/** 2>/dev/null | grep -ic ifdata
export CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com; gsutil ls 'gs://keranos-lake/bacen-raw/files/**' > /tmp/bacen_ls.txt 2>&1; wc -l /tmp/bacen_ls.txt; sed -E 's#gs://keranos-lake/bacen-raw/files/##' /tmp/bacen_ls.txt | awk -F/ '{print $1"/"$2"/"$3"/"$4}' | sort | uniq -c | sort -rn | head -20; grep -ic 'ifdata\|olinda' /tmp/bacen_ls.txt; gsutil ls 'gs://keranos-lake/bacen-raw/manifest/**' 2>&1 | head -5
sed -E 's#gs://keranos-lake/bacen-raw/files/##' /tmp/bacen_ls.txt | awk -F/ '{print $5}' | sort | uniq -c; head -3 /tmp/bacen_ls.txt; tail -3 /tmp/bacen_ls.txt; rm /tmp/bacen_ls.txt
cd ~/projects/personal/keranos; grep -rIl -i 'ifdata\|if\.data\|olinda' --include=*.md --include=*.py --include=*.yaml . 2>/dev/null | grep -v node_modules | head -20; echo ---; grep -rIl 'bacen-raw\|datasus-cnes-raw\|anatel-raw' --include=*.md . 2>/dev/null | head -10
cd ~/projects/personal/metaxon/wiki/concepts/ 2>/dev/null && ls | wc -l && grep -il -E 'basel|capital adequacy|bank capital|solvency|regulatory (fine|sanction|enforcement)|enforcement action|regulat.* penalt|regulator|deposit insurance|bank run|fgc' *.md | head -30
cd ~/projects/personal/metaxon/wiki/concepts/; for t in 'basel' 'capital adequacy' 'bank capital' 'solvency' 'deposit insurance' 'enforcement action' 'regulatory sanction' 'regulatory fine' 'event study' 'limited attention' 'nowcast' 'distress' 'default prediction' 'credit risk' 'alpha' 'anomal' 'return predictab'; do n=$(grep -il -- "$t" *.md 2>/dev/null | wc -l | tr -d ' '); echo "$t: $n"; done
cd ~/projects/personal/metaxon/wiki/concepts/; echo "basel-word:"; grep -ilw 'basel' *.md | head; echo "distress/default/credit:"; grep -il -e 'distress' -e 'default prediction' -e 'credit risk' *.md; echo "alpha:"; grep -ilw 'alpha' *.md | head; echo "regul*+market:"; grep -il -E 'regulat(or|ory)' *.md | xargs grep -il -E 'stock|equity return|share price|market reaction' | head; echo "post-earnings/PEAD/underreaction:"; grep -il -E 'underreact|post-earnings|PEAD|slow diffusion|gradual information' *.md | head
cd ~/projects/personal/metaxon/wiki/concepts/; for f in procurement-signals-credit-default-prediction.md deep-learning-statistical-arbitrage.md esg-reporting-csrd-gri-sasb-issb-tcfd-sbti.md; do echo "== $f"; grep -m3 -E '^(status|quarantine|source_quality|interpretation_confidence):' $f; grep -n -i -E 'regulat|sanction|fine|enforcement|distress|default' $f | head -6; done; ls ~/projects/personal/metaxon/wiki/ | head
cd ~/projects/personal/metaxon/wiki/concepts/; grep -il -E '\b(ANEEL|ANATEL|SUSEP|Bacen|Banco Central|IF\.data|IFData|ANS\b|ANTT|ANAC|ANM|CFEM|SNIS|CNES)\b' *.md | while read f; do echo "$f | $(grep -m1 '^status:' $f)"; done | head -20; echo ---; grep -il -E 'CEIS|CNEP|sanç|sanction' *.md | while read f; do echo "$f | $(grep -m1 '^status:' $f)"; done | head
cd ~/projects/personal/metaxon/wiki/concepts/; for f in fraud-case-management-lifecycle.md market-for-lemons.md code-review-lemons-market.md procurement-signals-credit-default-prediction.md; do echo "== $f"; grep -o -n -w -E 'ANEEL|ANATEL|SUSEP|Bacen|Banco Central|IF\.data|IFData|ANS|ANTT|ANAC|ANM|CFEM|SNIS|CNES' $f | head -3; done; grep -n -i -E 'CEIS|CNEP|sanç' procurement-signals-credit-default-prediction.md | head -5
cd ~/projects/personal/keranos/out/nowcast-spike/layerA/; for d in bacen susep ans anatel anp anm anac antt cnes; do echo "== $d: $(head -1 $d/entities.csv)"; done; python3 - <<'EOF'
import csv,collections
U=list(csv.DictReader(open('universe_full.csv')))
def roots(u):
    s={u['cnpj_root']}; s|=set(filter(None,u['subsidiary_roots'].split('|'))); return s
def cov(reg, pred=lambda r:True):
    ents=collections.defaultdict(set)
    for r in csv.DictReader(open(f'{reg}/entities.csv')):
        if pred(r): ents[r['cnpj_root']].add(r.get('dataset',''))
    own=[u['ticker'] for u in U if u['cnpj_root'] in ents]
    sub=[u['ticker'] for u in U if roots(u)&set(ents)]
    return len(own),len(sub),sub
for reg,name,pred in [
 ('bacen','ifdata any',lambda r:r['dataset'].startswith('ifdata')),
 ('bacen','ifdata (institution)',lambda r:r['dataset']=='ifdata'),
 ('bacen','cosif_4060 prudential',lambda r:r['dataset']=='cosif_4060'),
 ('susep','monthly filers',lambda r:r.get('monthly_filer')=='yes'),
 ('ans','icb',lambda r:r['dataset']=='ans_icb_beneficiarios'),
 ('ans','idss',lambda r:r['dataset']=='ans_idss'),
 ('ans','nip',lambda r:r['dataset']=='ans_nip_demandas'),
 ('anatel','any',lambda r:True),
 ('anp','production',lambda r:'prod' in r['dataset']),
 ('anm','any',lambda r:True),
 ('anac','any',lambda r:True),
 ('antt','any',lambda r:True),
]:
    o,s,l=cov(reg,pred); print(f'{reg:7s} {name:24s} own={o} with_subs={s} {",".join(sorted(l))[:400]}')
EOF
set -u; H=https://dadosabertos.aneel.gov.br; echo "## robots"; curl -sS -m 30 $H/robots.txt | head -20; sleep 10; echo "## search infracao"; curl -sS -m 40 "$H/dataset?q=infra%C3%A7%C3%A3o" | grep -o 'href="/dataset/[^"/]*"' | sort -u | head -20; sleep 10; echo "## search continuidade"; curl -sS -m 40 "$H/dataset?q=continuidade" | grep -o 'href="/dataset/[^"/]*"' | sort -u | head -20
H=https://dadosabertos.ans.gov.br/FTP/PDA; echo "## PDA root"; curl -sS -m 40 "$H/" | grep -o 'href="[^"?]*/"' | sed 's/href=//' | tr -d '"' | head -80; sleep 10; echo "## penalidades"; curl -sS -m 40 "$H/penalidades_aplicadas_a_operadoras/" | sed -E 's/<[^>]+>/ /g' | grep -E '\.(csv|zip|ods|pdf)' | head -20
B=https://olinda.bcb.gov.br/olinda/servico/IFDATA/versao/v1/odata; echo "## report list"; curl -sS -m 40 "$B/ListaDeRelatorio()?\$format=json" | python3 -c 'import sys,json; d=json.load(sys.stdin)["value"]; [print(x) for x in d[:16]]'; sleep 10; echo "## report 5 sample 202606 tipo 1"; curl -sS -m 60 "$B/IfDataValores(AnoMes=@AnoMes,TipoInstituicao=@TipoInstituicao,Relatorio=@Relatorio)?@AnoMes=202606&@TipoInstituicao=1&@Relatorio='5'&\$top=40&\$format=json" | python3 -c 'import sys,json; d=json.load(sys.stdin)["value"]; print(len(d)); [print(x) for x in d[:40]]'
echo "## CFEM_Autuacao head"; curl -sS -m 40 -D - -r 0-2500 https://dadosabertos.anm.gov.br/CFEM/CFEM_Autuacao.csv | iconv -f cp1252 -t utf-8 2>/dev/null | head -25
curl -sS -m 60 "https://web.archive.org/cdx/search/cdx?url=www2.susep.gov.br/menuestatistica/ses/principal.aspx&output=json&from=2023&filter=statuscode:200&fl=timestamp,digest" | python3 -c 'import sys,json; d=json.load(sys.stdin); print(len(d)-1); [print(x) for x in d[1:40]]'
H=https://dadosabertos.aneel.gov.br; curl -sS -m 40 "$H/dataset/?tags=auto+de+infra%C3%A7%C3%A3o" | grep -oE 'href="/dataset/[a-z0-9_-]+"' | sort -u; sleep 10; curl -sS -m 40 "$H/dataset/?tags=indicadores+de+continuidade" | grep -oE 'href="/dataset/[a-z0-9_-]+"' | sort -u; sleep 10; curl -sS -m 40 "$H/dataset/?tags=interven%C3%A7%C3%A3o" | grep -oE 'href="/dataset/[a-z0-9_-]+"' | sort -u
H=https://dadosabertos.ans.gov.br/FTP/PDA; for f in penalidades_aplicadas_a_operadoras classificacao_prudencial-056 regimes_especiais_direcao_tecnica demonstracoes_contabeis; do echo "## $f"; curl -sS -m 40 "$H/$f/" | sed -E 's/<[^>]+>/ /g' | grep -E '[0-9]{4}-[0-9]{2}-[0-9]{2}' | sed -E 's/ +/ /g' | head -14; sleep 10; done
curl -sS -m 60 "https://web.archive.org/web/20260807134453id_/https://www2.susep.gov.br/menuestatistica/ses/principal.aspx" | iconv -f latin1 -t utf-8 2>/dev/null | grep -o -i -E 'atualizada at[^<]{0,80}' | head -3
curl -sS -m 60 "https://www3.bcb.gov.br/ifdata/rest/relatorios2025a2030" | head -c 3000; echo
H=https://dadosabertos.aneel.gov.br; curl -sS -m 40 "$H/dataset/auto-de-infracao" | sed -E 's/<[^>]+>/ /g' | sed -E 's/ +/ /g' | grep -v '^\s*$' | grep -i -E 'csv|parquet|atualiza|cria|modifica|frequ|licen|auto' | head -25; sleep 10; curl -sS -m 40 "$H/dataset/auto-de-infracao" | grep -oE 'https?://[^"]+\.(csv|zip|parquet|json|xlsx)' | sort -u | head; sleep 10; curl -sS -m 40 "$H/dataset/?q=DEC+FEC" | grep -oE 'href="/dataset/[a-z0-9_-]+"' | sort -u
sleep 5; curl -sS -m 60 "https://www3.bcb.gov.br/ifdata/rest/relatorios2025a2030" | python3 -c '
import sys,json
d=json.load(sys.stdin)
for q in d:
    ges=[]
    for f in q["files"]:
        t=f.get("trel")
        if t: ges.append((t["id"],t["n"][:28],t.get("ge")))
    print(q["dt"], sorted(set((g[2]) for g in ges)), [g for g in ges if "Capital" in g[1]][:3])
'
sleep 6; for ts in 20260807134453 20240520220745; do curl -sS -m 60 "https://web.archive.org/web/${ts}id_/https://www2.susep.gov.br/menuestatistica/ses/principal.aspx" | iconv -f latin1 -t utf-8 2>/dev/null | grep -o -i -E 'atualizada at.{0,160}' | sed -E 's/<[^>]+>//g' | head -2; sleep 6; done
H=https://dadosabertos.ans.gov.br/FTP/PDA; sleep 10; curl -sS -m 40 "$H/penalidades_aplicadas_a_operadoras/" | grep -oE 'href="[^"?/][^"]*"' ; sleep 10; curl -sS -m 40 "$H/regimes_especiais_direcao_tecnica/" | grep -oE 'href="[^"?/][^"]*"'; sleep 10; curl -sS -m 40 "$H/classificacao_prudencial-056/" | grep -oE 'href="[^"?/][^"]*"'
H=https://dadosabertos.aneel.gov.br; U=$H/dataset/4d690c9d-8158-4b04-ae44-7d3de8616271/resource/f221158a-93a3-423f-b794-4312b6985a24/download/auto-infracao.csv; curl -sS -m 40 -D /dev/stderr -r 0-3500 "$U" 2>&1 | iconv -f latin1 -t utf-8 2>/dev/null | grep -v -i -E '^(set-cookie|x-|strict|content-security)' | head -30; sleep 10; echo "## DEC FEC page"; curl -sS -m 40 "$H/dataset/indicadores-coletivos-de-continuidade-dec-e-fec" | grep -oE 'https?://[^"]+/download/[^"]+' | sort -u | head
H=https://dadosabertos.ans.gov.br/FTP/PDA; curl -sS -m 40 -o /tmp/ans_regimes_especiais.csv "$H/regimes_especiais_direcao_tecnica/pda-040-regimes_especiais_direcao_tecnica.csv"; wc -l /tmp/ans_regimes_especiais.csv; head -3 /tmp/ans_regimes_especiais.csv; sleep 10; echo "## penalidades head"; curl -sS -m 40 -r 0-1500 "$H/penalidades_aplicadas_a_operadoras/penalidades_aplicadas_a_operadoras.csv" | head -4; sleep 10; echo "## prudencial head"; curl -sS -m 40 -r 0-1500 "$H/classificacao_prudencial-056/pda-056-classificacao_prudencial.csv" | head -5
K=$(cat ~/.config/keranos/dados-gov-token); curl -sS -m 40 -H "chave-api-dados-abertos: $K" "https://dados.gov.br/dados/api/publico/conjuntos-dados?isPrivado=false&nomeConjuntoDados=multas&pagina=1" | python3 -c 'import sys,json; d=json.load(sys.stdin); d=d if isinstance(d,list) else d.get("registros",d); print(type(d), len(d)); [print(x.get("title") or x.get("nome"), "|", x.get("organizationTitle") or x.get("nomeOrganizacao"), "|", x.get("name") or x.get("id")) for x in (d if isinstance(d,list) else [])][:30]' 2>&1 | head -40
K=$(cat ~/.config/keranos/dados-gov-token); for id in 8307c0eb-05d4-4942-ac10-94e486b72f53 23d91558-635d-432d-87ac-59c7fa59b96c d0ff0615-e132-4e20-a976-0268ec784217; do curl -sS -m 40 -H "chave-api-dados-abertos: $K" "https://dados.gov.br/dados/api/publico/conjuntos-dados/$id" | python3 -c '
import sys,json; d=json.load(sys.stdin)
print("==",d.get("titulo"),"|",d.get("licenca"),"|",d.get("periodicidade"),"|",d.get("dataUltimaAtualizacaoArquivo"))
print("  desc:",(d.get("descricao") or "")[:300].replace("\n"," "))
for r in d.get("recursos",[])[:8]: print("  res:",r.get("titulo"),"|",r.get("formato"),"|",r.get("link"),"|",r.get("dataUltimaAtualizacaoArquivo") or r.get("dataUltimaAtualizacao"))
'; sleep 10; done
sleep 10; curl -sS -m 60 -o /tmp/aneel_auto_infracao.csv "https://dadosabertos.aneel.gov.br/dataset/4d690c9d-8158-4b04-ae44-7d3de8616271/resource/f221158a-93a3-423f-b794-4312b6985a24/download/auto-infracao.csv"; ls -l /tmp/aneel_auto_infracao.csv; curl -sS -m 60 "https://web.archive.org/cdx/search/cdx?url=dadosabertos.aneel.gov.br/dataset/4d690c9d-8158-4b04-ae44-7d3de8616271/resource/f221158a-93a3-423f-b794-4312b6985a24/download/auto-infracao.csv&output=json&fl=timestamp,statuscode,length" | head -c 1500
cd ~/projects/personal/keranos/out/nowcast-spike/layerA/; python3 - <<'EOF'
import csv,collections,io
raw=open('/tmp/aneel_auto_infracao.csv','rb').read()
for enc in ('utf-8','latin1'):
    try: txt=raw.decode(enc); break
    except: pass
print('enc',enc)
R=list(csv.DictReader(io.StringIO(txt),delimiter=';'))
print('rows',len(R))
lav=sorted(r['DatLavraturaAutoInfracao'] for r in R if r['DatLavraturaAutoInfracao'])
print('lavratura min/max',lav[0],lav[-1])
yr=collections.Counter(d[:4] for d in lav); print('per year',sorted(yr.items()))
print('natureza',collections.Counter(r['NomNaturezaFiscalizacao'] for r in R).most_common(8))
print('fiscalizador top',collections.Counter(r['SigAgenteFiscalizador'] for r in R).most_common(5))
roots=collections.Counter(r['NumCPFCNPJAgenteFiscalizado'][:8] for r in R if len(r['NumCPFCNPJAgenteFiscalizado'])==14)
print('rows with 14-digit cnpj',sum(roots.values()),'distinct roots',len(roots))
U=list(csv.DictReader(open('universe_full.csv')))
own=[u['ticker'] for u in U if u['cnpj_root'] in roots]
sub=[u['ticker'] for u in U if ({u['cnpj_root']}|set(filter(None,u['subsidiary_roots'].split('|'))))&set(roots)]
print('universe own',len(own),'with subs',len(sub)); print(','.join(sorted(sub)))
# rows in last 24 months for listed
recent=[r for r in R if r['DatLavraturaAutoInfracao']>='2024-11-01']
print('rows lavrados since 2024-11-01',len(recent))
def v(x):
    try: return float(x.replace('.','').replace(',','.'))
    except: return None
vals=[v(r['VlrPenalidade']) for r in R if v(r['VlrPenalidade'])]
vals.sort(); print('VlrPenalidade n',len(vals),'median',vals[len(vals)//2],'max',vals[-1])
EOF
sleep 5; curl -sS -m 90 "https://web.archive.org/web/20240706190756id_/https://dadosabertos.aneel.gov.br/dataset/4d690c9d-8158-4b04-ae44-7d3de8616271/resource/f221158a-93a3-423f-b794-4312b6985a24/download/auto-infracao.csv" | python3 -c '...'   [first try, SyntaxError in the f-string; curl write failed]
sleep 5; curl -sS -m 90 "https://web.archive.org/web/20240706190756id_/https://dadosabertos.aneel.gov.br/dataset/4d690c9d-8158-4b04-ae44-7d3de8616271/resource/f221158a-93a3-423f-b794-4312b6985a24/download/auto-infracao.csv" | python3 -c "$(cat <<'EOF'
import sys,csv,io,datetime as dt
cap=list(csv.DictReader(io.StringIO(sys.stdin.buffer.read().decode("utf-8","replace")),delimiter=";"))
now=list(csv.DictReader(io.StringIO(open("/tmp/aneel_auto_infracao.csv",encoding="utf-8").read()),delimiter=";"))
print("capture rows",len(cap),"gen",sorted(set(r.get("DatGeracaoConjuntoDados") for r in cap))[:3])
ids={r["NumAutoInfracao"] for r in cap}
lav=sorted(r["DatLavraturaAutoInfracao"] for r in cap if r.get("DatLavraturaAutoInfracao")); print("capture lavratura max",lav[-1] if lav else None)
C=dt.date(2024,7,6)
for lo,hi in ((0,30),(31,90),(91,180),(181,365),(366,730)):
    rows=[r for r in now if r["DatLavraturaAutoInfracao"] and lo<=(C-dt.date.fromisoformat(r["DatLavraturaAutoInfracao"])).days<=hi]
    k=sum(r["NumAutoInfracao"] in ids for r in rows)
    print(f"lavrado {lo}-{hi} d before capture: now={len(rows)} in_capture={k}")
print("capture ids absent now",len(ids-{r["NumAutoInfracao"] for r in now}))
EOF
)"
echo "## ANATEL multas zip headers"; curl -sS -m 40 -D - -o /dev/null -r 0-0 "https://www.anatel.gov.br/dadosabertos/paineis_de_dados/arrecadacao/arrecadacao.zip" | grep -i -E 'HTTP/|last-modified|content-range|content-length'; sleep 10; echo "## ANAC listing"; curl -sS -m 40 "https://sistemas.anac.gov.br/dadosabertos/" | sed -E 's/<[^>]+>/ /g' | sed -E 's/ +/ /g' | grep -v '^\s*$' | head -40
echo "## ANP multas 2025 head"; curl -sS -m 40 -D /dev/stderr -r 0-1800 "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/mav/multas-aplicadas-2025.csv" 2>&1 | iconv -f cp1252 -t utf-8 2>/dev/null | grep -v -i -E '^(set-cookie|x-|strict|content-security|via|age|vary)' | head -16
sleep 10; echo "## SGM entity sets"; curl -sS -m 40 "https://olinda.bcb.gov.br/olinda/servico/SGM/versao/v1/odata/?\$format=json" | head -c 800; echo; sleep 10; echo "## SGM sample"; curl -sS -m 40 "https://olinda.bcb.gov.br/olinda/servico/SGM/versao/v1/odata/ObterMultas?\$top=3&\$format=json" | head -c 1500; echo
sleep 20; H=https://dadosabertos.ans.gov.br/FTP/PDA; echo "## prudencial tail"; curl -sS -m 40 -r -600 "$H/classificacao_prudencial-056/pda-056-classificacao_prudencial.csv" | tail -6; sleep 10; echo "## penalidades tail"; curl -sS -m 40 -r -2500 "$H/penalidades_aplicadas_a_operadoras/penalidades_aplicadas_a_operadoras.csv" | iconv -f latin1 -t utf-8 | tail -3 | cut -c1-600
H=https://dadosabertos.ans.gov.br/FTP/PDA; curl -sS -m 40 "$H/demonstracoes_contabeis/2026/" | sed -E 's/<[^>]+>/ /g' | sed -E 's/ +/ /g' | grep -E '[0-9]{4}-[0-9]{2}-[0-9]{2}' | head; curl -sS -m 40 "$H/demonstracoes_contabeis/2025/" -o /dev/null -w '' ; true
sleep 10; curl -sS -m 40 -r 0-4500 "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/mav/multas-aplicadas-2025.csv" | iconv -f cp1252 -t utf-8 2>/dev/null | sed -n '6,12p' | cut -c1-400
sleep 10; curl -sS -m 40 -r -4000 "https://www.anatel.gov.br/dadosabertos/paineis_de_dados/arrecadacao/arrecadacao.zip" | strings | grep -i -E '\.(csv|txt)' | sort -u | head
echo "## ANTT search"; curl -sS -m 40 "https://dados.antt.gov.br/dataset/?q=multa" | grep -oE 'href="/dataset/[a-z0-9_-]+"' | sort -u | head; K=$(cat ~/.config/keranos/dados-gov-token); sleep 10; echo "## dados.gov.br SNIS"; curl -sS -m 40 -H "chave-api-dados-abertos: $K" "https://dados.gov.br/dados/api/publico/conjuntos-dados?isPrivado=false&nomeConjuntoDados=SINISA&pagina=1" | python3 -c 'import sys,json; d=json.load(sys.stdin); [print(x.get("title"),"|",x.get("organizationTitle") or x.get("nomeOrganizacao"),"|",x.get("id")) for x in d[:10]]'; sleep 10; curl -sS -m 40 -H "chave-api-dados-abertos: $K" "https://dados.gov.br/dados/api/publico/conjuntos-dados?isPrivado=false&nomeConjuntoDados=SNIS&pagina=1" | python3 -c 'import sys,json; d=json.load(sys.stdin); [print(x.get("title"),"|",x.get("organizationTitle") or x.get("nomeOrganizacao"),"|",x.get("id")) for x in d[:10]]'
cd ~/projects/personal/keranos/out/nowcast-spike/layerA/; python3 - <<'EOF'
import csv,collections
R=list(csv.DictReader(open('/tmp/ans_regimes_especiais.csv',encoding='utf-8',errors='replace'),delimiter=';'))
print('rows',len(R)); print('years',sorted(collections.Counter(r['ANO'] for r in R).items())[-8:])
reg2cnpj={}
for r in csv.DictReader(open('ans/entities.csv')):
    if r.get('registro_ans'): reg2cnpj[r['registro_ans'].zfill(6)]=r['cnpj_root']
U=list(csv.DictReader(open('universe_full.csv')))
idx={}
for u in U:
    for x in {u['cnpj_root']}|set(filter(None,u['subsidiary_roots'].split('|'))): idx.setdefault(x,set()).add(u['ticker'])
hits=[(r['DATA_PUBLICACAO'],r['RAZAO_SOCIAL'],idx.get(reg2cnpj.get(r['REGISTRO_OPERADORA'].zfill(6),''))) for r in R if idx.get(reg2cnpj.get(r['REGISTRO_OPERADORA'].zfill(6),''))]
print('rows matching listed universe (own+subs):',len(hits)); [print(h) for h in hits[:10]]
print('since 2021:',sum(1 for r in R if r['ANO']>='2021'))
EOF
sleep 10; curl -sS -m 60 -o /tmp/anp_multas_2025.csv "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/mav/multas-aplicadas-2025.csv"; ls -l /tmp/anp_multas_2025.csv; cd ~/projects/personal/keranos/out/nowcast-spike/layerA/; python3 - <<'EOF'
import csv,collections,io
t=open('/tmp/anp_multas_2025.csv','rb').read().decode('cp1252','replace').splitlines()
i=[k for k,l in enumerate(t) if l.startswith('Status Processo')][0]
R=list(csv.DictReader(io.StringIO('\n'.join(t[i:])),delimiter=';'))
R=[r for r in R if r.get('CNPJ/CPF')]
print('rows',len(R)); print('status',collections.Counter(r['Status Processo'] for r in R).most_common(6))
cn=[r['CNPJ/CPF'].strip() for r in R]; roots=collections.Counter(c[:8] for c in cn if len(c)==14)
print('14-digit rows',sum(roots.values()),'distinct roots',len(roots))
U=list(csv.DictReader(open('universe_full.csv')))
own=[u['ticker'] for u in U if u['cnpj_root'] in roots]
sub=[u['ticker'] for u in U if ({u['cnpj_root']}|set(filter(None,u['subsidiary_roots'].split('|'))))&set(roots)]
print('universe own',len(own),own,'with subs',len(sub)); print(','.join(sorted(sub)))
EOF
export CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com; gsutil ls 'gs://keranos-lake/anatel-raw/files/**' 2>&1 | sed -E 's#.*/files/##; s#/v=.*##' | sort -u | head -20; echo; gsutil ls 'gs://keranos-lake/datasus-cnes-raw/files/**' 2>&1 | wc -l
rm -f /tmp/aneel_auto_infracao.csv /tmp/ans_regimes_especiais.csv /tmp/anp_multas_2025.csv; ls /tmp/aneel_auto_infracao.csv /tmp/ans_regimes_especiais.csv /tmp/anp_multas_2025.csv 2>&1 | head -3
```

### 5. metaxon coverage

metaxon has almost nothing on this family. I ran the search on 2026-11-09 against `~/projects/personal/metaxon/wiki/concepts/`, with "anomal" as the positive control (32 files). These terms gave 0 files: capital adequacy, bank capital, solvency, deposit insurance, enforcement action, regulatory sanction, regulatory fine, event study, limited attention, nowcast, return predictab, and whole-word "basel". Plain "basel" gave 91 files, but those are matches on "baseline".

The only file that is close is `procurement-signals-credit-default-prediction.md` (`status: promoted`, source_quality medium). It ranks sanctions (CEIS/CNEP) and PGFN tax arrears as predictors of credit default, and it gives no evidence on equity returns. I cite it on R5, R8 and R11.

Literature on any Bacen, SUSEP or ANS stress indicator is missing from metaxon. A literature pass would need an external source, or you could ask for one.
