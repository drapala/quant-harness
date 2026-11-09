## Method notes

1. **How the catalog was made.** Twelve read-only research agents ran on 2026-11-09, one per family (E, FRE, I, D, K, R,
   J, P, S, U, M, literature). Each returned one table in the 14-field row format of the goal file, plus its operator
   decisions, exclusions, verbatim commands and metaxon coverage. The orchestrator saved each final report unchanged in
   `raw/family-*.md` (one exception, item 6) and copied each table here without editing the cells. Every count inside a
   family table comes from a command listed verbatim in that family's raw report. A cell that says "not computed" was not
   computed.
2. **Id changes.** The graph-join family returned ids G1-G12. `G1` is already the rights test
   (`keranos/out/nowcast-spike/rights/PREREG-G1.md`), so those rows are K1-K12 here. The FRE family uses the prefix
   `FRE-` because `F` is the real-estate-fund family. Family S reuses the queue ids A4-A7, A11 and A12 for rows already
   in `PLAN-alt-signals.md`, and family U reuses A9.
3. **Universe rules differ between sections.** The family agents used their own universe: 384 equity CNPJs from
   `cvmref/tickers.txt` (family I), 370 or 360 CNPJs from the 2025 FCA file (families E and FRE), 460 listed roots of
   `b2/group_map.csv` (families J and K), 310 firms of `layerA/universe_full.csv` (family R), 64 targets of
   `layer3/targets.csv` (family U). The top 15 uses one rule for every row (384 listed roots, below), so a top-15 count can
   be lower than the count in its family table.
4. **Top-15 universe and instrument counts.** Command, run from `~/projects/personal/quant-harness`:
   `python3 research/signal-catalog-2026-11/instrument_overlap.py`. It writes
   `keranos/out/nowcast-spike/signal-catalog/instrument_overlap.csv`. Rules inside the script:
   - Listed root: the first 8 digits of a CNPJ in `cvmref/tickers.txt` with market `Bolsa` and a ticker matching
     `[A-Z]{4}(3|4|5|6|11)`. Result: 384 roots.
   - Liquid put: a company option root (`kind` company) with a put trade on at least 125 of the 250 sessions of 2025, from
     `keranos/out/nowcast-spike/signal-catalog/put_liquidity_2025.csv` (made by the family M agent from the local
     COTAHIST file). 137 roots; 132 of them map to a listed root through the ticker table. The other 5 are renames or
     BDR-listed issuers (for example JBSS).
   - Group roll-up for J9, J10, K1, P7, R8: listed root plus FRE subsidiary roots from `b2/group_map.csv`, with root
     00000000 and repeated-digit roots dropped (LESSONS 18).
   - Signal sets: PGFN 2026 Q2 extract in `b2/extract/2026_trimestre_02/` (J9, J10); `b2/events_b2.csv` rows with new debt
     above 0 (K1); `cda_fi_BLC_4_202606.csv` rows whose `TP_APLIC` contains "recebidos em empr" (M6); the FY2025 rows of
     `dfp_cia_aberta_2025.zip` index, parecer and BPP files (E1, E11, E12, E13, E14); `fre_cia_aberta_2025.csv` and
     `fre_cia_aberta_transacao_parte_relacionada_2025.csv` (FRE-11, FRE-1); IPE 2024-2025 files (I1, I6, I12).
   - Output of the run on 2026-11-09 (signal, listed firms, firms with a liquid put): J9 any row 286/124; J9 "Em
     cobrança" 135/59; J10 166/77; K1 180/105; M6 202/124; E1 330/126; E14 41/15; E12 16/1; E13 29/2; E11 41/24; FRE-11
     351/132; FRE-11 with 10 or more versions 167/93; FRE-1 242/107; I12 167/90; I1 43/18; I6 60/8; P7 57/34; R8 31/19.
5. **R8 and P7 sets.** Command: `python3 research/signal-catalog-2026-11/build_sets_r8_p7.py`. Inputs fetched on
   2026-11-09, 11 s apart: the ANEEL `auto-infracao.csv` (713,364 bytes, Last-Modified Mon, 02 Nov 2026 08:02:51 GMT) and
   `inf_mensal_fidc_202609.zip` from dados.cvm.gov.br (3,641,953 bytes, Last-Modified Sat, 07 Nov 2026 12:03:08 GMT).
   R8 counts fine notices dated 2023-01-01 or later (1,629 rows in the file; 42 groups before the listed filter). P7
   counts groups named in any of the 9 cedente columns of table I (76 groups before the listed filter; 17 of them in a
   fund with public-sector receivables in table I or II).
6. **Data kept out of this repo.** `quant-harness` holds no data. The per-ticker put list (B3-derived, personal use) was
   removed from `raw/family-M-market.md` and stored at `keranos/out/nowcast-spike/signal-catalog/put_liquidity_2025.csv`.
   The other derived files of this goal are in the same folder.
7. **Pace notes reported by the agents.** Family D: one request to dados.cvm.gov.br may have come less than 10 s after
   the previous one (5 CVM requests in total, none to `/api/`). Family R: two ANS directory listings went out back to
   back, and one `www3.bcb.gov.br` call waited 5 s. Family M read the locked holdout price files for counts only (see
   Operator decisions). No agent fetched from a B3 host, solved a captcha, or logged in anywhere.
8. **Retrodiction.** No row claims that a signal "would have caught" a known case. Americanas, Banco Master, Azul and
   others appear only as illustrations.
9. **Correction made during the goal.** The literature agent wrote that consumidor.gov.br data carries company ids. The
   family U agent found only the trade name (`Nome Fantasia`) in the file header. The scout
   `scout-2026-11-09-alt-data-satellite-consumer-complaints.md` was corrected; the raw literature report keeps the
   original sentence.
