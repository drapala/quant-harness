## 1. Catalog: family U (behavioral and consumer)

Run on 2026-11-09. I wrote no files outside `/tmp/u-family/`, which holds one small sample per source. Every count comes from a command in section 4.

| id | signal (quantity and its base) | event the market learns later (and channel) | class | source | terms | in the lake | publication lag (one dated evidence) | universe | instrument | commodity | known results | literature | look-ahead risk |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A9 | Complaints per trade name per month. Also: share "Resolvida" in `Avaliação Reclamação`, mean `Tempo Resposta (em dias)`, mean `Nota do Consumidor`. Base: all complaints of that trade name in the month. Columns confirmed on the ANAC copy header, which has `Nome Fantasia` and no CNPJ column. | Worse service shows up later as churn, lower sales or provisions in the ITR, and as Procon/Senacon fines. | both | Main: `www.consumidor.gov.br/pages/dadosabertos/externo/`. List is `/pages/publicacao/externo/publicacoes.json?indicadorTipoPublicacao=2`. Files are `/pages/publicacao/externo/<id>/download`. Airline copy: `sistemas.anac.gov.br/dadosabertos/Voos e operações aéreas/Dados do consumidor.gov/` (dados.gov.br dataset 5a714676…). | Allowed, paced. robots.txt disallows only `/pages/usuario/`, `/pages/ticket/`, `/pages/administrativo/`, `/pages/reclamacao/`. The list endpoint gave F5 "504 Gateway Timeout" 3 times. That is a server timeout, not a block. The site terms page was not read. | no | Main base: not computed, because the list gave 504. ANAC copy: on 2026-11-09 the listing has `dadosconsumidor2025.csv` dated "01-Nov-2026", the header says "Atualizado em: 2026-11-01", and there is no 2026 file. | Participant page (2,050 trade names). Rule A matched 42 of 64 B3-ticker targets. 2 of those 42 match only wrong names (DASA3, FLRY3), so 40 are real. Manual regex found 6 more that rule A missed (TIMS3, BBAS3, CEAB3, AZUL3, CVCB3, RAIZ4 via "Postos Shell"). So about 46 of 64 have a participant name. Match rate on complaint rows: not computed (list 504). Rule and samples are in the note under the table. | see family M | Reclame Aqui B2B | to check (PLAN-alt-signals.md line 25) | metaxon concepts: no coverage. Tangential: `continuous-kyc-aml-sanctions-pep-screening-2026.md` (`source_quality: medium`, `quarantine: false`) names Reclame Aqui for B2C risk. Outside concepts: `metaxon/outputs/reports/scout-2026-11-09-alt-data-satellite-consumer-complaints.md` (Cai et al., SSRN 7438881). | Fields filled after the month (`Data Finalização`, `Avaliação`, `Nota`). Files get rewritten: ANAC 2023-2025 files are dated 01-Nov-2026. Trade names carry renames added later, for example "(DESATIVADA - atual Banco BMG)". The participant list is today's snapshot, so firms that left are missing. Keep dated copies of our own. |
| U1 | Bacen `Índice` = upheld complaints per million clients. Also complaint counts and client counts per conglomerate per quarter. | Bank service problems show up later as client loss in the ITR, Bacen supervision action, and news on the day the ranking comes out. | both (slow ranking plus release event) | `https://www3.bcb.gov.br/rdrweb/rest/ext/ranking` (list). One file: `.../ranking/arquivo?ano=2026&periodicidade=TRIMESTRAL&periodo=3&tipo=Bancos+e+financeiras`. dados.gov.br dataset edc6fa41…. | Allowed, paced. These are the official resources on dados.gov.br. `www3.bcb.gov.br/robots.txt` redirects (302) to `www.bcb.gov.br/`. | no (0 bacen-raw objects match `ranking\|reclam`) | On 2026-11-09 the list already holds 2026 quarter 3 (quarter ended 2026-09-30). So the lag is 40 days or less. That is an upper bound only. There is no Last-Modified header, and Wayback has 0 captures. | 9 of 9 B3-listed bank targets found by conglomerate name in 2026 Q3: ITAU, BRADESCO, BB, SANTANDER, BTG PACTUAL/BANCO PAN, BANRISUL, BMG, BRB, MERCANTIL DO BRASIL. CNPJ is filled in 3 of 221 rows. History: monthly 2014-07..12, then quarterly to 2026 Q3. 2022 Q2 is missing from the list. 94 files in total. | see family M | none known | none (not in queue) | no coverage | Upheld status is decided after analysis. Conglomerate labels change with M&A (BTG/PAN). Republication of a period's file is not verified. |
| U2 | ANS IGR = complaints per 10k beneficiaries, per operator registry and coverage type, per month. Also the complaint count. | Health-plan service quality shows up later as ANS sanctions, sales suspensions, and claims cost in the ITR. | both | `https://dadosabertos.ans.gov.br/FTP/PDA/IGR/IGR_versao_2023/pda-023-igr.csv` (17M). Old series: `.../FTP/PDA/IGR/igr.csv` (dataset marked "Descontinuado"). | Allowed. robots.txt returns 404 (no rules). Files are linked from dados.gov.br. | no | Rows for `COMPETENCIA` 2026-09 carry `DT_ATUALIZACAO` 2026-10-07. File Last-Modified is 2026-10-10 08:00. So the lag is about 7 to 10 days after month end. | 64 KB head sample (455 rows, all 2026-09). Matched: PSSA3 (000582 Porto Seguro Saúde), RDOR3 (006246 SulAmérica), HAPV3 (348520 NotreDame Intermédica MG), BBDC (005711 Bradesco Saúde). Full file: not computed. To map the registry to CNPJ, use ANS CADOP (not fetched). | see family M | none known | none (not in queue) | no coverage | The 2023 method covers 2015-01 onward. That makes it a backcast series, not the values as first published. Old rows have an empty `DT_ATUALIZACAO`. The discontinued `igr.csv` holds the old series as published. |
| U3 | ANS NIP complaint records. Count per operator per month by `DT_ATENDIMENTO`, plus subject mix (`ASSUNTO`: coverage, refunds). | Same as U2 at record level. Coverage denials point to claims cost and sanctions later. | slow | `https://dadosabertos.ans.gov.br/FTP/PDA/demandas_dos_consumidores_reclamacao_beneficiarios/demandas_de_consumidor_reclamacao_beneficiarios.zip` (132,613,739 B). The zip holds one CSV per year from 2005. | Allowed (same host as U2) | no | Zip Last-Modified is 2026-11-05 14:35:07 GMT. dados.gov.br says quarterly. The latest `DT_ATENDIMENTO` was not computed. | Not computed. Only the 2005 member was sampled. Same `REGISTRO_OPERADORA` key as U2. | see family M | none known | none (not in queue) | no coverage | One cumulative file, rewritten each quarter. `SITUACAO_DEMANDA` changes after the event. `DT_ATENDIMENTO` is the event date, not the publication date. Keep our own copies. |
| U4 | Anatel complaints per brand (`Marca`) per month: sum of `SOLICITAÇÕES`. Can be cut by `Serviço`, `Assunto`, `Problema`, UF. | Telecom churn and net adds (Anatel subscriber data, ITR) and Anatel fines. | both | `https://www.anatel.gov.br/dadosabertos/paineis_de_dados/consumidor/consumidor_reclamacoes.zip` (355,770,452 B, holds `reclamacoes.csv`). dados.gov.br dataset c6c3401d…. | Allowed, paced. Anatel robots.txt answers 423 on every host (anatel-audit CONTEXT.md). The keranos Anatel mirror has this file in scope at 1 request/s. | No. The lake holds only probe metadata (`gs://keranos-lake/anatel-raw/_probe/20261103/zh_consumidor__consumidor_reclamacoes.zip.json`). 0 of 85 non-probe objects match. | Zip Last-Modified is 2026-10-13 10:42:29 GMT (HEAD on 2026-11-04T01:14Z). The latest `AnoMês` was not computed: that needs the full zip. | The 2015-01 sample has 11 brands (OI 3435, VIVO 2428, TIM 1584, CLARO 1119, NET 859, SKY 717, Outros 271, NEXTEL 167, ALGAR 24, SERCOMTEL 3, Intelig 1). VIVT3 and TIMS3 map directly. BRST3, FIQE3 and DESK3 were not computed: in 2015 they fall in "Outros". | see family M | none known | none (not in queue) | no coverage | Each row carries `DataExtracao`. The 2015 rows show 2018-04-23, so history was re-extracted. The file is overwritten each month and `Condição` changes. Use our own monthly copies. The next rewrite is about 2026-11-27. |
| U5 | Procon Sindec complaints per supplier ("Atendimentos por Fornecedor", CNRF). CNPJ per supplier: not verified. | Same as A9 for all suppliers. | slow | dados.gov.br datasets 58f997bf… (118 resources) and 8ff7032a… (23 resources). All files sit on `dados.mj.gov.br`. | Blocked: unreachable. `host dados.mj.gov.br` returned NXDOMAIN on 2026-11-09. | no | Metadata only: the "Atendimentos por Fornecedor 1º trimestre-2026" resource is listed, and the dataset was updated 2026-04-22 16:16:54. That is about 22 days after the quarter ended. | not computed: host does not resolve | see family M | none known | none (not in queue) | no coverage | not assessed |
| U6 | App rating and rating count on the capture date, from Internet Archive copies of Play and App Store detail pages. | App quality shows up later as digital sales and user growth in the ITR. | slow | Wayback CDX, for example `url=play.google.com/store/apps/details?id=br.com.lojasrenner` | IA reads allowed at a 5 s pace. Live Play pages are restricted until the operator decides. Apple is restricted (blocked-sources.md). | no | The capture date is the observation date. Renner's Play page has captures in only 11 months over 2016-2026 (2016:1, 2017:1, 2019:1, 2022:3, 2023:1, 2025:1, 2026:3). | Identifiers in targets.csv: `app_store_ids` 56/64, `play_package_names` 42/64. Capture density measured for 1 app only. A query for the Magalu App Store page with a wildcard path returned 0 rows (CDX does not support that pattern). | see family M | Sensor Tower, data.ai | none (not in queue) | no coverage (`platform-economics.md`, `source_quality: medium`, `quarantine: false`, mentions the App Store only as a platform) | Capture selection is irregular and denser in recent years. The app id list is from 2026, so apps that were dropped are missing. Too sparse for a monthly panel. |
| U7 | Open-job count on the careers board on the capture date, from Internet Archive copies. Hiring growth or freeze. | Expansion or restructuring shows up later in ITR headcount, CVM FRE headcount (yearly) and layoff news. | slow | Wayback CDX, for example `url=lojasrenner.gupy.io/`. Novo CAGED has no CNPJ. RAIS identified data needs an MTE agreement (source map section 7). | Paced for IA reads of company-hosted pages. Gupy is restricted: its terms ban aggregating jobs, including expired jobs (TERMS.md section 5). Reading IA copies of Gupy is a judgment call. | no | The capture date is the observation date. Renner's Gupy board has captures in 38 months over 2021-2026 (2021:1, 2022:8, 2023:6, 2024:5, 2025:11, 2026:7). | `careers_url` 43/64, 19 of them on gupy.io. Density measured for 1 board. | see family M | LinkUp, Revelio Labs, Thinknum | none (not in queue) | `citadel-2026-gic-rebuttal.md` (`source_quality: medium`, `quarantine: true`): "Indeed job postings ≠ emprego realizado". `corporate-hierarchy-ewens-giroud.md` (`source_quality: high`, `quarantine: false`) uses job postings to measure AI skills. Neither is about returns. | Capture timing is irregular. Boards move between hiring-system vendors. The slug list is from 2026. |
| U8 | Monthly or daily pt.wikipedia pageviews (`agent=user`) of the firm's article. This measures public or investor attention, not demand. | Attention spikes come before volume and flows, or come with news. | timing and slow | `https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/pt.wikipedia/all-access/user/Magazine_Luiza/monthly/2015070100/2026103100` | Allowed. Wikimedia REST API is public and wants a User-Agent. I did not re-read the terms page in this session. | no | On 2026-11-09 the series already holds 2026-10 (5,393 views). Lag is 9 days or less at monthly granularity. Daily data exists but was not fetched. | 1 firm fetched: 136 months, 2015-07 to 2026-10. Article-title mapping for the 64 targets: not computed. | see family M | Similarweb | none (not in queue) | no coverage | Article renames split the history (not checked). |
| U9 | Google Trends search interest index per brand term. | Consumer search interest shows up later as sales in the ITR. | timing | trends.google.com | Restricted. robots.txt disallows `/explore?` and `/trends/explore?`. Google terms ban automated access against robots rules (quoted in TERMS.md section 2). An official API was not verified. | no | not computed: restricted | not computed: restricted | see family M | Similarweb (web traffic), Google Trends | none (not in queue) | no coverage | The index is resampled and rescaled on each request. This is a known property, not verified here. |
| U10 | Shelf price and markdown per SKU at large retailers. | Promotions and margin show up later as gross margin and sales in the ITR. | both | magazineluiza.com.br, casasbahia.com.br, mercadolivre.com.br | Blocked or restricted. Magalu `robots.txt` answers a 403 page ("Erro 403 ... tente novamente em 1 minuto"). Casas Bahia `robots.txt` answers 403. Mercado Livre robots disallows `/*itemid`, `/*/jm/item`, `/recommendations*`. Mercado Livre terms not read. | no | not computed: blocked | not computed: blocked | see family M | NielsenIQ, Scanntech | none (not in queue) | no coverage | not assessed |
| U11 | Reclame Aqui reputation score and complaint counts per company page. | Same as A9. | slow | reclameaqui.com.br | Blocked: terms clause 4.9 bans scraping, and Cloudflare shows a challenge (blocked-sources.md). Save Page Now on Reclame Aqui still counts as automated access (TERMS.md section 11). | no | Not computed in this session. TERMS.md section 3 cites Wayback captures of `/empresa/nubank/` from 2019-01-07 to 2026-10-06. | `reclame_aqui_slug` 56/64 in targets.csv (an earlier layer-3 mapping) | see family M | Reclame Aqui B2B | none (not in queue) | `continuous-kyc-aml-sanctions-pep-screening-2026.md` (`source_quality: medium`, `quarantine: false`), about B2C risk only | not assessed |

