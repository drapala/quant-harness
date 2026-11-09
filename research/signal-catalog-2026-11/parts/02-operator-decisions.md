## Operator decisions

Every item below blocks one or more rows. None was decided by default. Each family report in `raw/` gives the detail.

### Data and mirrors

- AGUARDA-OP(dated snapshots): start daily or weekly dated copies of every source that is rewritten in place: CVM
  CAD, PAS and IPE (D1, D2, D5, D8, I rows), IF.data and COSIF (R1-R3), SUSEP (R4), ANS penalties, DIOPS, NIP and IGR (R5-R7,
  U2, U3), ANATEL fines and complaints (R10, U4), ANEEL DEC/FEC (R9), CNES (R15), ONS (A5, S1, S2, S4) and the CDA files (M5,
  M6). Without them, these rows can only have a forward test.
- AGUARDA-OP(version-1 values): choose the point-in-time source for DFP/ITR values and FRE item tables: Internet Archive
  copies of the yearly zips (sparse), the CVM mirror archive stage, or the per-version ENET documents on rad.cvm.gov.br
  (not in blocked-sources.md, terms not vetted).
- AGUARDA-OP(DFP/ITR history): wait for the CVM mirror audit, or approve a one-off paced download of the 16 DFP yearly
  zips (about 170 MB).
- AGUARDA-OP(PNCP launch): the v12 records-only launch (about R$ 850) is needed for P1, P4 and P5 (aditivos, rescissions).
- AGUARDA-OP(despesas mirror): converge and launch it; P2 needs the per-document `*_EmpenhosImpactados` files.
- AGUARDA-OP(TCE-SP): decide on a mirror for P3 (2.1 GB per year, rewritten in place).
- AGUARDA-OP(CDA history): backfill CDA 2005-2025 with dated versions for M5 and M6.
- AGUARDA-OP(rfb-raw 2023-08): the month is missing from the lake.
- AGUARDA-OP(e-Agendas): no ingestor exists (K12).
- AGUARDA-OP(regulator complaints): add Bacen ranking, ANS IGR, NIP and CADOP, and the Anatel complaints file to the
  mirrors (U1-U4). All are allowed.

### Compute

- AGUARDA-OP(graph joins): approve one Cloud Run or BigQuery job over `rfb/socios_historico` for the partner-neighbourhood
  rows K3-K9. Their universe stays "not computed" until then.
- AGUARDA-OP(Comunica universe): 460 name queries in day windows at the 10 s rule, or the keranos GOV-057 daily sweep
  into the lake. GOV-057 uses a 1.3 s pace, which breaks the 10 s rule for jus.br hosts (J1-J3).
- AGUARDA-OP(PDF reading): reading ENET PDFs at scale on rad.cvm.gov.br for I3, I8, I11, I12 (reason, direction, size,
  holder) and a notes extractor for E11 (keranos has `modules/chunking-engine`).
- AGUARDA-OP(full downloads): ANS penalties (39 MB), ANATEL fines (5.3 MB), IBAMA embargoes and fines (47 MB + 112 MB).

### Access and terms

- AGUARDA-OP(CCEE): 403 from this machine on all hosts (unchanged).
- AGUARDA-OP(ANM): `dadosabertos.anm.gov.br` answered 403 on 2026-11-09 after serving on 2026-11-03.
- AGUARDA-OP(ANTAQ, e-MEC): Cloudflare; options are `/browser-cell-realfire` or a LAI request.
- AGUARDA-OP(INMET, Santos port): connection reset from this machine. Options: fetch from the GCP project, or drop.
- AGUARDA-OP(Itaqui port): robots.txt disallows ClaudeBot and sets `ai-train=no, use=reference`.
- AGUARDA-OP(APPA Paranaguá): no robots.txt and no terms page found; decide whether paced daily snapshots are acceptable.
- AGUARDA-OP(OpenSky): the licence covers non-profit research only; use adsb.lol (ODbL) or ask for a written licence (A11).
- AGUARDA-OP(accounts): a Copernicus Data Space account (S5P, Sentinel) and a free NASA FIRMS MAP_KEY (archive API).
- AGUARDA-OP(lista suja): the MTE PDF answered 403 to a scripted request; use the dados.gov.br copy with the key, or LAI.
- AGUARDA-OP(Sindec, consumidor.gov.br): `dados.mj.gov.br` does not resolve (LAI to MJ/Senacon?); the consumidor.gov.br
  list endpoint answered 504 three times (retry, GCP, or LAI).
- AGUARDA-OP(ANBIMA, debentures.com.br, court lists): read the terms before any collection (D14, P8).
- AGUARDA-OP(Internet Archive copies of Gupy and Play pages): a judgment call under TERMS.md (U6, U7).

### Money

- AGUARDA-OP(price source 2026 forward): COTAHIST is personal use, manual download only. Keep downloading by hand, or
  license a feed. This applies to every row's return leg.
- AGUARDA-OP(implied volatility, lending): license a synchronized option or lending (BTC) source, or accept the noisy
  local implied volatility for M2. Lending and short interest are B3-only and blocked (M7).

### Method

- AGUARDA-OP(holdout read): to count put liquidity per year, the family M agent read the locked holdout files
  2015-2022. It parsed date, market type, ticker, name, share type, ISIN and trade count only; no price, no volume, no
  join. `fishing/holdout-data/MANIFEST.txt` says only `holdout.py` reads that folder. The orchestrator authorized the
  count-only read in the agent's brief. Ratify it, or move the count into `holdout.py`.
- AGUARDA-OP(universe rule): the FCA snapshot or the FCA of each year; equity issuers only or every IPE filer; listed
  banks or their peers and counterparties for R1-R2.
- AGUARDA-OP(definitions to pin in a pre-registration): lease debt in or out of E9 and E10; a fine-size threshold against
  EBITDA (R8, R5, R11; LESSONS 10); the rule for CNPJ 00000000000000 now that `Pais_Sede` is empty from the 2023 FRE form;
  t+1 entry for date-only fields.
- AGUARDA-OP(personal data): hash administrator CPFs at ingest (FRE administrator table shows them in clear text).
- AGUARDA-OP(entity resolution): a fidelity bar (exact, or semantic with a named false-negative and false-positive pair)
  before any name matching of PAS defendants (D1) or Comunica parties (J1-J3).
- AGUARDA-OP(G1 rights test): PREREG-G1 is frozen and its data is built, but no result is recorded.
