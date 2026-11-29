# Debenture price and yield sources: vetting facts (2026-11-28)

Purpose: decide which open source can feed the hypothesis "solvency signals (interest coverage = EBIT / financial
expense, federal tax debt in PGFN) predict debenture spread changes or returns".

Scope of this pass: terms pages, robots.txt, documentation, dataset pages, and a few single-request samples. No bulk
download, no loop over URLs, no B3 host, no Yahoo. A fact marked UNVERIFIED was not confirmed by a page or a sample.
All dates are 2026-11-28 unless stated.

## 0. Summary

1. Only one free source gives a long daily price history per debenture: debentures.com.br (SND database). It gives
   trade prices since 1992 and the par-curve PU since each debenture's registration. It has no terms page and no
   robots.txt. Its owner, ANBIMA, bans automated collection on its own portal and subdomains, and debentures.com.br
   is a separate domain. This is the main terms question for the operator.
2. ANBIMA indicative rates (taxa indicativa, PU, duration, Z-spread) are free only for the last 5 business days.
   The full history is for ANBIMA members or the paid ANBIMA Feed (R$ 1.144,16 per month, internal use). ANBIMA
   terms ban automated tools "para qualquer uso seja em proveito próprio ou de terceiros", so personal use is not
   an exception.
3. CVM open data gives the issuer link (CNPJ_Emissor) and issuance terms from 2022 (oferta_distribuicao) and 2023
   (RCVM 160), under ODbL. It has no prices.
4. Tesouro Direto (ODbL, daily since 2002) and BCB SGS give a risk-free curve. They are noted only.

## 1. ANBIMA indicative rates (anbima.com.br, data.anbima.com.br)

### 1.1 What is measured

- Indicative rate, buy rate, sell rate, and PU for debentures in the secondary market, for DI, IGP-M and IPCA
  assets. Evidence: https://www.anbima.com.br/pt_br/informar/precos-e-indices/precos/taxas-debentures.htm (page text,
  summarized by fetch: "Buy, sell, and indicative rates. Unit prices (PU)... DI, IGP-M, and IPCA").
- Per-ticker page columns (from a search-result snippet of https://data.anbima.com.br/debentures/VLIM17/precos, not
  rendered by my fetch because the page is a JavaScript app): minimum and maximum of the indicative range, buy rate,
  sell rate, indicative rate, standard deviation, duration, % of PU Par, PU Indicativo, % REUNE, reference NTN-B.
  The snippet showed VLIM17 indicative rate 8.2388% on 26/11/2026, PU Indicativo R$ 993.843839. UNVERIFIED by a
  rendered page.
- Z-spread, PU PAR and VNA for DI and IPCA debentures, published on ANBIMA Data since 2025-10-22. Evidence:
  https://www.anbima.com.br/pt_br/noticias/spread-do-mercado-secundario-de-debentures-agora-e-divulgado-no-anbima-data.htm
  (fetch summary: "histórico limitado aos últimos cinco dias úteis").
- The indicative rate is a quote poll of 27 price-forming institutions, blended with REUNE trades. Evidence: the
  taxas-debentures page lists 27 institutions. The REUNE weights (35%, 10%, 5% for the last three trade days) come
  from a search-result snippet of the per-ticker page. UNVERIFIED by a rendered page.

### 1.2 Granularity, history, lag

- Daily. The Feed API "Daily" disclosure is "from 8:00 p.m. (Brasilia time)". Evidence:
  https://developers.anbima.com.br/en/documentacao/precos-indices/apis-de-precos/debentures/