The table has 12 rows, two more than the target of 10. I kept U2 and U3 apart because U2 is the index ANS computes and U3 is the raw records. The commodity vendor names come from general knowledge. I did not check them in this session.

**A9 match rule (rule A).**
1. Normalize both sides: NFKD to ASCII, lowercase, drop every non-alphanumeric character.
2. Make keys from each domain stem in `targets.csv` (`main_domain` and `other_domains`, the text before the first dot). Keep stems of 4 or more characters. Drop the generic stem `banco`.
3. A target matches when a key is a substring of the normalized trade name.

- Samples that match:
  - MGLU3 `magazineluiza` → "Magazine Luiza - Loja Online", "Magazine Luiza - Loja Física".
  - LREN3 `lojasrenner` → "Lojas Renner".
  - RADL3 `drogaraia`/`drogasil` → "Droga Raia", "Drogasil".
- Near misses, wrong matches:
  - DASA3 `dasa` → "Águas das Agulhas Negras" (the string spans two words, "das agulhas").
  - FLRY3 `fleury` → "Coopercredi Fleury" (an unrelated credit coop, and the Fleury lab is not on the page).
  - UGPA3 `ultra` → "Ultra Bet", "Ultrafarma". Also COGN3 → "Unimed Anhanguera" and NATU3 → "Naturgy".
