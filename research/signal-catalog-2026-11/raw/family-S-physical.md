## 1. Catalog: family S (physical and remote sensing)

Summary: most S rows are LEVEL signals. By lesson 1, a level series about volume is probably already in the price. Three rows have STRESS shape, open terms and a lag of a day or less: **A5** (curtailment per plant), **S2** (forced outage per plant) and **A7** (a hot spot that goes dark). The ONS data has no saved vintages, so a backtest needs our own daily snapshots. Nothing in family S is in the lake yet.

| id | signal (quantity and its base) | event the market learns later (and channel) | class (timing / slow / both) | source (dataset, host, spec or META URL) | terms | in the lake | publication lag (ONE dated evidence) | universe | instrument | commodity | known results | literature | look-ahead risk |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A4 | Crop-health score (NDVI) on the company's own farm polygons. Base: the same 10-day window, mean of the 3 prior seasons, same polygons | Crop yield or planted-area surprise. The company learns it through crop updates and quarterly results (SLCE, AGRO). CONAB monthly state estimates come first (not checked) | LEVEL for crop health, because CONAB and weather already price the region. STRESS only for a drought or frost that hits one farm. Slow: weak (one reading per season) | Sentinel-2 L2A COGs, STAC `earth-search.aws.element84.com/v1`, collection `sentinel-2-l2a` (no login). Also Copernicus Data Space (needs a login). Polygons: SICAR `consultapublica.car.gov.br` | Sentinel: allowed. The CDSE terms say "free, full and open basis" (I did not read the full Legal Notice). SICAR: not verified. On 2026-11-09 `/publico/estados/downloads` went 302 to `/publico/imoveis/index`, which went 302 again with 0 bytes | no | Item S2B_23LLG_20261109_0_L2A: sensed 2026-11-09T13:25:43Z, `created` 2026-11-09T19:40:29Z on Earth Search (about 6 h) | Not computed. I did not verify if the public CAR file carries an owner CPF/CNPJ. Farm lists must come from company documents. Cloud check (from a command): 86 L2A items over a 0.3° box in western Bahia, Nov 2025 to Mar 2026. 16 have tile cloud below 20%, and only 1 of those is in Dec 2025 | see family M | Planet, EarthDaily/Descartes (paid, not checked). Free: CONAB, GEOGLAM (not checked) | none in this program | Tangential only: `carbon-credit-mrv-verra-gold-standard-icvcm-dmrv.md` line 55 "Satellites + remote sensing → forest cover, biomass, land-use change". The file has no `status:` line. It has `freshness_status: current` and `quarantine: false` | Processing baseline changes: current items show `s2:processing_baseline` 05.13, and older items use other baselines. A radiometric offset came in at baseline 04.00 (from memory, not checked). Cloud masks get reprocessed |
| A5 | Curtailed energy per plant: the sum over half-hours with `flg_geracaorestrita`≠0 of (reference generation − verified generation). Base: the plant's reference generation | Lost revenue and a lower generation number in the quarterly release (AURE, EGIE, CPFE, AXIA, Serena). Also ANEEL/ONS reimbursement decisions | STRESS. Both timing and slow: a curtailment wave that lasts a quarter is a slow cash-flow hit | ONS `restricao_coff_eolica_detail_tm` (wind, per plant, 30 min, 2021-10 onward, 62 monthly parquets). ONS `restricao_coff_fotovoltaica_detail_tm` (solar, 2024-04 onward, 32 parquets). Public S3 `ons-aws-prod-opendata`. META: `DicionarioDados_RestricaoContrainedoff_UsiEolicas_DetalhamentoPorUsina.json` in the same prefix | Allowed: CC-BY (dataset page says "LICENÇA CC-BY"). The dados.ons.org.br robots.txt disallows `/api/`, so read the S3 files | no | RESTRICAO_COFF_EOLICA_DETAIL_2026_11.csv: S3 LastModified 2026-11-09T15:06:36Z. The last `din_instante` in the parquet is 2026-11-08 23:30 (D+1) | 1,078 wind plants (CEG) in the Nov 2026 sample. 176,632 of 413,952 half-hour rows have the restriction flag set (I did not read the flag codes). SIGA has 997 distinct owner strings for these plants (SPE level). A parent-name match finds only 56 (Serena 28, AXIA 23, CPFL 5). A full map needs the RFB partner graph, which is in the lake | see family M | Free ONS dashboards. Consultancies not checked | None. The nearest is A2 (a level series): gate 1 PASS, gate 2 FAIL | no coverage | The October file was rewritten on 2026-11-09 (LastModified 15:17). ONS keeps no vintages, so a backtest needs our own daily snapshots |
| A6 | NO2 over the plant: tropospheric NO2 column over the plant pixel minus a regional background. 30-day mean, compared with the same months of prior years | Production volume, or a long stop (blast furnace reline, refinery turnaround). Channels: production reports, results, fato relevante | LEVEL (activity tracks volume, lesson 1). STRESS only for a full stop at an isolated large source. Slow: unlikely | S5P L2 NO2 (`L2__NO2___`, NRTI and OFFL). Copernicus Data Space OData `catalogue.dataspace.copernicus.eu/odata/v1/Products`. NASA GES DISC also holds "HiR" copies | Allowed: free, full and open. Download needs a CDSE account. Catalogue search is open | no | NRTI orbit 47023: sensed to 2026-11-09T19:16:17Z, published 2026-11-09T20:16:07Z (1 h). OFFL orbit 46902: sensed 2026-11-01, published 2026-11-09T20:08:11Z (8 days) | Not computed: I did not measure how the pixel overlaps each plant. Pixel size is 5.5 × 3.5 km at nadir since 2019-08-06 (orbit 9388) and 7 × 3.5 km before (ESA/TROPOMI pages found by web search). Pixels are larger off nadir. Usiminas Ipatinga, CSN Volta Redonda and REDUC sit next to cities, so traffic NO2 shares their pixel. SIGA locates 59 industrial thermal-plant sites of 8 listed groups (see A7) | see family M | Kayrros (paid). Free: Copernicus Browser, NASA | none | no coverage | The processor version is in the file name (020901). Reprocessed (RPRO) history and the 2019 pixel change break the series. NRTI values differ from OFFL values |
| A7 | VIIRS hot-spot count and fire radiative power within 1–2 km of the plant, per week. Event: a site that normally fires goes dark, or a new persistent flare appears | Plant stop or restart. Channels: fato relevante, production report, results | STRESS, timing. Slow if the stop lasts weeks | NASA FIRMS VIIRS near-real-time files at `firms.modaps.eosdis.nasa.gov/data/active_fire/...` (NOAA-20 `J1_VIIRS_C2_South_America_7d.csv`, S-NPP, NOAA-21). Archive through the API with a MAP_KEY | Allowed. The near-real-time text files need no key. The API needs a free MAP_KEY by email, limit "5000 transactions / 10-minute interval" | no | J1 7d file: Last-Modified 2026-11-09 19:42:02 GMT, holds 1,660 detections dated 2026-11-09 (same day) | 59 SIGA thermal-plant rows matched by owner name: PETR 25, USIM 4, CSNA 2, GGBR 2, BRKM 5, SUZB 9, KLBN 5, VALE 7 (2 of the Vale rows are false matches). 11 rows had ≥1 NOAA-20 detection within 2 km in 2026-11-02..09, and 3 within 1 km: Vale Tubarão, CSN CTE II, Vale do Açu. Several rows share one site (3 Usiminas, 3 Vale Tubarão). Zero detections at Gerdau Ouro Branco, REDUC, and all Suzano and Klabin mills | see family M | Kayrros (paid). Free: FIRMS map | none | no coverage | The standard product later replaces near-real-time detections. The static-source "type" flag exists only in the standard archive. Rows carry a collection version (2.0NRT). The S-NPP 7d file was broken on 2026-11-09: 851 rows, all dated 2026-11-02 |
| A11 | ADS-B ferry flights: count of new Embraer airframes on first flights out of São José dos Campos and Gavião Peixoto (and Melbourne FL for Phenom/Praetor), per month. Base: the pace the annual guidance needs | Quarterly deliveries release. The 3Q26 release is dated 2026-10-02 (66 aircraft), 2 days after quarter end. The ITR comes later | Timing only, inside the quarter. STRESS if deliveries stall (supplier problem). Slow: no, because the count is public 2 days after quarter end | OpenSky Network REST/Trino. Alternative: adsb.lol `globe_history_2026` GitHub releases | OpenSky: restricted. Its licence covers "solely ... non-profit research and non-profit education", and for-profit use needs a written licence (Wayback capture 2026-10-14). Anonymous use gets 400 credits/day per endpoint. adsb.lol: allowed under ODbL-1.0 (attribution, share-alike on a derived database) | no | adsb.lol release v2025.12.30-planes-readsb-prod-0 published 2025-12-31T03:26:26Z (about 1 day) | 1 firm (EMBJ). Not computed: receiver coverage around the two Embraer airfields | see family M | Cirium, Spire Aviation (paid). Free: adsb.lol | none | no coverage | Low. But matching an airframe to a delivery (test, demo or ferry flight) is heuristic, and ADS-B coverage changes over time |
| A12 | Ship line-ups: scheduled and realized tonnage per terminal, operator and cargo, against the same weeks of the prior year. Also covers monthly port-authority statistics | Export volume in quarterly results. Vale publishes a production report before results | LEVEL (export volume is in the price, lesson 1). STRESS: a queue build-up or a berth stop. Slow: weak | APPA Paranaguá "LINE UP RETROATIVO" HTML page, `appaweb.appa.pr.gov.br/appaweb/pesquisa.aspx?WCI=relLineUpRetroativo`. Santos (APS) and Itaqui (EMAP) also checked. ANTAQ is blocked. Monthly port statistics: not checked | APPA: paced. It has no robots.txt (the path returns HTML), no captcha, and I found no terms page. Santos: unreachable (connection reset, 2026-11-09). Itaqui: restricted (robots has `Content-Signal: ai-train=no, use=reference` and `ClaudeBot Disallow: /`). ANTAQ: blocked (Cloudflare, listed in blocked-sources.md) | no | APPA page stamped "Emissão: 09/11/2026 17:20", with rows "Chegada 05/11/2026", so the data is live. History exists only in Wayback: sparse captures from 2016-03-05 to 2024-09-07 (1 CDX page) | The 2026-11-09 APPA page holds 219 IMO numbers. String counts: PETROBRAS 19, CARGILL 7, KLABIN/SUZANO/VALE/RUMO/RAIZEN 0. Vale's own terminals are not in a port-authority line-up (not checked) | see family M | Kpler, Vortexa, Spire Maritime (paid). Cargonave not checked | A2 (volume level): gate 1 PASS, gate 2 FAIL | no coverage | A line-up is a forecast and is overwritten as ships berth. There are no vintages unless we take snapshots |
| S1 | Hourly generation per plant (MWh) against installed capacity. For ENEV and the Petrobras gas plants: dispatch hours | Quarterly generation volume and dispatch revenue (ENEV, AURE, EGIE, AXIA, CMIG, CPLE). Analysts read this data | LEVEL (in the price). Slow: no | ONS `geracao_usina_2_ho` on S3: yearly files from 2000, then monthly (81 parquets). META: `DicionarioDados_GeracaoPorUsina.json` | Allowed: CC-BY | no | GERACAO_USINA-2_2026_11.csv: LastModified 2026-11-09T15:04:57Z. The last `din_instante` is 2026-11-08 23:00 (D+1) | 322 plants with a CEG code in Nov 2026: 165 hydro, 137 thermal, 12 wind, 6 solar, 2 nuclear. By SIGA owner name, 29 belong to PETR/GGBR/USIM/CSNA/VALE/SUZB/KLBN/BRKM/RAIZ/ENEV (23 thermal) | see family M | Free ONS and CCEE dashboards | A2: gate 1 PASS, gate 2 FAIL | no coverage | Monthly files are rewritten after the month ends. No vintages |
| S2 | Forced outage per plant: hours where `val_dispoperacional` is below X% of `val_potenciainstalada` | Lost generation, availability penalties, fuel cost. Learned through results, or a fato relevante for a large unit | STRESS. Both timing and slow | ONS `disponibilidade_usina_ho` (hourly, 2015-01 onward, 49 parquets). Also `taxa_teif_teip` | Allowed: CC-BY | no | DISPONIBILIDADE_USINA_2026_11.parquet: LastModified 2026-11-09T15:03:15Z. I did not read the last row | Not computed: I downloaded only the data dictionary, not a sample. The plant set is probably close to S1 (unverified) | see family M | Free ONS dashboards | none | no coverage | DISPONIBILIDADE_USINA_2015_01.csv was rewritten on 2025-10-09, so history is re-issued. The dictionary has no field that separates planned from forced outage |
| S3 | Weather: rainfall and temperature anomaly over cane and grain areas (SMTO, RAIZ, JALL, SLCE) and over hydro basins | Crop and cane crush (UNICA reports may come first, not checked). Hydro deficit cost (GSF) | STRESS (drought, frost), but regional and public. Slow: weak | INMET `portal.inmet.gov.br/dadoshistoricos` yearly zips, and `apitempo.inmet.gov.br` | Blocked (why): both hosts reset the connection from this machine on 2026-11-09. I did not route around it. The ONS substitute `precipitacao_estacao_di` holds only 2020 and 2021 files | no | Not computed: host unreachable | Not computed: host unreachable | see family M | Many free weather dashboards | none | no coverage | Station data is revised after quality checks (not checked) |
| S4 | Reservoirs: stored energy (EAR %) and natural inflow (ENA) per reservoir and basin | Hydro deficit cost (GSF) for hydro generators (AXIA, CMIG, CPLE, EGIE, AURE), and the spot price (PLD) | LEVEL, watched daily. STRESS in drought years. Slow: no | ONS `ear_reservatorio_di`, `ena_reservatorio_di`, `reservatorio` (S3, CC-BY). ANA SAR `www.ana.gov.br/sar/` answered HTTP 200 (terms not read) | ONS: allowed (CC-BY). ANA: not verified | no | EAR_DIARIO_RESERVATORIOS_2026.parquet: LastModified 2026-11-09T15:01:41Z. I did not read the last row | Not computed: no map from reservoir to owner. SIGA hydro plants by owner name: AXIA 34, CMIG 19, CBA 16, AURE 11, EGIE 10 | see family M | Consultancies not checked. Free ONS dashboards | The A2 level result applies | no coverage | EAR_DIARIO_RESERVATORIOS_2000.parquet was rewritten on 2026-10-29, so history is re-issued |
| S5 | Road traffic counts: vehicles per federal-road count point, and the share of heavy vehicles | Toll-road traffic (MOTV, ECOR) and freight demand (RAIL, JSLG, SIMH). ANTT already publishes toll traffic per concession every month | LEVEL. Slow: no | DNIT PNCT `servicos.dnit.gov.br/dadospnct` (a Next.js app with a Downloads section) | Not verified: the page answered 200, but I did not read robots or terms | no | Not computed: I did not list the download files | Not computed | see family M | none | A2 level result | no coverage | Counts may be imputed and revised (not checked) |
| S6 | ANP fuel sales: monthly m3 per distributor (VBBR, UGPA, RAIZ) | Quarterly volumes. Analysts read ANP every month (already on the plan's lower-priority list) | LEVEL. Slow: no | ANP open data, "vendas de derivados de petróleo e biocombustíveis" (gov.br/anp) | Allowed (gov.br open data, licence not read) | no | Not computed: the file sends no Last-Modified header | Not computed. The open-data files on that page have no distributor column. Example: the diesel-by-producer CSV header is `ANO;COMBUSTÍVEL;REGIÃO;ESTADO;MÊS;VENDAS` (29,610 bytes) | see family M | Free ANP dashboards | A2 level result | no coverage | ANP revises past months (not checked) |

## 2. Operator decisions

- AGUARDA-OP: **OpenSky licence (A11).** The licence covers only non-profit research and education. Trading for personal profit is probably outside it. Options: use adsb.lol (ODbL-1.0), or ask OpenSky for a written licence.
- AGUARDA-OP: **Unreachable hosts.** INMET (both hosts) and the Santos Port Authority reset the connection from this laptop. Options: fetch from the GCP project (same question as the CCEE case), or drop them. Do not rotate IPs.
- AGUARDA-OP: **Itaqui.** Its robots.txt disallows ClaudeBot and sets `ai-train=no, use=reference`. Decide whether an agent may read its line-up for reference use.
- AGUARDA-OP: **APPA Paranaguá.** I found no robots.txt and no terms page. Decide whether paced daily snapshots of the line-up page are acceptable.
- AGUARDA-OP: **Accounts.** A Copernicus Data Space account is needed for S5P/Sentinel downloads. Earth Search on AWS needs no login for Sentinel-2 only. A free FIRMS MAP_KEY (by email) is needed for the archive API.
- AGUARDA-OP: **Daily snapshot job.** The ONS files (A5, S1, S2, S4) are rewritten in place and keep no vintages. A point-in-time test needs a daily job that snapshots them into the lake. This is an infrastructure and cost choice.
- AGUARDA-OP: **SICAR (A4).** The download page redirects in a loop, and I did not verify an owner identifier in the public CAR file. Decide whether to build farm lists from company documents (SLCE FRE) instead.
- AGUARDA-OP: **Priority.** Lesson 1 favours the three stress rows (A5, S2, A7) over the level rows (S1, A6, A12, S4, S5, S6). A5 needs the RFB partner graph to map the SPE owners of wind plants to listed parents.
- AGUARDA-OP: **New idea, not checked.** Commissioning dates: SIGA `DatEntradaOperacao` and ANEEL operation-release orders, compared with company guidance on start dates, as a timing event for renewable developers.

## 3. Excluded and why

- **ANP sales per distributor:** the open-data files have no distributor column (header checked). It is also a level series on the lower-priority list.
- **ONS precipitation as an INMET substitute:** it holds only the 2020 and 2021 files.
- **ANTAQ port statistics:** blocked by Cloudflare (blocked-sources.md). Santos statistics are unreachable from this machine.
- **The S-NPP FIRMS 7d file:** broken on 2026-11-09 (851 rows, all dated 2026-11-02). I used the NOAA-20 file instead.
- **Paid imagery, AIS and card spending:** already out per PLAN-alt-signals.md.
- **Night lights (VIIRS Black Marble) and Sentinel-1 radar for stockpiles:** not checked inside the time box. Both are probably level signals and coarse.
- **B3:** never touched.

## 4. Method notes

Samples are in `/tmp/s-catalog/`: coff_eol_2026_11.parquet (3.97 MB), ger_usina_2026_11.parquet (1.28 MB), disp_dict.json, firms_viirs_snpp_SA_7d.csv (70 KB), firms_j1_SA_7d.csv (5.3 MB), siga.csv (7.9 MB), s2_stac.json, appa_lineup.html, anp_vendas.html, osky_terms.html and header files.

Two departures from the rules:
- I took two FIRMS samples, because the first file was broken.
- I took two ONS data samples, from two datasets on the same S3 host.

Requests to the same host had gaps of 5 s or more, by `sleep` or by separate tool calls. I wrote no files outside /tmp.

Commands, verbatim and in order:
```
cat /Users/drapala/projects/personal/keranos/out/nowcast-spike/PLAN-alt-signals.md; echo ===; sed -n 1,200p /Users/drapala/projects/personal/quant-harness/LESSONS.md
cat /Users/drapala/projects/personal/keranos/docs/blocked-sources.md; ls /Users/drapala/projects/personal/keranos/out/nowcast-spike/
sed -n 1,200p /Users/drapala/projects/personal/quant-harness/LESSONS.md
ls /Users/drapala/projects/personal/metaxon/wiki/concepts/ | wc -l; grep -ril -E "satellite|remote sensing|sentinel|NDVI|TROPOMI|FIRMS|ADS-B|AIS |alternative data|nowcast|night ?light|VIIRS" /Users/drapala/projects/personal/metaxon/wiki/concepts/ | head -40
cd /Users/drapala/projects/personal/metaxon/wiki/concepts/ && grep -il -E "satellite|remote sensing|sentinel-[0-9]|NDVI|TROPOMI|NASA FIRMS|ADS-B|alternative data|nowcast|nightlight|night-time light|VIIRS|geospatial|Orbital Insight|Kayrros" *.md; echo "---control"; grep -il "procurement" procurement-signals-credit-default-prediction.md
cd /Users/drapala/projects/personal/metaxon/wiki/concepts/ && for f in carbon-credit-mrv-verra-gold-standard-icvcm-dmrv.md esg-reporting-csrd-gri-sasb-issb-tcfd-sbti.md osint-methodology-bellingcat-tracelabs-maltego.md; do echo "## $f"; grep -m2 -E "^status:|^ *status:" $f; grep -n -i -o -E ".{0,80}(satellite|remote sensing|sentinel-[0-9]|NDVI|TROPOMI|FIRMS|ADS-B|alternative data|nowcast|VIIRS|geospatial|Kayrros).{0,80}" $f | head -5; done; ls | grep -i -E "alpha|quant|event-study|factor|price|market|anomal"
cd /Users/drapala/projects/personal/metaxon/wiki/concepts/ && for f in carbon-credit-mrv-verra-gold-standard-icvcm-dmrv.md esg-reporting-csrd-gri-sasb-issb-tcfd-sbti.md osint-methodology-bellingcat-tracelabs-maltego.md; do echo "## $f"; grep -m2 -E "status:" $f; grep -n -i -E "satellite|remote sensing|sentinel-[0-9]|NDVI|TROPOMI|FIRMS|ADS-B|alternative data|nowcast|VIIRS|geospatial|Kayrros" $f | cut -c1-220 | head -5; done; echo; ls | grep -i -E "alpha|quant|event|factor|price|market|anomal|stat-arb"
CLOUDSDK_CORE_ACCOUNT=joao.drapala@gmail.com gsutil ls gs://keranos-lake/ 2>&1 | head -60
head -3 /Users/drapala/projects/personal/keranos/out/nowcast-spike/universe.csv; wc -l /Users/drapala/projects/personal/keranos/out/nowcast-spike/universe.csv
curl -s -m 30 "https://ons-aws-prod-opendata.s3.amazonaws.com/?list-type=2&prefix=dataset/&delimiter=/" | tr '<' '\n' | grep -E "^Prefix>" | sed 's/Prefix>//' | head -150
for p in restricao_coff_eolica_detail_tm restricao_coff_fotovoltaica_detail_tm geracao_usina_2_ho disponibilidade_usina_ho; do echo "## $p"; curl -s -m 30 "https://ons-aws-prod-opendata.s3.amazonaws.com/?list-type=2&prefix=dataset/$p/" | python3 -c "
import sys,re
x=sys.stdin.read()
ks=re.findall(r'<Key>(.*?)</Key><LastModified>(.*?)</LastModified>.*?<Size>(\d+)</Size>',x)
print('n_keys',len(ks))
for k in ks[:3]+ks[-4:]: print(k)
"; sleep 5; done
for p in restricao_coff_eolica_detail_tm restricao_coff_fotovoltaica_detail_tm geracao_usina_2_ho disponibilidade_usina_ho; do curl -s -m 30 "https://ons-aws-prod-opendata.s3.amazonaws.com/?list-type=2&prefix=dataset/$p/" | python3 -c "
import sys,re
x=sys.stdin.read()
ks=[k for k in re.findall(r'<Key>(.*?)</Key>',x) if k.endswith('.parquet')]
print('$p', 'parquet files',len(ks),'first',ks[0].split('/')[-1],'last',ks[-1].split('/')[-1])
"; sleep 5; done
mkdir -p /tmp/s-catalog && cd /tmp/s-catalog && curl -s -m 60 -o coff_eol_2026_11.parquet "https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/restricao_coff_eolica_detail_tm/RESTRICAO_COFF_EOLICA_DETAIL_2026_11.parquet"; sleep 5; curl -s -m 60 -o ger_usina_2026_11.parquet "https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/geracao_usina_2_ho/GERACAO_USINA-2_2026_11.parquet"; sleep 5; curl -s -m 30 -o disp_dict.json "https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/disponibilidade_usina_ho/DicionarioDados_Disponibilidade_Usinas.json"; ls -la; ls ~/projects/personal/keranos/.venv/bin/python 2>/dev/null; which python3
/bin/ls -la /tmp/s-catalog; /opt/homebrew/bin/python3 -c "import pyarrow, pandas; print('ok')" 2>&1; /bin/ls ~/projects/personal/keranos/.venv/bin/python ~/projects/personal/quant-harness/.venv/bin/python 2>&1
cd /tmp/s-catalog && uv run --quiet --no-project --with pandas --with pyarrow python -c "
import pandas as pd
for f in ['coff_eol_2026_11.parquet','ger_usina_2026_11.parquet']:
    d=pd.read_parquet(f); print('##',f,d.shape); print(list(d.columns)); print(d.head(2).T.to_string()[:1500])
    tcol=[c for c in d.columns if 'din' in c.lower() or 'data' in c.lower()]
    print('time cols',tcol, [ (d[c].min(), d[c].max()) for c in tcol][:2])
"; cat disp_dict.json | head -c 1800
cd /tmp/s-catalog && uv run --quiet --no-project --with pandas --with pyarrow python -c "
import pandas as pd
c=pd.read_parquet('coff_eol_2026_11.parquet')
print('coff eol: distinct ceg',c.ceg.nunique(),'distinct conjunto',c.nom_conjuntousina.nunique(),'rows restricted',int((c.flg_geracaorestrita!=0).sum()),'of',len(c))
g=pd.read_parquet('ger_usina_2026_11.parquet')
print('ger usina: distinct ceg (non -)',g.loc[g.ceg!='-','ceg'].nunique(),'by type'); print(g.loc[g.ceg!='-'].groupby('nom_tipousina').ceg.nunique().to_string())
"; sleep 1; curl -s -m 20 https://dadosabertos.aneel.gov.br/robots.txt | head -20
curl -s -m 30 -L "https://dadosabertos.aneel.gov.br/dataset/siga-sistema-de-informacoes-de-geracao-da-aneel" | grep -o -E 'href="[^"]+\.(csv|zip|json|pdf)"|Licen[^<]{0,80}|Creative Commons[^<]{0,60}' | sort -u | head -20
cd /tmp/s-catalog && curl -s -m 60 -D firms_hdr.txt -o firms_viirs_snpp_SA_7d.csv "https://firms.modaps.eosdis.nasa.gov/data/active_fire/suomi-npp-viirs-c2/csv/SUOMI_VIIRS_C2_South_America_7d.csv"; head -12 firms_hdr.txt; wc -l firms_viirs_snpp_SA_7d.csv; head -2 firms_viirs_snpp_SA_7d.csv
curl -s -m 30 -L "https://opensky-network.org/about/terms-of-use" | python3 -c "
import sys,re,html
t=re.sub(r'<[^>]+>',' ',sys.stdin.read()); t=html.unescape(re.sub(r'\s+',' ',t))
for kw in ['non-commercial','commercial','research','personal','Data may','licen']:
    for m in re.finditer(kw,t,flags=re.I):
        print('...',t[max(0,m.start()-200):m.end()+250]); break
" | head -40
sleep 10; curl -s -m 30 -I "https://dadosabertos.aneel.gov.br/dataset/6d90b77c-c5f5-4d81-bdec-7bc619494bb9/resource/11ec447d-698d-4ab8-977f-b424d5deee6a/download/siga-empreendimentos-geracao.csv" | grep -i -E "HTTP|content-length|last-modified"
cd /tmp/s-catalog && cut -d, -f6 firms_viirs_snpp_SA_7d.csv | sort | uniq -c; awk -F, 'NR>1 && $1<5.5 && $1>-34 && $2>-74 && $2<-34' firms_viirs_snpp_SA_7d.csv | wc -l
curl -s -m 30 -o /tmp/s-catalog/osky_terms.html -w "%{http_code} %{size_download}\n" "https://opensky-network.org/about/terms-of-use"; grep -o -i -E "just a moment|cloudflare|captcha" /tmp/s-catalog/osky_terms.html | sort | uniq -c; sleep 5; curl -s -m 30 "https://openskynetwork.github.io/opensky-api/" | python3 -c "
import sys,re,html
t=re.sub(r'<[^>]+>',' ',sys.stdin.read()); t=html.unescape(re.sub(r'\s+',' ',t))
for kw in ['non-commercial','commercial','research purposes','Limitations','4000','400 ','credits','OAuth2','anonymous']:
    m=re.search(kw,t,flags=re.I)
    if m: print('['+kw+']',t[max(0,m.start()-200):m.end()+300]); print()
" | head -60
cd /tmp/s-catalog && sleep 2 && curl -s -m 120 -o siga.csv "https://dadosabertos.aneel.gov.br/dataset/6d90b77c-c5f5-4d81-bdec-7bc619494bb9/resource/11ec447d-698d-4ab8-977f-b424d5deee6a/download/siga-empreendimentos-geracao.csv"; file siga.csv; head -2 siga.csv | iconv -f latin1 -t utf-8 2>/dev/null | cut -c1-1200
cd /tmp/s-catalog && uv run --quiet --no-project --with pandas python -c "
import pandas as pd, re
d=pd.read_csv('siga.csv',sep=';',dtype=str)
print('rows',len(d)); print(d.DscFaseUsina.value_counts().to_string())
op=d[d.DscFaseUsina.str.contains('Opera',na=False)]
op=op[op.SigTipoGeracao.isin(['UHE','PCH','CGH','EOL','UFV','UTE','UTN'])]
print('in operation, utility types', len(op), op.SigTipoGeracao.value_counts().to_dict())
print('with coords', op.NumCoordNEmpreendimento.notna().sum())
groups={'AXIA/ELETROBRAS':r'ELETROBRAS|FURNAS|CHESF|ELETRONORTE|ELETROSUL|AXIA','EGIE/ENGIE':r'ENGIE','CMIG/CEMIG':r'CEMIG','CPLE/COPEL':r'COPEL','CPFE/CPFL':r'CPFL','AURE/AUREN-AES-CESP':r'AUREN|AES |AES-|CESP|VOTORANTIM ENERGIA|VENTOS DO ARARIPE|TUCANO','ENEV/ENEVA':r'ENEVA|PARNA[IÍ]BA','ENBR/EDP':r'EDP ','ENGI/ENERGISA':r'ENERGISA','NEOE/NEOENERGIA':r'NEOENERGIA|ELEKTRO|COELBA|TERMOPERNAMBUCO','ALUP/ALUPAR':r'ALUPAR','PETR/PETROBRAS':r'PETROBRAS|PETR[OÓ]LEO BRASILEIRO','GGBR/GERDAU':r'GERDAU','USIM/USIMINAS':r'USIMINAS','CSNA/CSN':r'SIDER[UÚ]RGICA NACIONAL','VALE':r'^VALE |VALE S\.?A|\bVALE\b','SUZB/SUZANO':r'SUZANO','KLBN/KLABIN':r'KLABIN','BRKM/BRASKEM':r'BRASKEM','RAIZ/RAIZEN':r'RA[IÍ]ZEN','SMTO/SAO MARTINHO':r'S[AÃ]O MARTINHO','JALL/JALLES':r'JALLES','CBAV/CBA':r'COMPANHIA BRASILEIRA DE ALUM'}
own=op.DscPropriRegimePariticipacao.fillna('').str.upper()
rows=[]
for k,p in groups.items():
    m=own.str.contains(p,regex=True)
    rows.append((k,int(m.sum()),op[m].SigTipoGeracao.value_counts().to_dict()))
for r in rows: print(r)
anym=pd.Series(False,index=op.index)
for p in groups.values(): anym|=own.str.contains(p,regex=True)
print('plants matched to any listed group',int(anym.sum()),'of',len(op))
"
cd /tmp/s-catalog && uv run --quiet --no-project --with pandas --with pyarrow python -c "
import pandas as pd, re
d=pd.read_csv('siga.csv',sep=';',dtype=str)
d['core']=d.CodCEG.str.extract(r'\.(\d{6})-')[0]
own=d.set_index('core').DscPropriRegimePariticipacao.fillna('').str.upper()
own=own[~own.index.duplicated()]
pat=r'ELETROBRAS|FURNAS|CHESF|ELETRONORTE|ELETROSUL|AXIA|ENGIE|CEMIG|COPEL|CPFL|AUREN|AES |CESP|VOTORANTIM ENERGIA|ENEVA|NEOENERGIA|PETROBRAS|VALE S|ALUPAR|EDP |EQUATORIAL|SERENA|OMEGA|CASA DOS VENTOS|STATKRAFT'
c=pd.read_parquet('coff_eol_2026_11.parquet')
cc=pd.Series(c.ceg.unique()); core=cc.str.extract(r'\.(\d{6})-')[0]
o=core.map(own)
print('coff plants',len(cc),'mapped to SIGA',int(o.notna().sum()),'owner matches listed/other pattern',int(o.fillna('').str.contains(pat).sum()))
m=o.fillna('').str.extract('('+pat+')')[0].value_counts(); print(m.to_string())
g=pd.read_parquet('ger_usina_2026_11.parquet'); gu=g.loc[g.ceg!='-',['ceg','nom_tipousina']].drop_duplicates('ceg')
gcore=gu.ceg.str.extract(r'\.(\d{6})-')[0]; go=gcore.map(own).fillna('')
lp=r'PETROBRAS|GERDAU|USIMINAS|SIDER[UÚ]RGICA NACIONAL|VALE S|SUZANO|KLABIN|BRASKEM|RA[IÍ]ZEN|ENEVA'
print('dispatch plants',len(gu),'mapped',int((go!='').sum()),'industrial or ENEV owner',int(go.str.contains(lp).sum()))
print(gu[go.str.contains(lp).values].nom_tipousina.value_counts().to_string())
"
cd /tmp/s-catalog && uv run --quiet --no-project --with pandas --with pyarrow python -c "
import pandas as pd
d=pd.read_csv('siga.csv',sep=';',dtype=str); d['core']=d.CodCEG.str.extract(r'\.(\d{6})-')[0]
own=d.drop_duplicates('core').set_index('core').DscPropriRegimePariticipacao.fillna('')
c=pd.read_parquet('coff_eol_2026_11.parquet'); core=pd.Series(c.ceg.unique()).str.extract(r'\.(\d{6})-')[0]
o=core.map(own)
print(o.str.replace(r'^\d+% para ','',regex=True).str.slice(0,60).value_counts().head(12).to_string())
print('distinct owner strings',o.nunique())
"
cd /tmp/s-catalog && curl -s -m 60 -D firms_j1_hdr.txt -o firms_j1_SA_7d.csv "https://firms.modaps.eosdis.nasa.gov/data/active_fire/noaa-20-viirs-c2/csv/J1_VIIRS_C2_South_America_7d.csv"; grep -i -E "^HTTP|last-modified|content-length" firms_j1_hdr.txt; wc -l firms_j1_SA_7d.csv; cut -d, -f6 firms_j1_SA_7d.csv | sort | uniq -c | head; sleep 5; curl -s -m 30 "https://firms.modaps.eosdis.nasa.gov/api/map_key/" | python3 -c "
import sys,re,html
t=re.sub(r'<[^>]+>',' ',sys.stdin.read()); t=html.unescape(re.sub(r'\s+',' ',t))
for kw in ['MAP_KEY','transaction','5000','limit']:
    m=re.search(kw,t)
    if m: print('['+kw+']',t[max(0,m.start()-150):m.end()+250]); print()
" | head -20
cd /tmp/s-catalog && uv run --quiet --no-project --with pandas --with numpy python -c "
import pandas as pd, numpy as np
d=pd.read_csv('siga.csv',sep=';',dtype=str)
d=d[d.DscFaseUsina.str.contains('Opera',na=False)&(d.SigTipoGeracao=='UTE')]
own=d.DscPropriRegimePariticipacao.fillna('').str.upper()
grp={'PETR':'PETROBRAS|PETR[OÓ]LEO BRASILEIRO','USIM':'USIMINAS','CSNA':'SIDER[UÚ]RGICA NACIONAL','GGBR':'GERDAU','BRKM':'BRASKEM','SUZB':'SUZANO','KLBN':'KLABIN','VALE':'VALE S'}
f=pd.read_csv('firms_j1_SA_7d.csv')
fl=np.radians(f.latitude.values); fo=np.radians(f.longitude.values)
out=[]
for g,p in grp.items():
    s=d[own.str.contains(p,regex=True)]
    for _,r in s.iterrows():
        la=float(r.NumCoordNEmpreendimento.replace(',','.')); lo=float(r.NumCoordEEmpreendimento.replace(',','.'))
        dl=np.radians(la); dist=6371*np.arccos(np.clip(np.sin(dl)*np.sin(fl)+np.cos(dl)*np.cos(fl)*np.cos(fo-np.radians(lo)),-1,1))
        out.append((g,r.NomEmpreendimento[:30],r.DscFonteCombustivel[:22],int((dist<1).sum()),int((dist<2).sum()),int((dist<5).sum())))
o=pd.DataFrame(out,columns=['grp','plant','fuel','n<1km','n<2km','n<5km'])
print(o.to_string())
print('plants',len(o),'with >=1 detection <1km',int((o['n<1km']>0).sum()),'<2km',int((o['n<2km']>0).sum()))
"
curl -s -m 30 -o /tmp/s-catalog/sicar_dl.html -w "%{http_code} %{size_download} %{url_effective}\n" -L "https://consultapublica.car.gov.br/publico/estados/downloads"; grep -o -i -E "captcha[^\"]{0,60}|recaptcha|hcaptcha|Just a moment" /tmp/s-catalog/sicar_dl.html | sort | uniq -c | head; grep -o -i -E "shapefile[^<]{0,80}|AREA_IMOVEL[^<]{0,40}" /tmp/s-catalog/sicar_dl.html | head -5; sleep 5; curl -s -m 20 https://consultapublica.car.gov.br/robots.txt | head
curl -s -m 30 -L "https://consultapublica.car.gov.br/publico/imoveis/index" -o /tmp/s-catalog/sicar_idx.html -w "%{http_code} %{size_download}\n"; grep -o -i -E "href=\"[^\"]*download[^\"]*\"|captcha|recaptcha" /tmp/s-catalog/sicar_idx.html | sort | uniq -c | head
cd /tmp/s-catalog && curl -s -m 60 "https://earth-search.aws.element84.com/v1/search" -H 'Content-Type: application/json' -d '{"collections":["sentinel-2-l2a"],"bbox":[-45.9,-12.3,-45.6,-12.0],"datetime":"2025-11-01T00:00:00Z/2026-03-31T23:59:59Z","limit":200,"fields":{"include":["properties.eo:cloud_cover","properties.datetime","properties.s2:mgrs_tile"],"exclude":["assets","links","geometry"]}}' -o s2_stac.json; python3 -c "
import json; d=json.load(open('/tmp/s-catalog/s2_stac.json')); f=d.get('features',[])
cc=[x['properties']['eo:cloud_cover'] for x in f]
print('items',len(f),'numberMatched',d.get('numberMatched'))
print('cc<20',sum(c<20 for c in cc),'cc<50',sum(c<50 for c in cc))
dates=sorted({x['properties']['datetime'][:10] for x in f}); print('distinct dates',len(dates), dates[:2], dates[-2:])
clear=sorted({x['properties']['datetime'][:7] for x in f if x['properties']['eo:cloud_cover']<20})
import collections; print('months with a <20% scene', collections.Counter(x['properties']['datetime'][:7] for x in f if x['properties']['eo:cloud_cover']<20))
"
gh api "search/repositories?q=globe_history+user:adsblol" --jq '.items[] | [.full_name, .license.spdx_id, .updated_at] | @tsv' 2>&1 | head; sleep 5; gh api repos/adsblol/globe_history_2025/releases --jq '.[0:3][] | [.tag_name, .published_at, (.assets|length)] | @tsv' 2>&1 | head -5
for u in "https://portal.inmet.gov.br/robots.txt" "https://portal.inmet.gov.br/uploads/dadoshistoricos/2026.zip"; do echo "## $u"; curl -s -m 30 -I "$u" | grep -i -E "^HTTP|last-modified|content-length"; sleep 5; done; curl -s -m 20 https://portal.inmet.gov.br/robots.txt | head -8
curl -s -m 40 -o /dev/null -w "%{http_code} %{size_download} %{errormsg}\n" "https://portal.inmet.gov.br/robots.txt"; sleep 5; curl -s -m 40 -r 0-100 -D - -o /dev/null "https://portal.inmet.gov.br/uploads/dadoshistoricos/2026.zip" -w "%{http_code} %{errormsg}\n" | grep -i -E "^HTTP|last-modified|content-range|^[0-9]{3}"; sleep 5; curl -s -m 40 -o /dev/null -w "apitempo %{http_code} %{errormsg}\n" "https://apitempo.inmet.gov.br/"
for u in "https://www.portodesantos.com.br/robots.txt" "https://www.appaweb.appa.pr.gov.br/robots.txt" "https://www.portodoitaqui.com/robots.txt"; do echo "## $u"; curl -s -m 30 -L -w "\n[%{http_code} %{size_download}]\n" "$u" | head -12; sleep 5; done
curl -s -m 40 -o /dev/null -w "DNIT PNCT %{http_code} %{url_effective} %{errormsg}\n" -L "https://servicos.dnit.gov.br/dadospnct/"; sleep 5; curl -s -m 40 -L "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/vendas-de-derivados-de-petroleo-e-biocombustiveis" -o /tmp/s-catalog/anp_vendas.html -w "ANP %{http_code} %{size_download}\n"; grep -o -E 'href="[^"]+\.(csv|zip)"' /tmp/s-catalog/anp_vendas.html | head -8; grep -o -i -E "distribuidor[^<]{0,80}" /tmp/s-catalog/anp_vendas.html | sort -u | head -8
grep -o -E 'href="[^"]*(distribuid|produtor)[^"]*"' /tmp/s-catalog/anp_vendas.html | sort -u | head -12; curl -s -m 30 "https://www.portodoitaqui.com/robots.txt" | grep -v "^#" | grep -v "^$" | head -15; sleep 5; curl -s -m 40 -o /dev/null -w "santos home %{http_code} %{errormsg}\n" -L "https://www.portodesantos.com.br/"
curl -s -m 40 -L "https://www.appaweb.appa.pr.gov.br/appaweb/pesquisa.aspx?WCI=relLineUpRetroativo" -o /tmp/s-catalog/appa_lineup.html -w "%{http_code} %{size_download}\n"; python3 -c "
import re,html
t=open('/tmp/s-catalog/appa_lineup.html',encoding='latin1').read()
print('captcha' in t.lower(), 'recaptcha' in t.lower())
s=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t)))
print(s[:900])
"
python3 -c "
import re,html,collections
t=open('/tmp/s-catalog/appa_lineup.html',encoding='utf-8',errors='replace').read()
s=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t))).upper()
for k in ['KLABIN','RUMO','SUZANO','CSN','VALE ','PETROBRAS','RAIZEN','RAÍZEN','SLC','JBS','BRF','MINERVA','VIBRA','ULTRA','BUNGE','CARGILL','COAMO','CATTALINI','TCP','FERTILIZ','SOJA','FARELO','ACUCAR','AÇÚCAR','CELULOSE']:
    print(k, s.count(k), end=' | ')
print(); print('rows (IMO 7-digit)', len(re.findall(r'\b9\d{6}\b',s)))
"; sleep 1; curl -s -m 30 -L "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-abertos-distribuidores-de-combustiveis-liquidos" | grep -o -E 'href="[^"]+\.(csv|zip|xlsx)"' | head -8
curl -s -m 30 -L "https://www.portodoitaqui.com/robots.txt" | grep -v "^#" | grep -v "^$" | head -15
curl -s -m 30 "https://openskynetwork.github.io/opensky-api/rest.html" | python3 -c "
import sys,re,html
t=re.sub(r'<[^>]+>',' ',sys.stdin.read()); t=html.unescape(re.sub(r'\s+',' ',t))
for kw in ['Limitations for anonymous','Limitations for OpenSky users','Flights by Aircraft','credits']:
    m=re.search(kw,t)
    if m: print('['+kw+']',t[m.start():m.end()+600]); print()
" | head -40
curl -s -m 60 -G "https://catalogue.dataspace.copernicus.eu/odata/v1/Products" --data-urlencode "\$filter=Collection/Name eq 'SENTINEL-5P' and contains(Name,'L2__NO2___') and contains(Name,'OFFL')" --data-urlencode "\$orderby=PublicationDate desc" --data-urlencode "\$top=3" | python3 -c "
import sys,json; d=json.load(sys.stdin)
for p in d.get('value',[]): print(p['Name'][:70], 'sensing_end', p['ContentDate']['End'], 'published', p['PublicationDate'])
"; sleep 5; curl -s -m 60 -G "https://catalogue.dataspace.copernicus.eu/odata/v1/Products" --data-urlencode "\$filter=Collection/Name eq 'SENTINEL-5P' and contains(Name,'L2__NO2___') and contains(Name,'NRTI')" --data-urlencode "\$orderby=PublicationDate desc" --data-urlencode "\$top=2" | python3 -c "
import sys,json; d=json.load(sys.stdin)
for p in d.get('value',[]): print(p['Name'][:70], 'sensing_end', p['ContentDate']['End'], 'published', p['PublicationDate'])
"
curl -s -m 40 "https://web.archive.org/cdx/search/cdx?url=opensky-network.org/about/terms-of-use&output=json&limit=-3&filter=statuscode:200" ; sleep 6; curl -s -m 40 "https://web.archive.org/cdx/search/cdx?url=appaweb.appa.pr.gov.br/appaweb/pesquisa.aspx*&output=json&limit=5&filter=statuscode:200&collapse=timestamp:6" | head -c 1200; echo; sleep 6; curl -s -m 40 "https://web.archive.org/cdx/search/cdx?url=appaweb.appa.pr.gov.br/appaweb/pesquisa.aspx*&showNumPages=true"
curl -s -m 40 -L "https://servicos.dnit.gov.br/dadospnct/" | python3 -c "
import sys,re,html
t=sys.stdin.read(); s=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t)))
print(s[:700]); print(re.findall(r'href=\"([^\"]+)\"',t)[:25])
"; sleep 5; curl -s -m 30 -o /dev/null -w "ANA SAR %{http_code} %{url_effective} %{errormsg}\n" -L "https://www.ana.gov.br/sar/"
sleep 5; curl -s -m 60 "https://web.archive.org/web/20261014084223id_/https://opensky-network.org/about/terms-of-use" | python3 -c "
import sys,re,html
t=sys.stdin.read(); s=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t)))
print(len(s))
for kw in ['non-commercial','commercial','research','personal','license','Licen']:
    for m in list(re.finditer(kw,s,flags=re.I))[:2]:
        print('['+kw+']',s[max(0,m.start()-250):m.end()+300]); print()
" | head -40
curl -s -m 30 https://dados.ons.org.br/robots.txt | head -8; sleep 5; curl -s -m 40 -L "https://dados.ons.org.br/dataset/restricao_coff_eolica_detail" | grep -o -i -E "licen[^<]{0,100}|Creative Commons[^<]{0,60}|CC-BY[^<]{0,30}|cc-by[^\"]{0,30}" | sort -u | head -6
cd /Users/drapala/projects/personal/metaxon/wiki/concepts/ && for f in carbon-credit-mrv-verra-gold-standard-icvcm-dmrv.md esg-reporting-csrd-gri-sasb-issb-tcfd-sbti.md osint-methodology-bellingcat-tracelabs-maltego.md; do echo "## $f"; grep -n -E "^[a-z_]*status:|^  *status:|quarantine" $f | head -4; done; /bin/ls | grep -i -E "alpha|quant|event|factor|price|market|anomal|stat-arb|earnings|nowcast"
cd /Users/drapala/projects/personal/keranos && grep -r -i -l -E "sicar|car\.gov\.br|firms\.modaps|ons-aws-prod-opendata|sentinel-5p|tropomi|opensky|adsb\.lol" --include=*.md --include=*.py --include=*.yaml --include=*.json . 2>/dev/null | grep -v node_modules | head -15
cd /Users/drapala/projects/personal/keranos && rg -i -l -g '*.md' -g '*.py' -g '*.yaml' -g '*.json' -e 'sicar' -e 'car\.gov\.br' -e 'firms\.modaps' -e 'ons-aws-prod-opendata' -e 'tropomi' -e 'opensky' -e 'adsb\.lol' . 2>/dev/null | head -15; echo "control:"; rg -l -g '*.md' 'blocked-sources' docs | head -2
cd /Users/drapala/projects/personal/keranos && rg -i -l --no-ignore -g '!**/node_modules/**' -g '*.md' -g '*.py' -e 'sicar' -e 'firms\.modaps' -e 'ons-aws-prod-opendata' -e 'tropomi' -e 'opensky' -e 'adsb\.lol' -e 'COTAHIST' . 2>/dev/null | head -20
cd /Users/drapala/projects/personal/keranos && rg -n -i -e 'sicar' -e 'tropomi' -e 'opensky' -e 'firms' -e 'ons-aws' docs/sayari-br-source-map-2026-11-02.md | cut -c1-300 | head -8
curl -s -m 40 -r 0-1500 -D /tmp/s-catalog/anp_hdr.txt "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/vdpb/vendas-por-produtor/vendas-oleo-diesel-produtores-m3-2025-2026.csv" | iconv -f latin1 -t utf-8 | head -6; grep -i -E "^HTTP|last-modified|content-range" /tmp/s-catalog/anp_hdr.txt
curl -s -m 30 "https://ons-aws-prod-opendata.s3.amazonaws.com/?list-type=2&prefix=dataset/precipitacao_estacao_di/" | python3 -c "
import sys,re
x=sys.stdin.read()
ks=re.findall(r'<Key>(.*?)</Key><LastModified>(.*?)</LastModified>',x)
ks=[k for k in ks if k[0].endswith(('.csv','.parquet'))]
print('files',len(ks)); [print(k) for k in ks[:2]+ks[-2:]]
"
curl -s -m 60 "https://earth-search.aws.element84.com/v1/search" -H 'Content-Type: application/json' -d '{"collections":["sentinel-2-l2a"],"bbox":[-45.9,-12.3,-45.6,-12.0],"datetime":"2026-10-20T00:00:00Z/2026-11-09T23:59:59Z","limit":3,"sortby":[{"field":"properties.datetime","direction":"desc"}],"fields":{"include":["properties.datetime","properties.created","properties.s2:processing_baseline"],"exclude":["assets","links","geometry"]}}' | python3 -c "
import sys,json; d=json.load(sys.stdin)
for f in d.get('features',[]): print(f['id'], f['properties'])
"; sleep 5; curl -s -m 30 "https://ons-aws-prod-opendata.s3.amazonaws.com/?list-type=2&prefix=dataset/ear_reservatorio_di/" | python3 -c "
import sys,re
ks=[k for k in re.findall(r'<Key>(.*?)</Key><LastModified>(.*?)</LastModified>',sys.stdin.read()) if k[0].endswith('.parquet')]
print('ear_reservatorio_di parquet',len(ks)); [print(k) for k in ks[:1]+ks[-2:]]
"
```

Other tool calls:
- WebFetch `https://opensky-network.org/about/terms-of-use`: HTTP 403.
- WebFetch `https://sentiwiki.copernicus.eu/web/s5p-mission`: "Spatial sampling: 7x7 km2", with no change date.
- WebSearch "TROPOMI spatial resolution 5.5 km x 3.5 km 6 August 2019 along-track change": sources are [tropomi.eu AER_LH](https://www.tropomi.eu/data-products/aerosol-layer-height), [NASA GES DISC NO2 HiR](https://catalog.data.gov/dataset/sentinel-5p-tropomi-tropospheric-no2-1-orbit-l2-5-5km-x-3-5km-v2-s5p_l2__no2____hir) and [Sentinel Online L1B](https://sentinels.copernicus.eu/data-products/-/asset_publisher/fp37fc19FN8F/content/tropomi-level-1b-radiances).
- WebFetch `https://dataspace.copernicus.eu/terms-and-conditions`: "free, full and open basis", and registration is required.
- WebSearch "Embraer third quarter 2026 deliveries...": [Embraer media center](https://www.embraer.com/media-center/en?mediatype=NEWS&detail=32874) and [6-K via stocktitan](https://www.stocktitan.net/sec-filings/EMBJ/6-k-embraer-s-a-current-report-foreign-issuer-b310f0e4bce7.html). The release is dated 2026-10-02 and reports 66 aircraft.

Caveats on the counts:
- The SIGA owner matching is a regex on a free-text owner field, so it is approximate. Two VALE rows are false matches (Alcoolvale, Enervale).
- A5 ownership is at the SPE level, so the parent-name count is a lower bound.
- I did not find prior keranos code for any S source. The positive control `COTAHIST` matched, so the search tool worked.

## 5. metaxon coverage

- I searched 353 concept files in `~/projects/personal/metaxon/wiki/concepts/` for satellite, remote sensing, Sentinel-N, NDVI, TROPOMI, FIRMS, ADS-B, alternative data, nowcast, VIIRS, geospatial and Kayrros. The positive-control grep matched.
- The first broad grep, with bare "sentinel", matched unrelated "sentinel value" files, so I discarded it.
- 3 files matched, all tangential:
  - `carbon-credit-mrv-verra-gold-standard-icvcm-dmrv.md` (satellite MRV for forest cover)
  - `esg-reporting-csrd-gri-sasb-issb-tcfd-sbti.md` (satellite plus IoT data fusion)
  - `osint-methodology-bellingcat-tracelabs-maltego.md` (Sentinel-2 geolocation)
- None of the three has a `status:` line. Each has `quarantine: false` and `freshness_status: current`.
- No concept covers satellite or alternative-data alpha, nowcasting from physical data, or event studies around results dates. Coverage for family S is effectively none.