# Alternative-data signals: test queue (2026-11-04)

Goal: personal alpha in Brazilian stocks from public data that costs work to process. Each signal is a separate test with its own pre-registration, written before any join.

## Rules for every test

1. Write `PREREG-<id>.md` before you join the signal with the target.
2. Gate 1: the signal tracks the company's reported KPI (from CVM releases in `cvm-cache/ipe/`).
3. Gate 2: the signal predicts the stock return around the results date. Gate 2 needs prices, which is an operator decision (B3 COTAHIST manual download or another source).
4. Use only sources whose terms allow the use. Never solve or bypass a captcha, WAF or login (`keranos/docs/blocked-sources.md`).
5. If a test fails, do not tune it after you see the result. Move to the next test.

## Queue

| Id | Signal | What it measures | Companies | Source | Status |
|---|---|---|---|---|---|
| A1 | New SPEs linked by the partner graph | future launches | homebuilders (CYRE, CURY, DIRR, MRVE, EZTC, ...) | RFB snapshots in the lake + Base dos Dados `br_me_cnpj` | FAIL on the full universe: 15 companies, R1 0.265 (bar 0.30), R2 61% vs 55% persistence (a1/RESULTS-A1.md). Stopped. |
| A2 | Free-market electricity use per plant | industrial volume | ABEV, CSNA, FESA, GGBR, KLBN, SUZB, USIM | CCEE `parcela_carga_consumo` (third-party copy 2022-2024) | gate 1 PASS (pooled 18 firms rho 0.50); gate 2 FAIL on A2b (rho 0.00, 73 events), pooled 0.06 (122 events): no release-event alpha; A2c (drift after CCEE publication) WITHDRAWN after audit: the trade bought before the data was public; at real dates G1 fails (rho 0.082, p 0.027); the rest is firm-level co-movement (a2/RESULTS-A2c.md) |
| A3 | New and closed branch CNPJs | store openings and closures | RADL, ASAI, SMFT, VIVA, ARZZ, other chains | RFB snapshots in the lake | to pre-register |
| A4 | Crop status on the company's own farms | harvest progress, crop health (NDVI) | SLCE, AGRO, SMTO, RAIZ, JALL | CAR polygons with the owner CNPJ + Sentinel-2 (free) | to check: CAR download size, cloud cover |
| A5 | Wind and solar curtailment per plant | energy lost to grid limits | AURE, EGIE, AXIA, CPFE | ONS open data (per plant, hourly) | to check: dataset name and history |
| A6 | NO2 over the plant | activity of steel, cement and refining plants | GGBR, USIM, CSNA, PETR | Sentinel-5P TROPOMI (daily, free) | to check: pixel size against plant size |
| A7 | Thermal hot spots over the plant | blast furnace or flare on and off | steel mills, refineries | NASA FIRMS (free) | to check: detection rate at known plants |
| A8 | Beds and equipment per hospital | installed capacity | RDOR, HAPV, DASA | CNES (mirror in audit) | after the CNES mirror converges |
| A9 | Complaints per company | service quality before it reaches the news | telecom, airlines, retail, banks | consumidor.gov.br open data | to check: dataset, company id |
| A10 | Licensed base stations per operator | 5G investment pace | TIMS, VIVT | ANATEL | to check: dataset and history |
| A11 | Ferry flights of new aircraft out of the factory (ADS-B) | aircraft deliveries before the quarterly report | EMBJ | OpenSky Network | to check: OpenSky terms (non-commercial clause) |
| A12 | Ship line-ups and arrivals at export terminals | export volume (ore, pulp, sugar, grain, oil) | VALE, SUZB, RAIZ, PETR, PRIO | port authority and ship agency line-ups (free) | to check: which ports publish, terms |

## Joins across sources (added 2026-11-04, after the A2c audit)

Lesson from A2: one public series about volume is already in the price, because the market learns volume from other channels first. A join of two sources can add information only when three things are true:

1. The join is about a future event that moves cash flows (a liability, a sale of shares, a stop of a plant), not about a level the market already measures.
2. The market learns the event later (results, fato relevante, news).
3. The join costs work that few people do. The CNPJ partner graph (subsidiaries, holdings, SPEs) is the costly part, and keranos already has it.

Universe rule for these tests: all listed companies with daily volume above a floor, small and mid caps included. Analysts cover small caps less, so that is where a lag is more likely.