- Near misses, names the rule failed to find:
  - TIMS3: the stem `tim` is under 4 characters, but "Tim" is on the page.
  - AZUL3: the stem is `voeazul`, but "Azul Linhas Aéreas" is on the page.
  - BBAS3: the stem is `bb`, but "Banco do Brasil" is on the page.

**Correction to an earlier file.** `quant-harness/research/signal-catalog-2026-11/raw/family-L-literature.md` says "Consumidor.gov.br is open government data with company ids". The ANAC copy of the same platform has a header with `Nome Fantasia` and no CNPJ column. The site's own internal ids exist only on the participant page (`/pages/empresa/<id>/perfil`).

## 2. Operator decisions

- AGUARDA-OP: the consumidor.gov.br open-data list endpoint returned 504 three times from the laptop. The download endpoint itself works (200). Choose: retry later from the laptop, try from the GCP project, or file an LAI request to Senacon for the monthly base. A9 cannot measure complaint-row match rate or lag until one of these works.
- AGUARDA-OP: add the regulator complaint sources to the mirrors. Anatel `consumidor_reclamacoes.zip` is already in the Anatel mirror scope but is not stored. Bacen ranking (94 files), ANS IGR plus NIP, and ANS CADOP are new. All are allowed. Bacen gives conglomerate names. ANS gives the operator registry, which joins to CNPJ through CADOP.
- AGUARDA-OP: decide whether to read Internet Archive copies of Gupy boards (U7) and Play pages (U6). TERMS.md calls this a judgment call. Both series are sparse: 11 months for Renner's Play page, 38 months for Renner's Gupy board.
- AGUARDA-OP: Sindec (`dados.mj.gov.br`) does not resolve, but its dados.gov.br metadata still lists 2026 Q1 files. Choose whether to file an LAI request to MJ/Senacon for the CNRF and "por Fornecedor" files.
- AGUARDA-OP: retail prices (U10). Magalu and Casas Bahia answer 403 even to `robots.txt`. The only route is a licensed source. Do not route around the 403.
- AGUARDA-OP: Google Trends (U9) is restricted. Choose whether to check if an official API exists and apply for it.
- AGUARDA-OP: correct the family-L sentence "with company ids" (see the correction above).

## 3. Excluded and why

- Glassdoor and LinkedIn: blocked by login walls and terms (blocked-sources.md).
- Google Maps reviews: blocked by Google terms.
- Apple customer-reviews RSS: restricted, and capped at 500 reviews, so no history. Apple history is possible only through U6 captures.
- Meta Ad Library: the API excludes Brazilian commercial ads, and ads show only while active (source map section 7).
- Novo CAGED and RAIS public microdata: no CNPJ. Identified RAIS needs an MTE agreement, so no firm-level signal exists.
- Anatel service-quality indicators (`indicadores_qualidade_atendimento.zip`, IDA/RQUAL): not sampled. They are outside the Anatel mirror scope, and the time box ran out.
- Chrome UX Report popularity rank and Tranco list: free web-traffic proxies, not checked in this session.
- Similarweb, Sensor Tower, data.ai: paid vendors, listed only in the commodity column.
- B3: never touched.

## 4. Method notes (every command, verbatim)

I read `docs/blocked-sources.md` with the Read tool. Every other step was a Bash command. The `/tmp/u-family` samples are the only files written.