- Free history: "O histórico gratuito está disponível para os últimos cinco dias úteis" (taxas-debentures page).
  The legacy form says "Podem ser consultados os valores referentes aos últimos 5 dias úteis"
  (https://www.anbima.com.br/informacoes/merc-sec-debentures/default.asp). File names: `dYYmmmDD.xls`, `dbYYMMDD.txt`.
- Member history: "histórico desde 2005" in the members-only site (news of 2015-03-25,
  https://www.anbima.com.br/pt_br/noticias/associados-podem-consultar-historico-das-taxas-indicativas-de-titulos-publicos-e-de-debentures.htm).
- Z-spread history: the article fetch says September 2024 for Feed members. A search summary said September 2025.
  The start date is UNVERIFIED (two readings disagree).
- A search result shows the URL `data.anbima.com.br/debentures/IRJS14/precos?page=45&size=20`. This suggests the
  per-ticker page paginates a longer history than 5 days in the browser. UNVERIFIED. I did not render it.
- Publication lag: same evening (20:00 Brasília) for the Feed. For the free page, UNVERIFIED.

### 1.3 Identifier

- Debenture code (`codigo_ativo`) and issuer name (`emissor`) in the Feed API (developers page). ISIN and issuer
  CNPJ in the indicative-rate output: UNVERIFIED. The link to CNPJ can come from debentures.com.br or CVM (sections 2
  and 3).

### 1.4 Terms (quoted)

ANBIMA terms of use, https://www.anbima.com.br/pt_br/termos-de-uso.htm, "Atualizado em 1 de julho de 2026". They
apply to "www.anbima.com.br e seus subdomínios", so they cover data.anbima.com.br.

- Clause 2.4: "Neste portal ou aplicativo é terminantemente proibida a utilização de aplicativos spider ou de
  mineração de dados, de qualquer tipo ou espécie, além de outro aqui não tipificado, mas que atue de modo
  automatizado."
- The ANBIMA Data app shows the longer form of the same clause (text from the site bundle `_app-341586fa2e6bda52.js`):
  "Neste portal ou aplicativo é terminantemente proibida a utilização de aplicativos spider ou de mineração de
  dados, de qualquer tipo ou espécie, além de outro aqui não tipificado, mas que atue de modo automatizado, seja
  para realizar operações massificadas, para qualquer uso seja em proveito próprio ou de terceiros e para
  quaisquer outras finalidades, ficando sujeito quem o fizer à legislação brasileira, podendo responder nas esferas
  civis e criminais, além de ser obrigado a reparar os danos que causar."
- Clause 8.3 (manual reuse is allowed): "É permitido o uso dos conteúdos públicos das telas do portal ou aplicativo,
  incluindo, mas não se limitando, a reprodução, a distribuição, o compartilhamento e a divulgação, total ou
  parcial, de textos, figuras, gráficos, imagens, desenhos e outros elementos que o compõem, desde que não haja
  qualquer tipo de alteração em seus dados e conteúdos e que os direitos autorias sejam respeitados com o crédito
  ao autor e/ou fonte nas divulgações."
- data.anbima.com.br/robots.txt disallows `/debentures-service/`, `/documentos-service/`, `/busca-service/`,
  `/debentures-consumer/`, `/workflow-service/`. www.anbima.com.br/robots.txt returns HTTP 404.

Reading: personal use does not lift the automated-access ban ("em proveito próprio"). A human can open the page or
download the 5-day file by hand, and clause 8.3 allows reuse with credit and no change to the data. A daily manual
download builds history only forward, one day at a time.

### 1.5 Paid and member products (out of scope, noted)

- ANBIMA Feed, End User plan: "R$ 1.144,16 monthly", "ideal for supplying your own database and writing internal
  reports. Sharing or distributing information is not permitted." Feed Partner: "R$ 13.729,98 monthly". "Free to
  our Members". Evidence: https://feed.anbima.com.br/en/
- Feed endpoint: `https://api.anbima.com.br/feed/precos-indices/v1/debentures/mercado-secundario`, optional
  `?data=YYYY-MM-DD`. The maximum lookback is not stated (developers page). OAuth client_id and client_secret.
- "Debêntures+" (Z-spread, PU Par, VNA) is for members only, per a search summary. UNVERIFIED on the page.

### 1.6 Coverage

- Number of debentures with a daily indicative rate: UNVERIFIED. The indicative set is a subset of the registered
  stock (the poll covers the assets ANBIMA selects). Listed-equity issuers in the set: UNVERIFIED.

## 2. debentures.com.br (SND database, run by ANBIMA staff)

### 2.1 Owner and status

- Home page notice (fetched 2026-11-28): "Em breve, este site será descontinuado. Para consultar informações sobre
  emissões e estoque de debêntures, migre para o ANBIMA Data, plataforma gratuita da Anbima que reúne dados dos
  mercados financeiro e de capitais." No shutdown date was found.
- 2008 change of administrator: "O SND passou 20 anos sendo administrado pela Andima e agora vai passar a ser
  administrado pela Cetip" and "o 'site' (endereço eletrônico) do SND (www.debentures.com.br) continuará sendo
  alimentado pelos técnicos da Andima." Evidence:
  https://memoria.ebc.com.br/agenciabrasil/noticia/2008-06-24/sistema-nacional-de-debentures-muda-de-administracao-depois-de-20-anos
  Cetip is now part of B3. The trades are B3 (Cetip) registrations that ANBIMA republishes. Whether B3 claims rights
  over this republication: UNVERIFIED.

### 2.2 What is measured (three databases)

1. Preços de Negociação (trades). Form text: "Saiba quais os preços mínimos, médios e máximos e as quantidades
   negociadas efetivamente registradas no SND." Columns from one sample query (VLIM17, 03/11/2026 to 27/11/2026):
   Data, Emissor, Ativo, ISIN, Qtd., Neg. (number of trades), Mínimo, Médio, Máximo, %PU da Curva. Example row:
   `26/11/2026 VLI MULT_ VLIM17 BRVLIMDBS099 8 2 997,127286 1.000,288880 1.003,450473 94,21`. Page note: "O
   percentual sobre o valor nominal é calculado com base no preço médio de negociação no mercado secundário e o PU
   histórico do dia". So %PU da Curva = average trade price / par-curve PU, a direct price-discount measure.
2. PU Histórico (par-curve PU). Form text: "Pesquise os Preços Unitários das debêntures, desde o seu registro no SND
   até a data atual, calculadas segundo o critério de precisão do SND." Columns from one sample (VLIM17): Data do PU,
   Ativo, Valor Nominal, Juros, Prêmio, Preço Unitário, Critério de Cálculo, Sit. Note: "Os valores refletem a nossa
   interpretação da escritura de emissão, não implicando em aceitação de compromisso legal ou financeiro." This is
   the contractual accrual value, not a market price.
3. Características (terms of each debenture). One sample (VLIM17) shows: ISIN BRVLIMDBS099, CVM registration
   "AUT/DEB/PRI/2025/368 em 15/05/2025", "Deb. Incent. (Lei 12.431): Sim", guarantee "Quirografária", issue
   15/05/2025, maturity 15/05/2035, quantity 750.000, "Tipo de Remuneração: IPCA", "Taxa de Juros/Spread: 7,0166",
   amortization schedule, agents. The "Classificações de Risco" field was empty for this asset.

Spread construction: no free page gives a market yield or spread directly. A yield needs the trade price plus the
cash-flow terms from Características, discounted against a risk-free curve (section 4). The %PU da Curva gives a
price-discount proxy without that model.

### 2.3 Granularity, history, lag

- Daily trade aggregates per debenture, only on days with trades. In the sample, VLIM17 (a large, liquid issue) had
  rows on 16 of the 18 business days queried. Thin trading in smaller issues: UNVERIFIED, but expected.
- Trade history start: form note "O ano de consulta tem que ser maior ou igual a 1992." Data gap note: "As
  estatísticas de negócio divulgada a partir do dia 17/2/2012 não incluem algumas das negociações registradas no
  ambiente de negociação eletrônica da Cetip."
- PU history: "desde o seu registro no SND".
- Lag: on Saturday 2026-11-28 the last trade row was 26/11/2026 (Thursday). No row for Friday 27/11, while the PU
  table already had 27/11. So the lag is at least 1 business day or 27/11 had no trades. Exact lag UNVERIFIED.

### 2.4 Identifier

- Debenture code (Ativo), ISIN, and issuer. The issuer selector on the trade form uses the CNPJ as the option value,
  for example `('08773135000100', ' 2W ECOBANK S.A.')`. So code to CNPJ mapping is in the form itself.

### 2.5 Terms

- No terms-of-use, copyright, or disclaimer link on the home page (I searched the fetched HTML for "termo",
  "direitos", "Copyright", "reprodu", "autoriza").
- https://www.debentures.com.br/robots.txt returns HTTP 404 (also recorded in the 2026-11 catalog, family D, D14).
- The ANBIMA terms name "www.anbima.com.br e seus subdomínios". debentures.com.br is not a subdomain of anbima.com.br.
  So clause 2.4 does not apply on its face. The site belongs to the same owner, and the ANBIMA intent is clear. This
  is a terms ambiguity, not a permission.

### 2.6 Format and collection effort

- HTML forms by POST (`precosdenegociacao_r.asp`, `puhistorico_r.asp`), no captcha, no login (the form HTML has no
  captcha element). Each result page links a tab-delimited export, for example
  `precosdenegociacao_e.asp?op_exc=False&emissor=&isin=&ativo=VLIM17&dt_ini=20261103&dt_fim=20261127` and
  `caracteristicas_e.asp?Ativo=VLIM17`. Page text: "Efetue o download dessas informações em formato 'texto
  delimitado por Tab'." I did not fetch an export file.
- Whether one query with blank asset and issuer returns all debentures for a date range: UNVERIFIED. If yes, the full
  trade history is a few hundred date-range requests. If no, it is one request per debenture (about 4,900).

### 2.7 Coverage

- Trade form selectors (registered assets, the default `op_exc=False`): 1,486 issuers (CNPJ), 4,880 asset codes,
  2,831 ISINs (each count includes one "Nenhuma Seleção" entry, so subtract 1). Excluded (matured or cancelled)
  assets are a separate list, not counted.
- Listed-equity issuers: of 20 listed CNPJs that I picked by hand, 15 are in the registered issuer list (Petrobras,
  Vale, Sabesp, Localiza, Rumo, Eletrobras as "AXIA ENERGIA S.A.", Taesa, Equatorial, Neoenergia, Grupo Casas Bahia,
  Azul, Simpar, Engie Brasil, Eneva, MRV). Not present: Copel and Cemig holdings, CPFL Energia, Iguatemi, Americanas.
  Copel and Cemig issue through subsidiaries (the home page lists "COPEL GERACAO E TRANSMISSAO S.A." and "COPEL
  DISTRIBUICAO S/A"). So the join needs a group map from subsidiary CNPJ to the listed parent. This is a hand-picked
  check, not a coverage rate.
- Prior repo evidence: only 35 of the 217 J9 listed roots ever filed a debenture-holder meeting call (DECISIONS-LOG
  D-026 onward, INDEX I1). The small and mid-cap universe with traded debentures is likely small. Exact overlap with
  the J9 universe: UNVERIFIED.

## 3. CVM open data (dados.cvm.gov.br)

### 3.1 Datasets

1. `oferta-distrib` (Ofertas Públicas de Distribuição), https://dados.cvm.gov.br/dataset/oferta-distrib
   - Files in `oferta_distribuicao.zip`: `oferta_distribuicao.csv` (offers from 2022-01-01) and
     `oferta_resolucao_160.csv` (RCVM 160 offers from 2023-01-02). Updated "diariamente". Zip size 5,787,013 bytes,
     Last-Modified Sat, 28 Nov 2026 05:16:21 GMT (HEAD only, not downloaded, above the 2 MB sample cap).
   - Fields (from `meta_oferta_distribuicao.zip`, 3,077 bytes, fetched): `oferta_distribuicao` has CNPJ_Emissor,
     Nome_Emissor, Tipo_Ativo, Serie, Emissao, Data_Emissao, Data_Vencimento, Juros, Atualizacao_Monetaria,
     Preco_Unitario, Quantidade_Total, Valor_Total, Oferta_Incentivo_Fiscal, Data_Registro_Oferta. RCVM 160 has
     CNPJ_Emissor, Valor_Mobiliario, Titulo_incentivado, Descricao_garantias, Avaliador_Risco, Data_Registro,
     Valor_Total_Registrado, Mercado_negociacao.
2. `distrpubl` (Ofertas Públicas), https://dados.cvm.gov.br/dataset/distrpubl: ODS files, "Distributions of CRIs,
   CRAs, Debentures (aggregated and individualized)", coverage "Since March 9, 2017", update "Monthly", last update
   2025-05-29. It looks stale.
3. FCA `valor_mobiliario` (in the company registration form): fields CNPJ_Companhia, Valor_Mobiliario,
   Codigo_Negociacao, Mercado, Data_Inicio_Negociacao, Data_Fim_Negociacao (from FCA META zip, 6,748 bytes, fetched).
   Whether debenture codes appear in Codigo_Negociacao: UNVERIFIED.
4. IPE (already used in I1): debenture-holder meetings and notices, dated by Data_Entrega.

### 3.2 Facts against the checklist

- Measured: issuance terms (coupon text in `Juros`, indexer, amount, dates). No secondary prices or yields.
- Granularity: one row per offer or series. Daily file refresh.
- Identifier: CNPJ_Emissor. The debenture code or ISIN in these files: UNVERIFIED (no ISIN field in the
  dictionaries above). The join to prices goes through CNPJ plus series and dates, or through debentures.com.br
  ("Registro CVM da Emissão" is on the Características page).
- History: 2022 (offers), 2023 (RCVM 160), 2017 to 2025 (distrpubl).
- Licence: "Licença Aberta para Bases de Dados (ODbL) do Open Data Commons" (dataset pages).
- robots.txt: `Crawl-delay: 10`, disallows `/dataset/rate/`, `/revision/`, `/dataset/*/history`, `/api/`.
- Coverage: all CVM-registered or exempt public offers, listed and unlisted issuers. Counts: UNVERIFIED (file not
  downloaded).

## 4. Risk-free curve (noted only)

- Tesouro Direto "Taxas dos Títulos Ofertados pelo Tesouro Direto",
  https://www.tesourotransparente.gov.br/ckan/dataset/taxas-dos-titulos-ofertados-pelo-tesouro-direto: "As taxas e
  preços dos títulos ofertados pelo Tesouro Direto refletem o mercado secundário de títulos públicos federais."
  CSV 14 MiB, daily, from January 2002, ODbL.
- BCB SGS (CDI series 12, Selic, IPCA) through the public SGS API. The dataset page URL I tried returned 404. Licence
  and range limits: UNVERIFIED in this pass.
- The ANBIMA zero curve (ETTJ) is under the ANBIMA terms in section 1.4.

## 5. Method notes and incidents

- Requests to ANBIMA hosts were single page reads for terms and descriptions. One request went over the 2 MB sample
  cap: the ANBIMA Data JavaScript bundle `_app-341586fa2e6bda52.js` was 2,367,423 bytes. I used it only to quote the
  automated-access clause.
- debentures.com.br: 8 requests (robots, home twice, Explore page, 2 form pages, 2 POST queries, 1 Características
  page), each one request, at least 6 s apart within a batch.
- CVM pace incident: four dataset-page reads (search page, robots.txt, oferta-distrib, distrpubl) went out in two
  parallel pairs, so some gaps were under the 10 s Crawl-Delay. Later CVM requests used sleeps of 11 s. One request
  to `meta_fca_cia_aberta.zip` returned 404 (wrong name). No `/api/` path was used.
- No B3 host and no Yahoo host was contacted.

## 6. Verdict

| source | usable for personal research | why |
|---|---|---|
| ANBIMA indicative rates, free (anbima.com.br, data.anbima.com.br) | no (for a backtest) | Only 5 business days free. Clause 2.4 bans automated tools for any use, "em proveito próprio" included. Manual daily download builds history only forward. |
| ANBIMA Feed / member site | no (paid, out of scope) | Member site history since 2005 (rates). Feed End User plan R$ 1.144,16 per month, internal use only. |
| debentures.com.br trades + PU histórico + Características | with conditions | Daily trade min/avg/max and %PU da Curva since 1992, par PU since registration, terms per debenture, CNPJ in the form. No terms page, no robots.txt, not an anbima.com.br subdomain, but ANBIMA owns it and bans scraping on its portal. Site is marked for shutdown. Trades are B3 (Cetip) registrations. |
| CVM oferta-distrib / RCVM 160 / FCA | yes (issuer link and issuance terms only) | ODbL, daily, CNPJ_Emissor, coupon text. No prices. Crawl-delay 10, no /api/. |
| CVM distrpubl | yes, limited | ODbL, 2017 to 2025, monthly, last update 2025-05-29 (stale). |
| Tesouro Direto / BCB SGS | yes (noted only) | Risk-free curve. Tesouro ODbL daily since 2002. BCB licence UNVERIFIED. |
| Yahoo, B3 hosts | no | Excluded by the task rules (Yahoo ToS 2(d)(ix), B3 ban on automated collection). |

### Recommended source

debentures.com.br (SND database), trade prices plus PU Histórico plus Características, joined to CVM by CNPJ and to
the listed universe by a subsidiary-to-parent group map. It is the only free source with long daily price history,
and its %PU da Curva gives a price-discount measure that does not need a yield model.

### Open questions for the operator

1. Terms ambiguity: debentures.com.br has no terms and no robots.txt. Its owner ANBIMA bans automated collection on
   "www.anbima.com.br e seus subdomínios", and debentures.com.br is outside that text. Decide: (a) treat the ANBIMA
   clause as binding in spirit and ask ANBIMA in writing, (b) collect slowly under the literal reading, or (c) stop.
   An e-mail to ANBIMA (anbimafeed@anbima.com.br per a search summary, UNVERIFIED) closes the ambiguity.
2. Data rights: the trades are B3 (Cetip) registrations that ANBIMA republishes. Decide whether the B3 ban on
   automated collection reaches this republication. UNVERIFIED either way.
3. Shutdown risk: the site says it will be discontinued, with no date. If collection is approved, it is a one-time
   backfill that must start before the shutdown. ANBIMA Data does not offer the same free history.
4. Measure choice: %PU da Curva (no model, direct) or a model yield and spread over the Tesouro curve (needs the
   cash-flow terms of each debenture and a Lei 12.431 tax adjustment for incentivized issues). Pin this in the PREREG.
5. Thin trading: decide a minimum trade count per window, and how to treat no-trade days. The sample was a liquid
   issue, so the illiquidity rate is UNVERIFIED.
6. Universe size: the join to the listed universe needs a subsidiary-to-parent map. Measure the overlap with the J9
   roots before a PREREG, because the I1 evidence (35 of 217 roots with any debenture meeting) suggests a small sample.