| Id | Join | Event the market learns later | Source | Status |
|---|---|---|---|---|
| B1 | Insider and controller trades (CVM art. 11 monthly forms) + partner graph, so that trades through family holdings count for the group | insiders buy before good news and sell before bad news | CVM IPE "Valores Mobiliários negociados e detidos" (about 6,200 consolidated forms per year, PDF, filed by day 10 of the next month); RFB partner graph | to pre-register first: data is in `cvm-cache/ipe`, studies outside Brazil find returns after insider buys |
| B2 | New tax debts, sanctions and environmental fines summed over all subsidiaries of a listed group | provisions and contingencies in the next ITR | PGFN mirror, CGU CEIS/CNEP mirror, IBAMA open data, RFB partner graph | to check: IBAMA dataset with CNPJ and dates |
| B3 | Year-over-year text change of the Formulário de Referência (risk factors, lawsuits, related parties) | the bad news that the changed text hints at | CVM FRE documents (CVM mirror) | to check: FRE text history 2019+ |
| B4 | Distress of a firm linked by the partner graph (judicial recovery, closed CNPJ) to a listed company | losses at the listed company (supplier, client, sister company) | municipal and state diaries mirror, RFB snapshots | to check: judicial recovery lists with CNPJ |

### Crosses of two measured series (C group)

Two series that are each in the price can give a third quantity that is not, for example energy per ton (a cost signal) from energy and tons. A cross is a candidate only when both checks pass:

1. The cross is a different quantity from its inputs (a ratio, a difference, a customer-to-supplier link), and it moves cash flows.
2. Every input is public before the market learns the target. Energy per ton fails this for most companies, because the tons come out with the results.

| Id | Cross | New quantity | Inputs public before results? | Status |
|---|---|---|---|---|
| C1 | CCEE energy of each plant x the product that plant makes | product mix (for example flat against long steel), so average price | yes: CCEE per plant; plant products from company documents | to check: plant-to-product map for GGBR, USIM, CSNA |
| C2 | CCEE energy of the customers (car plants, cement, packaging) x the supplier | demand of the supplier one month or more before its results | yes: both from CCEE | to check: customer sets per supplier from documents |
| C3 | CCEE energy x a production series published earlier (Vale and Petrobras production reports, RECV monthly, Aço Brasil national) | energy per unit, so unit cost | only for the companies with an earlier production series | to check: lead time of each production series |
| C4 | B1 insider buys x B2 new debts or fines in the same group | insiders who buy against bad news (or sell before it) | yes | after B1 and B2 pass gate 1 |

### Real estate funds (F group, added 2026-11-04)

Why FIIs: most holders are individuals, few analysts cover each fund, and CVM publishes structured reports per fund since
2016 with the delivery date (point-in-time). Checked 2026-11-04 in the 2024 files:
- Monthly report (`inf_mensal_fii`): holders by type, net assets, quotas, yield fields, income to distribute, receivables.
- Quarterly report (`inf_trimestral_fii`): per property the address, area, vacancy %, default %, share of fund revenue;
  every asset with issuer CNPJ (CRIs, shares, other funds); tenants only by sector, not by name.
- CCEE 2024 has about 630 shopping-mall load parcels (about 500 CNPJs, 3.5 TWh), mostly mall condominiums.
- COTAHIST has FII prices (cash market, codes ending in 11). Short selling of FIIs is not practical, so a signal is used to
  avoid or sell, or long only.

| Id | Signal | Event the market learns later | Source | Status |
|---|---|---|---|---|
| F1 | Income to distribute and monthly result against the monthly payout | a dividend cut (the fund must pay out 95% of the semiannual cash result) | CVM monthly report | to search first: data in hand, no join |
| F2 | Rise in vacancy or default per property, report to report | lower income, before the management report says it | CVM quarterly report | to search |
| F3 | CCEE energy of the mall x the mall properties of the fund | mall activity before the fund reports sales and rents | CCEE parcels (name + city) x CVM property list | to check: name match rate |
| F4 | CRI issuer and debtor credit events (PGFN debt, judicial recovery) for paper funds | write-downs of CRIs | CVM asset list x PGFN mirror x diaries | to check: the debtor is not in the CVM file (the issuer is the securitizer); needs the CRI term sheet |

Do not feed all sources into one model. With about 400 stocks and a few years of history, a model that searches many combinations finds a pattern by chance. Each join gets its own pre-registration and its own test.

## Lower priority (analysts already follow these monthly)

ANATEL accesses (TIM, Vivo), ANS beneficiaries, ANTT toll traffic, ANAC traffic per airline, ANP fuel sales per distributor. Keep them as controls and as raw mirrors.

## Out (paid or not possible)

- Car counts in parking lots: needs imagery at 50 cm or finer (Maxar, Planet, paid). Sentinel-2 is 10 m.
- Ship tracking (AIS) and card spending: paid.
- B3 prices by crawler: B3 terms forbid automated collection.
- Bacen COSIF for banks: published after the bank's own results, so it cannot lead them.