```
ls -la /Users/drapala/projects/personal/keranos/out/nowcast-spike/layer3/ ; wc -l /Users/drapala/projects/personal/keranos/docs/blocked-sources.md /Users/drapala/projects/personal/keranos/docs/sayari-br-source-map-2026-11-02.md
sed -n '1,105p' /Users/drapala/projects/personal/keranos/docs/sayari-br-source-map-2026-11-02.md | grep -n -i -E "^#|consumid|procon|sindec|apple|meta ad|reclame|anatel|ans |bacen|ranking|google|trends|caged|rais|gupy" | head -80
grep -n -i -E "consumid|procon|sindec|reclam|anatel|ans\b|igr|bacen|ranking|trends|caged|rais|gupy|app|store|archive|wayback|similarweb|retail|varejo|magazine|preço|price" /Users/drapala/projects/personal/keranos/out/nowcast-spike/layer3/TERMS.md | head -100
sed -n '72,105p' /Users/drapala/projects/personal/keranos/docs/sayari-br-source-map-2026-11-02.md; echo ----; head -5 /Users/drapala/projects/personal/keranos/out/nowcast-spike/layer3/targets.csv; wc -l /Users/drapala/projects/personal/keranos/out/nowcast-spike/layer3/targets.csv
ls /Users/drapala/projects/personal/keranos/out/nowcast-spike/ ; ls /Users/drapala/projects/personal/keranos/out/ | head -50
cd /Users/drapala/projects/personal/keranos/out/nowcast-spike; grep -n -i -E "A9|consumidor|U[0-9]|behavio" PLAN-alt-signals.md | head -40; echo ----; head -3 universe.csv; wc -l universe.csv; ls /Users/drapala/projects/personal/keranos/out/anatel-audit /Users/drapala/projects/personal/keranos/out/bacen-audit | head -40
head -60 /Users/drapala/projects/personal/keranos/out/anatel-audit/CONTEXT.md; echo ----; cat /Users/drapala/.claude/projects/-Users-drapala/memory/reference_keranos_gcp.md | head -30
CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com gcloud storage ls gs://keranos-lake/ 2>&1 | head -60
CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com gcloud storage ls -r "gs://keranos-lake/anatel-raw/**" 2>&1 | grep -i -E "consum|reclam" | head; echo ----; CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com gcloud storage ls gs://keranos-lake/bacen-raw/ 2>&1 | head -30
CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com gcloud storage ls -l -r "gs://keranos-lake/anatel-raw/**" 2>&1 | grep -v "_probe" | grep -i -E "consum|reclam" | head; echo "---- anatel non-probe count:"; CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com gcloud storage ls -r "gs://keranos-lake/anatel-raw/**" 2>&1 | grep -v _probe | wc -l; echo ---- bacen ranking; CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com gcloud storage ls -r "gs://keranos-lake/bacen-raw/**" 2>&1 | grep -i -E "ranking|reclam" | head
CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com gcloud storage cat "gs://keranos-lake/anatel-raw/_probe/20261103/zh_consumidor__consumidor_reclamacoes.zip.json" 2>&1 | head -c 1500; echo; echo ----; CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com gcloud storage cat "gs://keranos-lake/anatel-raw/_probe/20261103/zm_consumidor__consumidor_reclamacoes.zip.json" 2>&1 | head -c 2500
CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com gcloud storage cat "gs://keranos-lake/anatel-raw/_probe/20261103/zm_consumidor__consumidor_reclamacoes.zip.body" 2>/dev/null | strings | grep -i -E "\.csv|\.txt|\.xlsx" | sort -u | head -40
CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com gcloud storage cat "gs://keranos-lake/anatel-raw/_probe/20261103/zm_consumidor__consumidor_reclamacoes.zip.body" 2>/dev/null | LC_ALL=C strings | LC_ALL=C grep -i -E "csv|txt|xls|ods|odt" | LC_ALL=C sort -u | head -40
ls /Users/drapala/projects/personal/keranos/out/nowcast-spike/cvm-cache | head; find /Users/drapala/projects/personal/keranos/out -iname "*cad_cia*" 2>/dev/null | head; cut -d, -f1 /Users/drapala/projects/personal/keranos/out/nowcast-spike/layer3/targets.csv | head -80 | tr '\n' ' '
cd /tmp && mkdir -p u-family && cd u-family && curl -sS -m 30 -A "Mozilla/5.0 (research; keranos)" -o cgov_robots.txt -w "%{http_code} %{size_download}\n" https://www.consumidor.gov.br/robots.txt; cat cgov_robots.txt | head -30; sleep 5; curl -sS -m 60 -A "Mozilla/5.0 (research; keranos)" -o cgov_dadosabertos.html -w "%{http_code} %{size_download}\n" "https://www.consumidor.gov.br/pages/dadosabertos/externo/"; grep -o -i -E 'href="[^"]*(csv|zip|basecompleta|finalizada)[^"]*"' cgov_dadosabertos.html | head -20; grep -c -i -E 'csv|zip' cgov_dadosabertos.html
cd /tmp/u-family && sed -e 's/<[^>]*>/ /g' cgov_dadosabertos.html | tr -s ' \n' | grep -i -E "dados|base|mensal|download|csv|20[12][0-9]" | head -30; grep -o -E 'href="[^"]*"' cgov_dadosabertos.html | sort -u | head -60
cd /tmp/u-family && grep -o -E '(sAjaxSource|ajax|url)[^,;]{0,160}' cgov_dadosabertos.html | head -20; grep -o -E 'datatablesController[^"]*' cgov_dadosabertos.html | sort -u | head
cd /tmp/u-family && sleep 5 && curl -sS -m 60 -A "Mozilla/5.0 (research; keranos)" -o cgov_dt.js -w "%{http_code} %{size_download}\n" "https://www.consumidor.gov.br/datatablesController/datatables-31034.min.js?id=publicacoesDT&t=main&c=%2Fpages%2Fdadosabertos%2Fexterno%2F"; grep -o -E '(sAjaxSource|"url"|url:|ajax)[^,]{0,200}' cgov_dt.js | head -10
cd /tmp/u-family && sleep 5 && curl -sS -m 60 -A "Mozilla/5.0 (research; keranos)" -o cgov_pub.json -w "%{http_code} %{size_download}\n" "https://www.consumidor.gov.br/pages/publicacao/externo/publicacoes.json?indicadorTipoPublicacao=2"; python3 -c "
import json;d=json.load(open('cgov_pub.json'));print(type(d), list(d.keys())[:10] if isinstance(d,dict) else len(d))
rows=d.get('aaData') or d.get('data') or d
print(len(rows)); print(rows[:3]); print(rows[-3:])
"
cd /tmp/u-family && sleep 10 && curl -sS -m 90 -A "Mozilla/5.0 (research; keranos)" -H "X-Requested-With: XMLHttpRequest" -o cgov_pub.json -w "%{http_code} %{size_download}\n" "https://www.consumidor.gov.br/pages/publicacao/externo/publicacoes.json?indicadorTipoPublicacao=2&sEcho=1&iDisplayStart=0&iDisplayLength=500"; head -c 600 cgov_pub.json
grep -rn -o -E "dados\.gov\.br/dados/api[^\"' ]*|chave-api[^\"' ]*" /Users/drapala/projects/personal/keranos/out/anatel-audit/*.py 2>/dev/null | sort -u | head -10; ls -la ~/.config/keranos/dados-gov-token 2>&1 | awk '{print $1,$5}'
cd /tmp/u-family && K=$(cat ~/.config/keranos/dados-gov-token) && sleep 5 && curl -sS -m 60 -H "chave-api-dados-abertos: $K" -o dg_cgov.json -w "%{http_code} %{size_download}\n" "https://dados.gov.br/dados/api/publico/conjuntos-dados/reclamacoes-do-consumidor-gov-br"; python3 - <<'EOF'
import json
try:
    d=json.load(open('dg_cgov.json'))
except Exception as e:
    print('ERR',e, open('dg_cgov.json').read()[:300]); raise SystemExit
print(d.get('titulo'), d.get('organizacao') or d.get('nomeOrganizacao'), d.get('dataUltimaAtualizacaoArquivo'), d.get('periodicidade'))
rec=d.get('recursos',[])
print('n_resources',len(rec))
for r in sorted(rec,key=lambda r:r.get('titulo',''))[-6:]:
    print(r.get('titulo'), r.get('link'), r.get('dataUltimaAtualizacaoArquivo') or r.get('dataCatalogacao'))
for r in sorted(rec,key=lambda r:r.get('titulo',''))[:3]:
    print(r.get('titulo'), r.get('link'))
EOF
cd /tmp/u-family && K=$(cat ~/.config/keranos/dados-gov-token) && sleep 5 && curl -sS -m 60 -H "chave-api-dados-abertos: $K" -o dg_search.json -w "%{http_code} %{size_download}\n" "https://dados.gov.br/dados/api/publico/conjuntos-dados?isPrivado=false&nomeConjuntoDados=consumidor&pagina=1"; python3 -c "
import json;d=json.load(open('dg_search.json'))
for x in d: print(x.get('id'), '|', x.get('nome'), '|', x.get('titulo'), '|', x.get('nomeOrganizacao'))
"
cd /tmp/u-family && K=$(cat ~/.config/keranos/dados-gov-token) && for q in "consumidor.gov" "reclamacoes"; do sleep 5; curl -sS -m 60 -H "chave-api-dados-abertos: $K" -o dg_s2.json -w "$q %{http_code} %{size_download}\n" "https://dados.gov.br/dados/api/publico/conjuntos-dados?isPrivado=false&nomeConjuntoDados=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$q")&pagina=1"; python3 -c "
import json;d=json.load(open('dg_s2.json'))
for x in d: print(' ', x.get('id'), '|', x.get('nome'), '|', x.get('nomeOrganizacao'))
"; done
cd /tmp/u-family && K=$(cat ~/.config/keranos/dados-gov-token) && for id in edc6fa41-8c8b-4535-9f5d-7812475554ee 6a747a62-c702-4d9e-bbe2-44bf4aea2fc0 6f8af764-243f-4662-8038-5c8bf7e9db7b c4eab446-055c-4518-bdf3-f9348dec2145 c6c3401d-bc42-4d08-a7c4-c764bffea0e6 8ff7032a-d6db-452b-89f1-d860eb6965ff 58f997bf-96e7-4a3e-a8f7-937000f939c7 5a714676-e3cc-4563-a41d-19fc03d7fed1; do sleep 5; curl -sS -m 60 -H "chave-api-dados-abertos: $K" -o dg_$id.json -w "== $id %{http_code} %{size_download}\n" "https://dados.gov.br/dados/api/publico/conjuntos-dados/$id"; python3 - "$id" <<'EOF'
import json,sys
d=json.load(open(f'dg_{sys.argv[1]}.json'))
print(' title:', d.get('titulo'), '| periodicidade:', d.get('periodicidade'), '| atualizado:', d.get('dataUltimaAtualizacaoArquivo'), d.get('dataUltimaAtualizacaoMetadados'))
rec=d.get('recursos',[])
print(' n_resources:',len(rec))
hosts=sorted({(r.get('link') or '').split('/')[2] for r in rec if (r.get('link') or '').startswith('http')})
print(' hosts:',hosts)
for r in rec[:3]+rec[-3:]:
    print('  -', (r.get('titulo') or '')[:70], '|', r.get('link'), '|', r.get('formato'))
EOF
done
cd /tmp/u-family && dig +short dados.mj.gov.br A; host dados.mj.gov.br 2>&1 | head -2; sleep 5; curl -sS -m 30 -o bcb3_robots.txt -w "www3 robots %{http_code} %{size_download}\n" https://www3.bcb.gov.br/robots.txt; head -20 bcb3_robots.txt; sleep 5; curl -sS -m 60 -o bcb_rank_list.json -w "ranking list %{http_code} %{size_download}\n" "https://www3.bcb.gov.br/rdrweb/rest/ext/ranking"; python3 -c "
import json;d=json.load(open('bcb_rank_list.json'))
rows=d if isinstance(d,list) else d.get('rankings') or d
print(type(rows), len(rows)); print(rows[:2]); print(rows[-3:])
"
cd /tmp/u-family && python3 -c "
import json;d=json.load(open('bcb_rank_list.json'))
k=list(d.keys())[0]; rows=d[k]; print(k, type(rows), len(rows))
import collections
print(rows[0]); 
c=collections.Counter((r.get('tipo'),r.get('periodicidade')) for r in rows); print(c)
ys=sorted({(r.get('ano'),r.get('periodo'),r.get('periodicidade'),r.get('tipo')) for r in rows}); print(ys[:2], ys[-6:])
"
cd /tmp/u-family && python3 -c "
import json;d=json.load(open('bcb_rank_list.json'))
n=0
for a in d['anos']:
  for p in a['periodicidades']:
    ps=[x['periodo'] for x in p['periodos']]
    n+=sum(len(x['tipos']) for x in p['periodos'])
    print(a['ano'], p['periodicidade'], ps, sorted({t['tipo'] for x in p['periodos'] for t in x['tipos']}))
print('total files', n)
" | tail -20
cd /tmp/u-family && sleep 5 && curl -sS -m 30 -o /dev/null -w "www3 robots redirect -> %{redirect_url}\n" https://www3.bcb.gov.br/robots.txt; sleep 5; curl -sS -m 60 -D bcb_q3_hdr.txt -o bcb_rank_2026_t3.csv -w "%{http_code} %{size_download}\n" "https://www3.bcb.gov.br/rdrweb/rest/ext/ranking/arquivo?ano=2026&periodicidade=TRIMESTRAL&periodo=3&tipo=Bancos+e+financeiras"; grep -i -E "last-modified|content-disposition|date:" bcb_q3_hdr.txt; file bcb_rank_2026_t3.csv; iconv -f latin1 -t utf-8 bcb_rank_2026_t3.csv | head -5; wc -l bcb_rank_2026_t3.csv
cd /tmp/u-family && iconv -f latin1 -t utf-8 bcb_rank_2026_t3.csv > bcb_t3_utf8.csv && python3 - <<'EOF'
import csv,re,collections
rows=list(csv.DictReader(open('bcb_t3_utf8.csv'),delimiter=';'))
print('rows',len(rows))
print('tipo',collections.Counter(r['Tipo'] for r in rows))
print('cnpj filled',sum(1 for r in rows if r['CNPJ IF'].strip()), 'of', len(rows))
print('categoria',collections.Counter(r['Categoria'] for r in rows))
pat=re.compile(r'ITAU|BRADESCO|BANCO DO BRASIL|^BB |SANTANDER|BTG|BANRISUL|BMG|BRB|MERCANTIL|NU ?PAGAMENTOS|NUBANK|INTER|PAGSEGURO|PAGBANK|STONE|CAIXA|PAN|NUBANK|XP|MERCADO', re.I)
for r in rows:
    if pat.search(r['Instituição financeira']):
        print(' ', r['Tipo'], '|', r['CNPJ IF'], '|', r['Instituição financeira'], '|', r['Índice'], '|', r['Quantidade de reclamações procedentes'])
EOF
cd /tmp/u-family && sleep 5 && curl -sS -m 60 -o cdx_bcbrank.txt -w "%{http_code} %{size_download}\n" "https://web.archive.org/cdx/search/cdx?url=www3.bcb.gov.br/rdrweb/rest/ext/ranking&from=2025&fl=timestamp,statuscode,digest,length&collapse=digest"; cat cdx_bcbrank.txt | tail -20; wc -l cdx_bcbrank.txt
grep -rhoE "api/servico/sitebcb/[A-Za-z0-9_/?=&.-]+" /Users/drapala/projects/personal/keranos/modules 2>/dev/null | sort | uniq -c | sort -rn | head -15
cd /tmp/u-family && sleep 5 && curl -sS -m 30 -o ans_robots.txt -w "ans robots %{http_code} %{size_download}\n" https://dadosabertos.ans.gov.br/robots.txt; head -15 ans_robots.txt; sleep 5; curl -sS -m 60 -o ans_igr_dir.html -w "igr dir %{http_code} %{size_download}\n" "https://dadosabertos.ans.gov.br/FTP/PDA/IGR/IGR_versao_2023/"; sed -e 's/<[^>]*>/ /g' ans_igr_dir.html | tr -s ' ' | grep -v '^\s*$' | head -30
cd /tmp/u-family && sleep 5 && curl -sS -m 60 -r 0-65535 -o ans_igr_head.csv -w "head %{http_code} %{size_download}\n" "https://dadosabertos.ans.gov.br/FTP/PDA/IGR/IGR_versao_2023/pda-023-igr.csv"; head -4 ans_igr_head.csv | iconv -f latin1 -t utf-8 2>/dev/null || head -4 ans_igr_head.csv; sleep 5; curl -sS -m 60 -r -65536 -o ans_igr_tail.csv -w "tail %{http_code} %{size_download}\n" "https://dadosabertos.ans.gov.br/FTP/PDA/IGR/IGR_versao_2023/pda-023-igr.csv"; tail -3 ans_igr_tail.csv
cd /tmp/u-family && python3 - <<'EOF'
import re
raw=open('ans_igr_head.csv','rb').read()
txt=raw.decode('utf-8',errors='replace')
lines=txt.splitlines()[1:-1]
print('rows in 64KB head sample:',len(lines))
comp={l.split(';')[7] for l in lines if l.count(';')>=9}
print('competencias in sample:',sorted(comp))
pat=re.compile(r'HAPVIDA|NOTRE ?DAME|INTERM[EÉ]DICA|SUL ?AM[EÉ]RICA|PORTO SEGURO|ODONTOPREV|BRADESCO|QUALICORP|AMIL|UNIMED SEGUROS|CARE PLUS|SEGUROS UNIMED', re.I)
seen=set()
for l in lines:
    f=l.split(';')
    if len(f)>=9 and pat.search(f[1]):
        k=(f[0],f[1])
        if k not in seen:
            seen.add(k); print(' ',f[0],f[1],f[2],f[3],f[4])
EOF
cd /tmp/u-family && sleep 5 && curl -sS -m 30 -I "https://dadosabertos.ans.gov.br/FTP/PDA/demandas_dos_consumidores_reclamacao_beneficiarios/demandas_de_consumidor_reclamacao_beneficiarios.zip" | grep -i -E "HTTP/|last-modified|content-length"; sleep 5; curl -sS -m 60 -r 0-131071 -o anatel_head.bin -w "anatel head %{http_code} %{size_download}\n" "https://www.anatel.gov.br/dadosabertos/paineis_de_dados/consumidor/consumidor_reclamacoes.zip"; python3 - <<'EOF'
import zlib,struct
b=open('anatel_head.bin','rb').read()
sig,ver,flag,meth,mt,md,crc,cs,us,nl,el=struct.unpack('<IHHHHHIIIHH',b[:30])
name=b[30:30+nl].decode('latin1'); off=30+nl+el
print('member',name,'method',meth,'flag',flag)
d=zlib.decompressobj(-15)
out=d.decompress(b[off:])
t=out.decode('utf-8',errors='replace')
L=t.splitlines()
print('decoded lines',len(L))
for l in L[:4]: print(l[:400])
EOF
cd /tmp/u-family && python3 - <<'EOF'
import zlib,struct,collections
b=open('anatel_head.bin','rb').read()
nl,el=struct.unpack('<HH',b[26:30]); off=30+nl+el
t=zlib.decompressobj(-15).decompress(b[off:]).decode('utf-8',errors='replace').splitlines()
rows=[l.split(';') for l in t[1:-1]]
rows=[r for r in rows if len(r)==15]
print('rows',len(rows),'months',sorted({r[4] for r in rows}))
c=collections.Counter(r[12] for r in rows)
print('distinct Marca',len(c)); print(c.most_common(25))
EOF
cd /tmp/u-family && sleep 5 && curl -sS -m 30 -o anac_robots.txt -w "anac robots %{http_code} %{size_download}\n" https://sistemas.anac.gov.br/robots.txt; head -10 anac_robots.txt; sleep 5; curl -sS -m 60 -o anac_cgov_dir.html -w "dir %{http_code} %{size_download}\n" "https://sistemas.anac.gov.br/dadosabertos/Voos%20e%20opera%C3%A7%C3%B5es%20a%C3%A9reas/Dados%20do%20consumidor.gov/"; sed -e 's/<[^>]*>/ /g' anac_cgov_dir.html | tr -s ' ' | grep -v '^\s*$' | head -30
cd /tmp/u-family && sed -e 's/<[^>]*>/ /g' anac_cgov_dir.html | tr -s ' ' | grep -v '^\s*$' | tail -6; sleep 5; curl -sS -m 60 -r 0-65535 -o anac_2025_head.csv -w "anac 2025 head %{http_code} %{size_download}\n" "https://sistemas.anac.gov.br/dadosabertos/Voos%20e%20opera%C3%A7%C3%B5es%20a%C3%A9reas/Dados%20do%20consumidor.gov/dadosconsumidor2025.csv"; head -3 anac_2025_head.csv | cut -c1-700
cd /tmp/u-family && sleep 8 && curl -sS -m 120 -A "Mozilla/5.0 (research; keranos)" -o cgov_pub2.json -w "%{http_code} %{size_download} %{time_total}s\n" "https://www.consumidor.gov.br/pages/publicacao/externo/publicacoes.json?indicadorTipoPublicacao=2"; head -c 300 cgov_pub2.json; echo; sleep 5; curl -sS -m 60 -o cdx_cgov.txt -w "cdx %{http_code} %{size_download}\n" "https://web.archive.org/cdx/search/cdx?url=consumidor.gov.br/pages/publicacao/externo/&matchType=prefix&fl=timestamp,original,statuscode,length&collapse=urlkey&limit=200"; wc -l cdx_cgov.txt; grep -i -E "download|json" cdx_cgov.txt | tail -15
cd /tmp/u-family && sleep 5 && curl -sS -m 90 -L -A "Mozilla/5.0 (research; keranos)" -r 0-262143 -D cgov_dl_hdr.txt -o cgov_201911_head.bin -w "%{http_code} %{size_download} %{url_effective}\n" "https://www.consumidor.gov.br/pages/publicacao/externo/20191100000003350/download"; grep -i -E "^HTTP|content-type|content-disposition|content-length|last-modified|location" cgov_dl_hdr.txt; file cgov_201911_head.bin
cd /tmp/u-family && sleep 5 && curl -sS -m 60 -o cdx_cgov_da.txt -w "cdx %{http_code} %{size_download}\n" "https://web.archive.org/cdx/search/cdx?url=consumidor.gov.br/pages/dadosabertos/&matchType=prefix&fl=timestamp,original,statuscode,length&collapse=urlkey&limit=200"; cat cdx_cgov_da.txt | head -20; sleep 5; curl -sS -m 90 -A "Mozilla/5.0 (research; keranos)" -o cgov_empresas.html -w "empresas %{http_code} %{size_download}\n" "https://www.consumidor.gov.br/pages/principal/empresas-participantes"; grep -o -E 'sAjaxSource:"[^"]*"|datatablesController/[^"]*' cgov_empresas.html | head
cd /tmp/u-family && python3 - <<'EOF'
import re,html
t=open('cgov_empresas.html',encoding='utf-8',errors='replace').read()
# try common patterns
for pat in [r'<li[^>]*>\s*<a[^>]*>([^<]+)</a>', r'<td[^>]*>([^<]{3,80})</td>', r'title="([^"]{3,80})"', r'<option[^>]*>([^<]+)</option>']:
    m=re.findall(pat,t)
    print(pat, len(m), m[:5])
i=t.find('Magazine'); print(t[i-300:i+200] if i>0 else 'no Magazine')
EOF
cd /tmp/u-family && python3 - <<'EOF'
import re,csv,unicodedata,collections
t=open('cgov_empresas.html',encoding='utf-8',errors='replace').read()
names=re.findall(r"href=\"/pages/empresa/(\d+)/perfil\" class='href-empresa'>([^<]+)</a>",t)
print('participating trade names on page:',len(names), 'distinct ids', len({i for i,_ in names}))
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
T=list(csv.DictReader(open('/Users/drapala/projects/personal/keranos/out/nowcast-spike/layer3/targets.csv')))
print('targets',len(T))
hits=collections.defaultdict(list)
for r in T:
    keys=set()
    for d in [r['main_domain']]+[x for x in r['other_domains'].split('|') if x]:
        stem=d.split('.')[0]
        if len(stem)>=4: keys.add(norm(stem))
    for i,n in names:
        nn=norm(n)
        if any(k in nn for k in keys):
            hits[r['ticker']].append(n.strip())
    r['_keys']=keys
matched=[r for r in T if hits[r['ticker']]]
print('targets with >=1 trade-name match:',len(matched),'of',len(T))
for r in T:
    print(f"{r['ticker'][:14]:14} keys={sorted(r['_keys'])} -> {hits[r['ticker']][:4]}{' (+%d)'%(len(hits[r['ticker']])-4) if len(hits[r['ticker']])>4 else ''}")
EOF
cd /tmp/u-family && python3 - <<'EOF'
import re,unicodedata
t=open('cgov_empresas.html',encoding='utf-8',errors='replace').read()
names=[n.strip() for _,n in re.findall(r"href=\"/pages/empresa/(\d+)/perfil\" class='href-empresa'>([^<]+)</a>",t)]
def u(s): return unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
for q in [r'\btim\b',r'\bazul\b',r'hapvida',r'\bmovida\b',r'\bcvc\b',r'\bfleury\b',r'banco do brasil',r'\bc ?& ?a\b',r'meliuz',r'pague menos',r'\bpetz\b',r'arezzo',r'raizen|\bshell\b',r'\bgol\b',r'cobasi',r'sao luiz|rede d.or',r'cruzeiro do sul',r'\bunopar|pitagoras|kroton',r'\bser\b|uninassau|uninorte']:
    m=[n for n in names if re.search(q,u(n))]
    print(f'{q:28} {len(m):3} {m[:5]}')
EOF
cd /tmp/u-family && python3 - <<'EOF'
import re,csv,unicodedata
t=open('cgov_empresas.html',encoding='utf-8',errors='replace').read()
names=[n.strip() for _,n in re.findall(r"href=\"/pages/empresa/(\d+)/perfil\" class='href-empresa'>([^<]+)</a>",t)]
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
T=[r for r in csv.DictReader(open('/Users/drapala/projects/personal/keranos/out/nowcast-spike/layer3/targets.csv')) if r['ticker'].strip()]
print('B3-ticker rows',len(T),'blank-ticker rows',70-len(T))
GENERIC={'banco'}
m=0; zero=[]
for r in T:
    keys={norm(d.split('.')[0]) for d in [r['main_domain']]+[x for x in r['other_domains'].split('|') if x]}
    keys={k for k in keys if len(k)>=4 and k not in GENERIC}
    h=[n for n in names if any(k in norm(n) for k in keys)]
    if h: m+=1
    else: zero.append(r['ticker'])
print('rule A (domain stem >=4 chars, substring of normalized trade name): matched',m,'of',len(T))
print('unmatched:',zero)
EOF
cd /tmp/u-family && python3 - <<'EOF'
import csv
T=list(csv.DictReader(open('/Users/drapala/projects/personal/keranos/out/nowcast-spike/layer3/targets.csv')))
B=[r for r in T if r['ticker'].strip()]
for f in ['careers_url','gupy_slug','app_store_ids','play_package_names','reclame_aqui_slug']:
    print(f, 'filled in', sum(1 for r in B if r[f].strip()), 'of', len(B), 'B3 rows')
print('careers on gupy.io:', sum(1 for r in B if 'gupy.io' in r['careers_url']))
for r in B:
    if r['ticker'] in ('MGLU3','LREN3','AZUL3'): print(r['ticker'], r['careers_url'], r['app_store_ids'], r['play_package_names'])
EOF
cd /tmp/u-family && sleep 6 && curl -sS -m 90 -o cdx_mglu_app.txt -w "cdx app %{http_code} %{size_download}\n" "https://web.archive.org/cdx/search/cdx?url=apps.apple.com/br/app/*/id891130066&fl=timestamp,statuscode&filter=statuscode:200&collapse=timestamp:6"; wc -l < cdx_mglu_app.txt; head -2 cdx_mglu_app.txt; tail -2 cdx_mglu_app.txt; awk '{print substr($1,1,4)}' cdx_mglu_app.txt | sort | uniq -c | tr '\n' ' '; echo
cd /tmp/u-family && sleep 6 && curl -sS -m 90 -o cdx_lren_play.txt -w "cdx play %{http_code} %{size_download}\n" "https://web.archive.org/cdx/search/cdx?url=play.google.com/store/apps/details?id=br.com.lojasrenner&fl=timestamp,statuscode&filter=statuscode:200&collapse=timestamp:6"; echo "months with >=1 capture: $(wc -l < cdx_lren_play.txt)"; awk '{print substr($1,1,4)}' cdx_lren_play.txt | sort | uniq -c | tr '\n' ' '; echo; sleep 6; curl -sS -m 90 -o cdx_lren_gupy.txt -w "cdx careers %{http_code} %{size_download}\n" "https://web.archive.org/cdx/search/cdx?url=lojasrenner.gupy.io/&fl=timestamp,statuscode&filter=statuscode:200&collapse=timestamp:6"; echo "months with >=1 capture: $(wc -l < cdx_lren_gupy.txt)"; awk '{print substr($1,1,4)}' cdx_lren_gupy.txt | sort | uniq -c | tr '\n' ' '; echo
cd /tmp/u-family && for u in https://trends.google.com/robots.txt https://www.magazineluiza.com.br/robots.txt https://www.casasbahia.com.br/robots.txt https://www.mercadolivre.com.br/robots.txt; do sleep 5; f=robots_$(echo $u | cut -d/ -f3).txt; curl -sS -m 30 -A "Mozilla/5.0 (research; keranos)" -o $f -w "== $u %{http_code} %{size_download}\n" "$u"; done; echo; echo "--- trends"; grep -n -i -E "user-agent: \*|disallow|allow" robots_trends.google.com.txt | head -20
cd /tmp/u-family && cat robots_trends.google.com.txt; echo "--- magalu 403 body:"; sed -e 's/<[^>]*>/ /g' robots_www.magazineluiza.com.br.txt | tr -s ' \n' | head -c 400; echo; echo "--- casasbahia 403 body:"; sed -e 's/<[^>]*>/ /g' robots_www.casasbahia.com.br.txt | tr -s ' \n' | head -c 300; echo; echo "--- mercadolivre:"; grep -n -i -E "^user-agent: \*" -A 30 robots_www.mercadolivre.com.br.txt | head -30
cd /Users/drapala/projects/personal/metaxon/wiki/concepts/ 2>/dev/null && ls | wc -l && rg -il -e "complaint" -e "reclama" -e "customer satisfaction" -e "app rating" -e "app store" -e "google trends" -e "search volume" -e "web traffic" -e "job posting" -e "hiring" -e "glassdoor" -e "alternative data" -e "consumer review" -e "online review" -e "price scrap" -e "nowcast" . | head -30
cd /Users/drapala/projects/personal/metaxon/wiki/concepts/ && find . -name "*.md" | wc -l; for p in "complaint" "alternative data" "nowcast" "app store" "google trends" "job posting" "web traffic" "customer satisfaction" "price scrap"; do echo "== $p: $(rg -il "$p" . | tr '\n' ' ')"; done; echo; for f in platform-economics.md corporate-hierarchy-ewens-giroud.md citadel-2026-gic-rebuttal.md genai-online-labor-platforms-displacement.md; do echo "-- $f: $(grep -m1 -E '^status:' $f)"; rg -i -m3 -o ".{0,80}(complaint|alternative data|nowcast|app store|google trends|job posting|web traffic|customer satisfaction).{0,80}" $f; done
cd /Users/drapala/projects/personal/metaxon/wiki/concepts/ && for f in citadel-2026-gic-rebuttal.md corporate-hierarchy-ewens-giroud.md genai-online-labor-platforms-displacement.md platform-economics.md; do echo "-- $f"; grep -n -m3 -i -E "status|quarantine|source_quality" $f; done; rg -il -e "consumidor" -e "reclame aqui" -e "anatel" -e "procon" -e "investor attention" -e "search interest" . | head
cd /Users/drapala/projects/personal/metaxon/wiki/concepts/ && rg -i -o -m2 ".{0,60}(consumidor|reclame aqui|anatel|procon|investor attention|search interest).{0,60}" zelox-attention-feature-ranking.md platform-moat-entrenchment.md incentive-theory-procurement.md continuous-kyc-aml-sanctions-pep-screening-2026.md platform-economics.md; ls /Users/drapala/projects/personal/metaxon/wiki/ | head; rg -il -e "alternative data" -e "complaint" -e "google trends" /Users/drapala/projects/personal/metaxon/wiki/ 2>/dev/null | head -5
grep -n -m3 -E "source_quality|quarantine:" /Users/drapala/projects/personal/metaxon/wiki/concepts/continuous-kyc-aml-sanctions-pep-screening-2026.md; cd /Users/drapala/projects/personal/keranos/out/nowcast-spike && grep -l -i -E "consumidor|complain|reclama|anatel|app store|trends|caged" *.md 2>/dev/null; sed -n '1,40p' PLAN-alt-signals.md | grep -n -E "^\| (A9|A1|A2|B1|B2) |^#|status|queue" | head -20; QH=$(ls -d ~/projects/personal/quant-harness 2>/dev/null); echo "qh=$QH"; [ -n "$QH" ] && rg -il -e "complaint" -e "consumidor" -e "reclama" -e "app rating" -e "google trends" "$QH" | head
ls /Users/drapala/projects/personal/quant-harness/research/signal-catalog-2026-11/raw/ 2>/dev/null; rg -n -i -m6 "complain|consumidor|reclama|app rating|google trends|search volume|job posting|web traffic" /Users/drapala/projects/personal/quant-harness/research/signal-catalog-2026-11/raw/family-L-literature.md | cut -c1-400
sed -n '23p' /Users/drapala/projects/personal/quant-harness/research/signal-catalog-2026-11/raw/family-L-literature.md | cut -c1-1500; echo; sed -n '255,275p' /Users/drapala/projects/personal/quant-harness/research/signal-catalog-2026-11/raw/family-L-literature.md | cut -c1-600; ls -la /Users/drapala/projects/personal/metaxon/outputs/reports/scout-2026-11-09-alt-data-satellite-consumer-complaints.md 2>&1 | awk '{print $NF}'
cd /tmp/u-family && sleep 5 && curl -sS -m 60 -r 0-131071 -o ans_nip_head.bin -w "ans nip head %{http_code} %{size_download}\n" "https://dadosabertos.ans.gov.br/FTP/PDA/demandas_dos_consumidores_reclamacao_beneficiarios/demandas_de_consumidor_reclamacao_beneficiarios.zip"; python3 - <<'EOF'
import zlib,struct
b=open('ans_nip_head.bin','rb').read()
sig,ver,flag,meth,mt,md,crc,cs,us,nl,el=struct.unpack('<IHHHHHIIIHH',b[:30])
name=b[30:30+nl].decode('latin1'); off=30+nl+el
print('member',name,'method',meth)
out=zlib.decompressobj(-15).decompress(b[off:])
L=out.decode('latin1',errors='replace').splitlines()
print('decoded lines',len(L))
for l in L[:3]: print(l[:500])
EOF
cd /tmp/u-family && sleep 5 && curl -sS -m 60 -A "keranos-research/0.1 (drapala.joao research; contact via github drapala)" -o wiki_mglu.json -w "wikimedia %{http_code} %{size_download}\n" "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/pt.wikipedia/all-access/user/Magazine_Luiza/monthly/2015070100/2026103100"; python3 -c "
import json;d=json.load(open('wiki_mglu.json'))['items']
print('months',len(d), d[0]['timestamp'], d[0]['views'], '...', d[-1]['timestamp'], d[-1]['views'])
"
```

Failures and empty results, with the reason each one does not count as absence:
- consumidor.gov.br list: 504 three times. This is a server timeout. The download endpoint answered 200.
- dados.gov.br `reclamacoes-do-consumidor-gov-br`: 404, a wrong name guess. The search by name found no consumidor.gov.br main dataset, only the ANAC copy.
- Wayback CDX for the Bacen ranking list: 200 with 0 rows. So there is no capture, which means no lag evidence from Wayback.
- Wayback CDX for consumidor.gov.br `/pages/dadosabertos/`: timed out after 60 s. Not retried.
- Wayback CDX for the Magalu App Store page: 0 rows, because CDX does not support a wildcard in the middle of the path. This is not a density result.
- `sistemas.anac.gov.br/robots.txt`: connection reset. The ANAC robots rules are unknown.
- The first rule-A run gave inflated counts for the 6 blank-ticker rows, because they shared one dictionary key. The second run fixed this by keeping only the 64 B3-ticker rows.

## 5. metaxon coverage

- `metaxon/wiki/concepts/` has 353 files. No file covers consumer complaints, alternative data, nowcasting, Google Trends, web traffic or price scraping as firm or return signals. `rg -il` returned no files for "complaint", "alternative data", "nowcast", "google trends", "web traffic" and "price scrap".
- The concept files have no `status:` line. I checked 4 of them, and each carries `source_quality:` and `quarantine:` instead.
- Tangential only:
  - `citadel-2026-gic-rebuttal.md` (`source_quality: medium`, `quarantine: true`): job postings are not realized employment.
  - `corporate-hierarchy-ewens-giroud.md` (`source_quality: high`, `quarantine: false`): job postings as an AI-skill measure.
  - `continuous-kyc-aml-sanctions-pep-screening-2026.md` (`source_quality: medium`, `quarantine: false`): Reclame Aqui as a B2C risk source.
  - `platform-economics.md` (`source_quality: medium`, `quarantine: false`): the App Store as a platform, not as a ratings signal.
- Outside the concepts folder, a 2026-11-09 scout report covers complaints: `/Users/drapala/projects/personal/metaxon/outputs/reports/scout-2026-11-09-alt-data-satellite-consumer-complaints.md`. Its summary is in `/Users/drapala/projects/personal/quant-harness/research/signal-catalog-2026-11/raw/family-L-literature.md` line 23 and lines 259-264. It cites Cai et al. (SSRN 7438881), where complaints predict lower returns. Product-quality complaints and slow resolution carry the most information. It also cites Kleymenova et al. (FDIC 2024) on CFPB complaints and bank stock prices. No study links complaints to B3 returns.