# Thesis tasks

Every session reads this file first and updates it last. New work goes in here as a task before anyone starts it.
The unattended worker (`~/dotfiles/scripts/thesis-drain`, hourly at night) takes the first task with
`owner: agent` and `status: ready`, does one step, and writes the result here and in
`~/.local/state/quant-harness/THESIS-DRAIN.md`.

Fields:
- status: ready | blocked | done | dropped
- owner: agent | operator
- holdout: locked | approved (the agent decides by AGENTS rule 10 and logs it in DECISIONS-LOG.md)
- next: the one next step, small enough for one run

BASE = `~/projects/personal/keranos/out/nowcast-spike`. DR = `~/projects/personal/keranos/out/deep-research`.

## Ready

### T-034 Execute Option B search-window split on data machine (2015-2020 + 2023-2025 search, 2021-2022 locked holdout)
- status: ready | owner: agent | holdout: locked (2021-2022 only; 2015-2020 opened to search by operator D-135)
- scope: method/infra work only — does NOT fill the one-thesis slot (the T-027/T-031 precedent). No frozen PREREG,
  ledger row, or prior holdout read changes.
- why (D-135, LESSON 24): operator approved Option B in `research/DECISION-SEARCH-HISTORY.md` on 2026-12-04 after the
  9-date 2023-2025 grid exhausted all slow-trait ideas at the rule-11 power gate (T-032 J6, T-033 M6, D-134).
  Protocol (`protocol/SEARCH-PROTOCOL.md`), `AGENTS.md`, `LESSONS.md` (24), and `lib/fish.py` (refusing
  `2021-01..2022-12` and `< 2015-01`) are already updated in git.
- steps (run on the data machine holding `keranos/out/nowcast-spike/`):
  (1) re-hash the `2021-2022` holdout files into a new `fishing/holdout-data/MANIFEST.txt` and leave `2015-2020`
      readable for search (verify `2021-2022` stays untouched and locked);
  (2) rebuild the J9 search grid back to 2015 for NEW theses only, logging all corporate-action / reverse-split
      adjustments explicitly (`LESSON 6`, `LESSON 22`);
  (3) verify `lib/fish.py` raises on `2021-01..2022-12` and accepts `2015-01..2020-12` + `2023-01..2025-12`;
  (4) run `lib/power.py` on the expanded ~27-date 12-month grid and record the updated MDE in `research/power/README.md`.
- next: run step (1) — re-hash 2021-2022 MANIFEST and separate 2015-2020 search prices from the locked holdout.

### T-035 Anonymized CVM unstructured-text extraction primitive (AGENTS rule 12, D-136)
- status: ready (after T-034) | owner: agent | holdout: locked (never touched)
- scope: method/infra work only — signal-side only, NO return join, does NOT fill the one-thesis slot.
- why (D-136): prior structured-metadata tests failed because the structured enum cannot separate routine/good filings
  from distress/negative ones (`I1` AGDEB routine vs waiver, `I10` Fato Relevante good vs bad news), and `E11`
  (supplier finance / risco sacado) lives only in DFP footnotes (`D-123`). `AGENTS.md` rule 12 + `templates/PREREG.md`
  + `axes/lookahead.md` now pin mandatory entity/date masking to prevent LLM temporal memory contamination.
- steps (signal side only, one step per run):
  (1) build deterministic masking primitive (`lib/text_mask.py`) that strips company legal/trade names, tickers, CNPJs,
      subsidiary names (from FRE), and calendar dates before any LLM call, plus a leak-check test over 20 random docs;
  (2) run bounded text-availability & density probe (no return join) on the three priority targets:
      (a) `I1-text` (IPE AGDEB convocação/ata: covenant waiver / debt-restructuring distress flag),
      (b) `I10-text` (IPE Fato Relevante: negative/dilutive vs positive/neutral operational polarity),
      (c) `E11-text` (DFP footnote supplier-finance / risco sacado extraction);
  (3) compute signal-only `lib/power.py` MDE on the highest-density clean target before proposing a PREREG.
- next: wait for T-034, then build `lib/text_mask.py` and run the 20-document masking leak check.

### T-033 M6 fund short book as a reveal-timing negative-positioning signal (new thesis)
- status: dropped (2026-12-02, at the rule-11 power gate, D-134) | owner: agent | holdout: locked (never opened)
- source: picked 2026-12-02 from the P-001 idea queue, catalog id M6 (DECISIONS-LOG D-129). Fills the one-thesis
  slot freed when T-032 J6 was dropped 2026-12-01 at the rule-11 power re-gate (D-128). One thesis in flight: do NOT
  start any other new thesis.
- thesis: fund short book = shares an equity fund owes under "Obrigações por ações e outros TVM recebidos em
  empréstimo" in its CVM monthly portfolio (CDA), summed over all funds per listed issuer, over shares outstanding,
  and its 3-month change. A rising aggregate fund short book is informed negative positioning. The market
  underweights it, so the issuer earns a lower forward total return against BOVA11. It reveals at a fixed ~90-day
  confidentiality lag, so it is both a cross-sectional rank and a reveal-timing event. The honest central risk is
  staleness (does a 90-day-old short book still predict?), to pin in the PREREG, never resolved after a join.
- why picked (D-129): the slow 12-month cross-sectional traits are exhausted and all now die at the rule-11 power
  gate (J6 level MDE 0.20, the whole E-family); the DFP-delivery events die on March filing-season clustering
  (J6-discrete). M6 is the catalog's named best-mechanism runner-up (D-085) and the only remaining idea with a power
  profile that could clear rule 11 (a within-issuer flow that reveals on its own non-clustered date). Its only
  blocker was ever "data not on disk", and that data is open CVM data the agent may mirror.
- data: NOT on disk (confirmed C-012 2026-12-02: cvm-cache holds only ipe/itr/vlmo/cvmref, no CDA). Source is open
  CVM data, cda_fi_YYYYMM.zip under dados.cvm.gov.br/dados/FI/DOC/CDA/DADOS/ (plus HIST/ for merged older months),
  ~8-23 MB per month, no login, captcha or terms. So the mirror is an AGENT task, not an operator hard stop (hard
  constraint 5 covers only paid data, COTAHIST, and captcha/login/terms pages). The CKAN API is robots-disallowed
  (binding, keranos/docs/blocked-sources.md), so enumerate through the directory-listing HTML, never the API.
- dating (LESSON 2, the catalog's hardest-flagged problem, evidenced this run): the file's on-server Last-Modified is
  a later bulk rewrite and must NOT be trusted. Archive proof on disk (keranos/out/cvm-audit/archive-probe/FINDINGS.md):
  cda_fi_202508.zip (reference month 2025-08) was FIRST published 2025-11-18, ref-month-end + ~79 days, which confirms
  the real ~90-day confidentiality lag. Date the signal's availability at ref-month-end + ~90 days and confirm each
  entry date against the Internet Archive first-capture, per the probe. Tractable, deferred to the feasibility gate.
- distinctness (D-099 lesson, MEASURE do not assume): M6 is fund SHORT positioning (ownership/lending), a different
  source from every prior test (accruals, leverage, provisions, coverage, insider trades, re-filings,
  blockholder/AGD events). The characterize step reports overlap with VLMO insider flow (B1/B1b) and with any fund
  LONG book (M5), read against the prior test code, not the catalog prose.
- progress (2026-12-02, run 1): pick only (the one-step cadence, the T-022/B1b "pick is its own run" precedent,
  D-039/D-023). No data fetched, no return joined, no fish.score, no PREREG, holdout locked, no frozen artifact edited.
- progress (2026-12-02, run 2): ran the bounded CVM FI-CDA probe (D-130, PROCEED). Signal side only: no return joined,
  no fish.score, no PREREG, holdout locked, no frozen artifact edited. Fetched one month cda_fi_202508.zip (24.6 MB)
  through the directory-listing HTML (robots read first: Crawl-Delay 10, /api/ disallowed, CDA dir allowed; paced at
  10 s). The thesis line item exists verbatim: member cda_fi_BLC_4, TP_APLIC "Obrigações por ações e outros TVM
  recebidos em empréstimo" (shares a fund owes on a borrow = a short), 14,158 rows, 692 funds, R$70.0bn, keyed by the
  CD_ATIVO ticker. It is distinct from the mirror-image "cedidos em empréstimo" (lent out, still long). Coverage over
  the J9 grid in this single month: 176/217 roots (81%), top short books PETR4/VALE3/ABEV3/ELET3/VIVT3/BRFS3 (sane
  ranking, verified against the J9 ticker map). Dense, not sparse, so the gate returns PROCEED. Dating caveat evidenced
  tractable (LESSON 2): served Last-Modified 2026-08-29 is the bulk rewrite; real first-pub 2025-11-18 stands.
  Record BASE/m6/FEASIBILITY.md (+ probe_cda.py, density_exact.py, PROBE-RESULT.json, DENSITY-EXACT.json,
  cda-cache/cda_fi_202508.zip).
- progress (2026-12-02, run 3): ran step 1, the full CDA monthly mirror (D-131). Signal side only: no return joined,
  no fish.score, no PREREG, holdout locked, no frozen artifact edited. Mirrored 43 months 2023-01..2026-07 (42
  downloaded + 2025-08 cached from the probe) through the directory-listing HTML, robots-paced at Crawl-Delay 10, into
  BASE/m6/cda-cache/ (1.0 GB). Each file opens as a zip and carries its cda_fi_BLC_4_YYYYMM.csv short-book member
  (success-path check, C-050); 0 missing, 0 bad zips. Window: the J9 grid rebalances 2023-11-30..2025-10-17 (12-month
  forwards to 2026-10), short book reveals at ref-end+~90d plus a 3-month change, so 2023-01 (earliest monthly + the
  3-month lookback) through 2026-07 (reveal 2026-10-29, the last that a forward fits b1 prices) covers it. The listing's
  2026-08..2026-11 reveal after the prices end, excluded on purpose. HIST/ (pre-2023 yearly) NOT fetched: it is the
  holdout-window source, deferred until the survivors are frozen. Dating (LESSON 2) confirmed across the set: a single
  bulk-rewrite day 2026-02-18 stamped the whole 2024 block and the 2026-11-28 weekly rewrite re-stamped the recent
  months, so the served Last-Modified is never the pub date; availability stated as ref-end+90d (conservative vs the one
  archived +79d anchor for 2025-08). Record BASE/m6/MIRROR.md (+ mirror_cda.py, MIRROR-RESULT.json, cda-cache/*.zip).
- progress (2026-12-02, run 4): ran step 2, the per-issuer short-book aggregate + 3-month change (D-132). Signal side
  only: no return joined, no fish.score, no PREREG, holdout locked, no frozen artifact edited. Parsed the BLC_4
  short-book member of all 43 mirrored months and summed, per J9 root, the short (TP_APLIC "Obrigações por ações e
  outros TVM recebidos em empréstimo") over all funds and all equity share classes (ticker->root = J9 grid map ∪ FCA
  2026 valores-mobiliarios, 272 tickers; 36 roots multi-class). Normalized over shares outstanding (FRE capital_social
  Quantidade_Total_Acoes in units, the load_fre_counts primitive; all 217 roots covered, latest FRE reference ≤
  availability, never future-dated). Panel shortbook_panel.csv = 9,331 rows (217 roots x 43 months): short_shares,
  short_value_brl, n_funds, n_tickers, shares_out, short_frac (primary = short_shares/shares_out), frac_quality,
  short_frac_3mchg, short_shares_3mchg. frac_quality: 9,288 ok, 39 no_denominator (left blank not zero, LESSON 22), 4
  impossible_gt_1 (short book vs FRE count split across a corporate action, BHIA 17:1 reverse split 2023, LESSON 6 —
  flagged not fixed, PREREG pins the split-aligned basis). 1,497 observed-zero-short root-months. n_funds stable
  578-747 (parser reads CNPJ_FUNDO or CNPJ_FUNDO_CLASSE across the 2023-12 reform). 2026-07 top short_frac: BRAV3
  10.2%, ALOS3 5.4%, MRVE3 4.7% (homebuilders / distress, sane). Market-cap-normalized value fallback NOT built:
  needs a corporate-action-adjusted monthly price, deferred to the PREREG build (the primary is full). Record
  BASE/m6/SHORTBOOK.md (+ build_shortbook.py, shortbook_panel.csv, BUILD-SHORTBOOK.json).
- progress (2026-12-02, run 5): ran step 3, characterize the signal shape (D-133). Signal side only: no return
  joined, no fish.score, no PREREG, holdout locked, no frozen artifact edited. Script characterize_shortbook.py
  (reuses build_shortbook.py for the universe, map, shares and lag; reads only the signal, never the B1b return
  columns). Results (characterize_shortbook.json, CHARACTERIZE.md): (a) death test, the headline: short_frac LEVEL
  between-issuer variance share 0.305 (70% within, not a pure trait, vs the dead E-family ~0.78); short_frac_3mchg
  0.0007 (the change is a clean within-company flow, the timing candidate). (b) persistence lag-1 0.877, lag-3 0.688,
  lag-6 0.384 -> a 90-day-old book still predicts the current one at 0.69, so the named staleness risk is mild, and
  the company-block null is the right null (LESSON 3). (c) distinct from every prior test, measured: fund long book
  (M5 proxy, same files) Spearman 0.107, B1 npr Spearman -0.027, B1b flag point-biserial -0.002 (D-099 satisfied).
  (d) share-class check clean: one prefix suspect JBSS32 is a BDR of the foreign JBS N.V., not a JBS S.A. class, so
  correctly unmapped (verified DS_ATIVO/ISIN, C-012). (e) NEW confound: the aggregate level is flat (not inflated by
  fund-universe growth), but per root Spearman(Δshort_frac, Δn_funds)=0.428 -> the 3-month change is partly a
  reporting-coverage artifact; the PREREG must neutralize it (fixed fund panel / per-fund normalization / control),
  never after a join.
- progress (2026-12-02, run 6): ran step 4, the power gate, and DROPPED M6 (D-134). Signal side only: no return
  joined, no fish.score, no PREREG signed, the one-shot holdout stayed locked, no frozen artifact edited. Built
  m6/power_panel.csv (build_power_panel.py): the short-book signal scored AS IT WOULD BE SCORED on the J9 grid,
  each (root, J9 rebalance date) cell = the root's latest reading with availability date (ref-end + ~90d) <= that
  date, reveal-aligned point-in-time. 1879 grid rows (217 roots x 10 J9 dates), 1877 scored; frac_quality != "ok"
  (impossible_gt_1 split rows LESSON 6, no_denominator rows LESSON 22) dropped as unknown, fixed before the read.
  lib/power.py profile 12m bar 0.01 100 sims 999 perms. MDE at 80% power: level 0.20 (grid ceiling, near-pure
  company rank, lag-1 0.877), change 0.10 (lowest change-MDE yet, below J6's 0.12 because the book updates monthly
  so the reveal-aligned change differs at each date -- but still above the 0.03-0.08 published-factor band, and
  optimistic because the ten 12-month windows overlap). Neither clears rule 11 -> do NOT sign a 12-month PREREG.
  Dropped per the frozen step-4 pre-commitment (D-133) and the E10/J9/J6-level precedent; bar not lowered. Record
  BASE/m6/POWER-GATE.md (+ build_power_panel.py, power_panel.csv, research/power/M6_level.*, M6_change.*).
- next: none. T-033 (M6) is dropped at the power gate (D-134). The one-thesis slot (constraint 4) is now FREE. The
  reveal-timing short-horizon reading M6 was picked for is NOT pursued (needs daily prices on ~40 monthly reveal
  dates = likely an operator COTAHIST download, and the ~90-day-stale reveal makes a short-horizon reaction thin;
  extending after the 12m result would be the post-hoc test extension rule 7 guards against). The next ready agent
  task is the P-001 idea queue (BASE/PLAN-alt-signals.md). A next run must confront the D-129 exhaustion finding:
  M6 was the last catalog idea with a power profile that could clear rule 11 on the 12-month grid, and it did not,
  so the slow cross-sectional avenue is exhausted. If no remaining idea has a clearing power profile, that is a
  strategic finding for the operator (logged, not a silent halt), never a lowered bar. Do NOT start P-001 in the
  same run that closed M6.

### T-032 J6 provisions/contingencies change as a cross-sectional distress rank (new thesis)
- status: dropped (2026-12-01, at the rule-11 power re-gate, D-128) | owner: agent | holdout: locked (never opened)
- source: picked 2026-12-01 from the P-001 idea queue, catalog id J6 (DECISIONS-LOG D-123). Fills the one-thesis
  slot (freed when T-031 closed, method work). One thesis in flight: do NOT start any other new thesis.
- thesis: a cross-sectional forensic distress signal. The change in a firm's judicial/tax/labor/civil provisions
  (contingencies), over total assets, predicts a lower forward total return against BOVA11. Rising litigation, tax
  and labor contingency provisions book future cash outflows and bad news the market underweights. It is a slow
  cross-sectional trait scored at each J9 rebalance date (the E8/E10/X1 shape); the company-block null is the correct
  null and a PASS is a ranking result, not a timing effect (LESSONS 12, 15).
- measure (to pin in the PREREG, not frozen yet): provisions = current provisions (BPP 2.01.06) + non-current
  provisions (BPP 2.02.04), read at ORDEM_EXERC ÚLTIMO from the one annual DFP base filing delivered on or before E.
  Primary candidate = the year-over-year CHANGE (ÚLTIMO minus PENÚLTIMO from the same filing, so LESSON 16 does not
  bite) over total assets (BPA account 1). Level and change both characterized; the scored primary + sign deferred to
  the PREREG. Point-in-time selection reuses the corrected shared primitive lib/pit_basis.py (D-117).
- data confirmed on disk (C-012, D-123): dfp_cia_aberta_{2021..2026}.zip, members BPP_{con,ind} (provisions subtree
  2.01.06 + 2.02.04, Fiscais/Previdenciárias-Trabalhistas/Cíveis populated for ~900 filings in 2024) and BPA_{con,ind}
  (total assets, account 1). Grid = j9/events_j9.csv (1879 events, ~200 companies, ~10 dates). No j6/ dir yet.
- distinctness (D-099 lesson): J6 is a new dimension, not a re-measure of accruals (E1/E5), investment (E7), coverage
  (E8) or short-term-debt share (E10). One overlap to MEASURE in the characterize step, not assume: the change in
  CURRENT provisions (2.01.06) is part of E1's working-capital accrual, so the characterize step reports redundancy
  of J6 vs E1 acc_avg (and vs lev/E8-style leverage), the E10-vs-E1/E5 precedent. The non-current contingencies
  (2.02.04) are not in the accrual and carry the distinct litigation/tax story.
- progress (2026-12-01): wrote and ran BASE/j6/characterize_events.py (sha256 49d0f851, signal side only, no return
  joined, no fish.score, no PREREG). Uses the corrected per-filing basis (lib/pit_basis.pick_base_filing, D-117), the
  store holds BPP provisions (2.01.06 + 2.02.04) and BPA total assets (account 1) of the same filing. Output
  j6/event_set.json, record j6/EVENT-SET.md. Coverage is full: 1879/1879 events computable, 217 companies, 177-202
  names per date, floor-50 clearance 3.54, 0 bank/insurer-layout events, 0 no-cnpj, only 14 events lack prior-year
  assets (delta_level companion only). Signal-shape verdict (feeds the power check): (1) the LEVEL is a near-pure
  company trait (between-company variance share 0.927, lag-1 0.986, 77.6% of date pairs reuse the same annual filing)
  -- a level test is the slow 12-month-grid trait LESSON 23 says cannot clear the MDE. (2) the CHANGE (delta_scaled) is
  the only version with within-company variation (between-share 0.348) and is distinct from E1 acc_avg (Spearman -0.03)
  and leverage (Spearman 0.05); the disclosed E1-accrual overlap does NOT materialize. But it is piecewise-constant
  across the 2-3 J9 dates in one filing year, so the effective sample is near 217 companies x a few filing years, and
  the magnitude is small (stdev 0.0157). (3) broad total != narrow contingencies: the FPTC subtotal is a median 12% of
  the top-level "Provisoes" total (p75 87%), so the PREREG must pin broad vs narrow on purpose. Decision D-124.
- power gate (2026-12-01, D-125): built the per-row signal panel (BASE/j6/build_power_panel.py, reuses the frozen
  characterize_events.panel_j6 measure, reproduces the 1879/217 coverage) and ran lib/power.py on all three candidates
  (12-month grid, bar 0.01, 100 sims, 999 perms). MDE at 80% power: level 0.20, change (delta_scaled) 0.12, narrow
  change 0.12. No 12-month candidate clears the 0.03-0.08 plausible-effect band, and the 0.12 change MDE is optimistic
  (77.6% same-base pairs + overlapping 12-month windows push the true MDE toward the 0.15 of J9/E10). Rule 11 blocks
  signing a 12-month PREREG. Record: BASE/j6/POWER-GATE.md; curves in research/power/J6_*.{txt,json}. Decision: do NOT
  drop J6; pivot the design (pre-authorized by LESSON 23 + the old next-line) to the discrete-event short-horizon
  version. This stays ONE thesis in flight (a J6 design pivot, not a new thesis).
- discrete-event power gate (2026-12-01, D-126): characterized the discrete-event J6 (BASE/j6/characterize_discrete_events.py,
  record BASE/j6/discrete_event_set.json; signal side only, no return joined, no fish.score, no PREREG). One delivery per
  (root, DFP reference year), the frozen panel_j6 change measure, dated at DFP DT_RECEB; 644 scoreable deliveries in
  2023-01..2025-11 (21-day forward fits the b1 price coverage). The change is small/near-symmetric (median +0.0002, stdev
  0.0251) and clusters hard in the filing season (418/644 in March). Large-increase thresholds clear the 50-event floor
  only at 0.005 (123 treated) and 0.01 (79 treated); threshold NOT frozen. Built the treatment-and-control company-month
  panel at the 0.01 candidate (I1/D3/B1b shape, 64 roots x 36 months, 79 treated) and ran lib/power.py profile 21d: MDE
  0.06 (binary treated), 0.08 (continuous magnitude) -- far better than the 12-month 0.12-0.20, at the top edge of the
  0.03-0.08 effect band, OPTIMISTIC because the March clustering overlaps the 21-day windows (honest MDE toward 0.08-0.10).
  DECISION D-126 (protect the evidence): ADVANCE to a PREREG, do NOT drop, do NOT sign this run. A large new provision is
  unambiguous bad news, so the plausible effect is not clearly below the MDE; advancing does not open the one-shot holdout.
  Record BASE/j6/DISCRETE-POWER-GATE.md; curves research/power/J6_discrete_{treated,mag}_thr010.*. Still ONE thesis in
  flight (a J6 design finalization).
- draft (2026-12-01, D-127): wrote BASE/PREREG-J6-provisions-increase-event.DRAFT.md from templates/PREREG.md, modeled on
  the D3 discrete-event PREREG. UNSIGNED and signal-side only: no return joined, no fish.score, no J6 ledger row, holdout
  locked, no frozen artifact edited (characterize_discrete_events.py sha256 be47d8c9 stands). Deferred the three pins
  (threshold 0.005 vs 0.01, sign one-sided vs two-sided, broad 2.01.06+2.02.04 vs narrow FPTC). Fixed the operational read
  as an avoidance book (hold the universe minus the just-disclosed treated names vs equal-weight universe and BOVA11, net
  of costs and tax, LESSON 10), the first PREREG to carry the post-2026-11-28 Operational-read section. Verified every
  signal-side spec claim against the code before writing. The .DRAFT.md suffix plus a STATUS block keep it apart from a
  frozen sibling. The signing step renames it to PREREG-J6-provisions-increase-event.md.
- regate (2026-12-01, D-128): ran the rule-11 power re-gate at the design's most powerful admissible threshold (0.005:
  123 treated, 90 roots), built with j6/build_power_panel_thr.py (reuses the frozen characterize_discrete_events measure,
  no edit). lib/power.py profile 21d: MDE 0.06 treated and 0.06 mag, UNCHANGED from the 0.01 panel (0.06/0.08), because
  the 44 extra treated events pile into the same filing-season window (28 of 123 in one 21-calendar-day window). The real
  PASS bar is p_block < 0.0028 (lib/ledger_bar.py, 156 tries / 17 families, 0.05/18), stricter than the 0.01 the power ran
  on, so the honest MDE (0.08-0.10 after clustering, higher at the 0.0028 bar) sits ABOVE the plausible effect (<= 0.05,
  the arc's realized 21-day prior). Rule 11 blocks signing; LESSON 23's design levers are exhausted. Record BASE/j6/REGATE.md.
- next: NONE for T-032 (dropped). No return was joined, no fish.score ran, no J6 ledger row, the holdout stays locked, no
  frozen artifact was edited, the draft keeps its .DRAFT.md name (STATUS -> DROPPED). The one-thesis slot is now FREE. The
  next worker may pick a new P-001 thesis (see the P-001 task: pick the idea with the clearest mechanism and cheapest clean
  data, add it as a new T-NNN, write and sign its PREREG before any join, search through fish.score; never two new theses at
  once; log in DECISIONS-LOG.md).

### T-027 Method upgrades: power check, unknown-return state, operational read, global bar, short horizon, prices
- status: done (2026-11-28), two items wait on the operator (7, 9) | owner: agent | holdout: not touched
- scope: method only, no new thesis and no join of a new signal with a return. Items:
  (1) lib/power.py, the minimum detectable effect from the signal panel, run before a PREREG is signed;
  (2) an explicit "unknown" state for a return that misses a dividend or a price (never read as zero);
  (3) an operational long-only read fixed in templates/PREREG.md;
  (4) lib/ledger_bar.py, a bar that counts every try in the ledger;
  (5) short horizons for new event theses; (6) the price bottleneck for every forward read (COTAHIST routine,
  Yahoo check); (7) the short search history (a decision note for the operator);
  (8) a combined avoidance book as the next thesis shape; (9) debenture price data vetting (credit hypothesis);
  (10) F1 recorded as an avoidance rule only.
- progress (2026-11-28): (1) lib/power.py + research/power/ (MDE 0.15-0.20 on the 12-month grid, 0.10 on I10, 0.05
  on a synthetic monthly flow grid); (2) lib/return_state.py, LESSON 22; (3) templates/PREREG.md operational read;
  (4) lib/ledger_bar.py (next family bar p < 0.0029); (5) PREREG horizon rule, LESSON 23; (6) Yahoo blocked by its
  terms, lib/price_status.py, T-028 monthly download; (7) research/DECISION-SEARCH-HISTORY.md, AGUARDA-OP; (8) T-029;
  (9) research/sources/DEBENTURES-FACTS.md, T-030, AGUARDA-OP on the terms; (10) research/PRACTICAL-RULES.md.
  AGENTS rule 11. A fresh-context review of the tools found 6 real issues; all fixed and the curves rerun. D-111, D-112.
- next: operator decisions on T-028 (download), T-030 (debenture terms) and the search-history split. The thesis
  drain applies rule 11 from its next PREREG on.

### T-001 X2 corrected search run
- status: done (2026-11-11) | owner: agent | holdout: locked
- files: BASE/x2/simulate_x2b.py, BASE/x2/FIXES-r1.md, BASE/x2/results_x2b.json, BASE/x2/RESULTS-X2-search.md
- result: ran simulate_x2b.py. Ledger rows X2b-primary (1,158 events, block p 0.0115, FM p 0.0034, NOT a survivor at
  the 0.01 bar) and X2b-no-restated-after-F (1,094 events, block p 0.0035, survivor). Split confirms X-A: between-
  company Spearman 0.44, within-company -0.02, circular-shift p 0.78 (company trait, not event drift). Top quartile
  R$ 124,603 vs SMAL11 R$ 123,637 raw, and R$ 86,908 vs 123,637 winsorized. Numbers in RESULTS-X2-search.md.
- note for operator: the corrections moved the pre-registered PRIMARY from a survivor (original block p 0.0055) to a
  non-survivor (0.0115). T-002 was dropped for that reason (DECISIONS-LOG D-001).

### T-002 X2 replacement holdout
- status: dropped (2026-11-11) | owner: agent | holdout: locked
- reason: the corrected search (T-001) moved the pre-registered primary to block p 0.0115, above the 0.01 bar, so it
  is no longer a survivor. Spending the one-shot holdout on it would be tuning after a failed search (AGENTS rule 7).
  The clean evidence left is the 2026 forward test (T-005). DECISIONS-LOG 2026-11-11 D-001.

### T-003 X2 write-up
- status: done (2026-11-12) | owner: agent
- files: BASE/x2/RESULTS-X2-search.md, BASE/fishing/SURVIVORS.md (S3 note), research/INDEX.md, LESSONS.md (20),
  research/DECISIONS-LOG.md (D-002)
- result: recorded the corrected X2 verdict in all three places. The corrected primary fails the search bar (block p
  0.0115). The first search survivor (block p 0.0055) and the 2021-2022 holdout PASS both rested on the uncorrected
  code. T-002 dropped (D-001). The effect is a company trait, not an event drift (within -0.02, between 0.44, circular
  shift p 0.78). The 2026 forward test (T-005) is the remaining evidence. Added LESSON 20 (restatement-date class, rule
  2) and logged the design choice as D-002.
- note: no frozen artifact edited. The SURVIVORS S3 definition, the e6cd882b snapshot and SURVIVORS.sha256 are
  unchanged. The S3 and S2 result notes are appended, as the protocol does. No ledger row touched.
- next: none. T-004 (audit round 2) is now ready.

### T-004 X2 audit round 2
- status: done (2026-11-13) | owner: agent | holdout: locked
- progress (2026-11-13): wrote BASE/audit-x2/r2/PAIRS.md. It pairs the 10 round-1 real findings (X-A..X-N) with the
  fix and the exact code location, and pins the audited code by sha256 (x2/common.py, simulate_x2b.py, holdout_x2b.py,
  results_x2b.json). Grounded each fix in the real code, not the FIXES-r1 prose.
- progress (2026-11-13, round 2 done): verified the four pinned sha256 match the on-disk files, then ran round 2 —
  four fresh-context auditors (correctness, look-ahead, stats, blind) on the canonical axes verbatim plus a
  false-positive evaluator. Recorded: `audit-ledger record keranos-x2-pead 2 --real 1 --latent 0 --fp 6` (status now
  rounds=2 last=2 budget=3 clean_streak=0 state=CONTINUE). Correctness and look-ahead ZERO; all 10 round-1 fixes
  verified LANDED; every headline number reproduced bit-for-bit. The one real finding (blind F1): the `|surprise|>0.5`
  and assets-ratio guards (FIXES-r1 X-N) are post-freeze and absent from the frozen DESIGN, and RESULTS mislabels the
  0.0115 run "the pre-registered primary". Six false positives were reproductions of the recorded FAIL verdict and the
  disclosed sensitivities. Decision D-003. Files: audit-x2/r2/{correctness,lookahead,stats,blind}/FINDINGS.md, fp/EVAL.md.
- done (2026-11-13): applied the D-003 documentation fix. Changed the two "pre-registered primary" phrases in
  x2/RESULTS-X2-search.md to "the primary run (X2b-primary)" and added a dated correction note: the X-N `|surprise|>0.5`
  and assets-ratio filters are post-freeze, absent from the frozen DESIGN (sha256 e6e8fa64), the FAIL verdict sits within
  their width, and the DESIGN-literal p stays unquantified on purpose (re-running to pick the better p is tuning, rule 7).
  Added LESSON 21 to quant-harness LESSONS.md (append-only, prior lessons preserved; used BULLDOZE_OK=1 for the append
  because the lessons log carries uncommitted prior-session appends). Closed the audit at round 2 per D-003: audit-ledger
  keranos-x2-pead stays rounds=2 budget=3 state=CONTINUE, no round 3 (two clean rounds are unreachable in budget, X2 is
  already FAIL, the one finding is a disclosed methodology note). A budget extension is the operator's call (C-097).
  The FAIL / no-survivor / company-trait / forward-test-only verdict is unchanged.
- note: the research/INDEX.md X2 row still carries the phrase "pre-registered primary" (self-qualified there by "not the
  frozen primary"). Left unchanged this step to keep the fix scoped to the audit's named target (x2/RESULTS + LESSON 21).
  Optional one-phrase follow-up if the record should read identically everywhere.
- next: none. T-005 (X2 forward spec) is now ready.

### T-005 X2 forward spec
- status: blocked | owner: operator
- progress (2026-11-13): wrote and froze BASE/x2/FORWARD-X2.md (sha256 f709b372, signature x2/FORWARD-X2.md.signature,
  signed before any 2026 benchmark join). It applies the frozen DESIGN (sha256 e6e8fa64) verbatim through x2/common.py.
  Framed as a forward READ, not a money gate: X2 is already FAIL / no survivor, so the read can only move confidence in
  the X-A company trait. Named the latent issue: SMAL11 steps about 0.72x over the 2026-10-23..10-26 weekend (open
  135.00 -> 96.25), a corporate action on the ETF that common.py reads raw in the benchmark leg and the SMAL11
  portfolio. The spec adds one benchmark-only cleaning step (rescale pre-ex opens by a factor f sourced from the B3
  record, read from x2/smal11_ca_2026.json at run time) and explains why it is not LESSON 21 tuning (benchmark total
  return, DESIGN rule 4; not the signal; named before the join; number from evidence). Decision D-004.
  Forward windows: 2025-Q4 (F 2026-04-06), 2026-Q1 (F 2026-05-20), 2026-Q2 (F 2026-08-19, spans the SMAL11 action),
  2026-Q3 (F about 2026-11-18). Prices on disk end 2026-11-04, so only windows 1-2 are scoreable now and neither
  crosses the action.
- progress (2026-11-13, windows 1-2 scored): built BASE/x2/forward_x2.py (reuses x2/common.py verbatim) and scored the
  two out-of-sample seasons 2025-Q4 (F 2026-04-06) and 2026-Q1 (F 2026-05-20). One new ledger row X2-fwd-2026-w1w2,
  180 events, 98 companies. The forward does NOT support X-A: the search between-company Spearman of 0.44 does not
  reproduce (forward between -0.0006 over 82 companies), pooled rho -0.0861 (block p 0.8626, both windows negative),
  and the top-quartile long leg (R$ 76,396) finished below the full universe (78,729) and SMAL11 (84,109). Two seasons,
  FM undefined, so it lowers confidence in X-A but is not a standalone refutation (spec Limit 1). X2 stays FAIL / no
  survivor. smal11_ca_2026.json absent and not load-bearing (both windows end before the 2026-10-26 ex-date). Decision
  D-005. Files: x2/forward_x2.py, x2/results_forward_x2.json, x2/FORWARD-X2-RESULTS.md.
- next (owner: operator): windows 3-4 need a B3 COTAHIST download (hard stop). Download COTAHIST past each F_next
  (window 3 through about 2026-11-18, window 4 through about 2027-04), re-parse SMAL11 into deep-research/px_etf.parquet
  over the same extension, and build x2/smal11_ca_2026.json from the SMAL11 2026-10-26 corporate-action record (fields
  ex_date, factor, kind, source). When the files exist, flip T-005 back to owner: agent and re-run forward_x2.py with
  f_last extended to score window 3 (and window 4 when its prices arrive). Exact ask: "Please download COTAHIST through
  about 2026-11-18 (window 3) and re-parse SMAL11 into px_etf.parquet, and confirm the SMAL11 2026-10-26 corporate
  action (ex-date, factor) for x2/smal11_ca_2026.json."

### T-006 Deep research: 8 new dossiers (paper only)
- status: done (2026-11-14) | owner: agent
- files: DR/shortlist_2026-11-10.csv, DR/DOSSIER-TEMPLATE.md, DR/LEDGER.csv
- progress (2026-11-13): SYNE3 done (1 of 8). Decision AVOID, p_beat 40, ref R$ 2,93. Dossier DR/dossiers/SYNE3.md,
  one new ledger row (2026-11-13T09:25:00Z, sha256 6cd6efaf). Finding: the screen's cheap consolidated EV/EBIT (4,6x) is a consolidation mirage —
  53% of equity (R$ 772,5 mi) and 24% of 12m net income belong to SPE minorities; on owner figures P/VPA 0,64x, P/L
  8,2x. SYN is a shrinking commercial-RE vehicle (ex-CCP) returning capital via dividends + capital reductions,
  controlled ~58% by the Horn/Krakowiak group. PGFN ~0, CEIS/CNEP clean, Deloitte unqualified. 12m total return
  -32,2% vs SMAL11 -13,6%.
- progress (2026-11-13): POSI3 done (2 of 8). Decision AVOID, p_beat 43, ref R$ 3,17. Dossier DR/dossiers/POSI3.md
  (sha256 f32cc44a), one new ledger row (2026-11-14T02:22:37Z UTC). Finding: a cheap EV/EBIT (4,45x) hides the
  leverage — gross debt R$ 1.175,6 mi, net debt R$ 685,8 mi, financial expense (R$ 222,5 mi TTM) eats 87% of EBIT
  (R$ 255,0 mi), so net income is R$ 12,9 mi TTM and FCF is negative; the equity is a rate/FX-levered stub (43% USD
  debt, coverage 1,15x) on a low-margin hardware maker that bought Algar Tech in 2024. NOT the SYNE3 class (minority
  interest ~0). Minor family of its own (NOTES): compute interest coverage (DRE 3.06 vs 3.05) before calling any
  EBIT/EV or CFO/EV screen name cheap. Also found a DATA break at 2026-10-26 (market-wide step in px.parquet, SMAL11
  -28%, 187/342 names -15%+) — logged in NOTES + DECISIONS D-006; affects the 12-month scoring. PGFN only R$ 10 mi
  guaranteed, CEIS/CNEP clean, Deloitte unqualified, no going concern, no dilution.
- progress (2026-11-14): ALPK3 done (3 of 8). Decision AVOID, p_beat 45, ref R$ 3,61. Dossier dossiers/ALPK3.md
  (sha256 789a0187), one new ledger row (2026-11-14T03:25:06Z). Finding: Estapar is the POSI3 leverage class, NOT the
  SYNE3 minority mirage (minority equity 2,4%, checked as instructed). The CFO/EV screen signal that shortlisted it
  (rank 2, CFO TTM/EV 28,8%) is gross of interest — Estapar classifies interest paid in financing, so the R$ 573,5 mi
  CFO is before ~R$ 271 mi/yr of interest; after interest + R$ 239 mi capex the cash to equity is thin, matching net
  income R$ 33 mi TTM and interest coverage ~1,2x. All-BRL debt (no FX, unlike POSI). It IS a deleveraging turnaround
  (net income -224 in 2021 to +33 TTM, revenue +14%/yr) and beat SMAL11 over 12m (-10,9% vs -13,6%), hence p_beat at
  the top of the 41-45% band. Dec-2025 capital reduction (654,8->225,0) was loss-absorption, no cash, no dilution.
  Flags: free-float-minimum proceeding, auditor change (2024), arbitration (2025), BTG-fund control. Decision D-007.
- progress (2026-11-14): COCE5 done (4 of 8). Decision AVOID, p_beat 45, ref R$ 27,85. Dossier dossiers/COCE5.md
  (sha256 a77d9bfb), one new ledger row (2026-11-14T04:23:22Z). Finding: Coelce/Enel Ceará is a regulated single-company
  distribution concession, INDIVIDUAL statements only (no consolidated in CVM open data, hence basis=ind), so the SYNE3
  minority check is N/A by construction. It PASSES the ALPK3 IAS 7 check (interest paid in operating every year,
  financing 0.0, so CFO TTM 1.721,7 is net of ~487 mi interest + tax). But a different cash trap replaces it: capex TTM
  2.234,5 > CFO, so FCF is negative (-512,8), funded by rising debt (net debt 3,44bi 2021 -> 6,75bi now). Interest
  coverage 1,71x net / 1,38x gross, net debt/EBIT 3,5x, FX only 6,8% of debt. New lessons: (a) for a concession on a
  CFO/EV screen, after the IAS 7 check ALWAYS subtract capex — a mandated-investment concession can pass the interest
  check and still have negative free cash; (b) DILUTION the screen missed — shares 77,855 mi (2021-24) -> 86,302 mi
  (+10,8%) in 2025 via a cash capital increase, universe x_dilution=False is wrong; (c) Enel overhang (98% of ON, 23,55%
  float all in PN, illiquid R$0,25mi/day) = two-sided OPA risk on a 0,41x book discount; (d) SUDENE 75% IRPJ benefit
  drives the low P/L (3,6x) and low tax. COCE5 beat SMAL11 over 12m (-4,4% vs -13,6%), best of the cluster. PGFN
  R$102,7mi all Garantia, CEIS/CNEP clean, auditor KPMG -> Forvis Mazars, Sem Ressalva. Decision D-008.
- progress (2026-11-14): TRIS3 done (5 of 8). Decision AVOID, p_beat 48, ref R$ 4,23. Dossier dossiers/TRIS3.md
  (sha256 d66a740e), one new ledger row (2026-11-14T05:24:17Z). Finding: the FIRST non-trap name of the wave. The SYNE3
  minority check CLEARED despite 93 group roots (2.03.09 = R$ 6,1 mi = 0,4% of equity, income 4,4% of 2025 NI; Trisul
  consolidates mostly wholly-owned SPEs, so P/VPA 0,65x is real). A real profitable (ROE 12,4%) growing homebuilder at
  0,65x book, 5,2x earnings, net debt/EBIT 2,2x, positive FCF; passes IAS 7 (interest R$ 198,1 mi in operating) and,
  unlike COCE5, capex is immaterial so the capex trap does not apply. Two reusable findings (NOTES, D-009): (a) a 30%
  BONUS ISSUE in Dec-2025 (shares 186,617,538 -> 242,609,641) that px.parquet does not adjust (fatcot 1) makes the raw
  -43,8% 12m price return a trap — the -23,4% drop on 2025-12-15 is the ex-bonus date; bonus-adjusted it is -27,0% and
  with the ~R$ 203 mi Q4-2025 cash distribution the total return is ~-13%, in line with SMAL11 (-13,6%). Read FRE
  capital_social for a bonus/split before reading a sharp one-day drop as a loss (the BLAU3 lesson). (b) the one CEIS
  "hit" (NUTRISUL, root 05932160) is a substring false positive outside the 93 roots. Held at 48 (above the band, top of
  the wave) for quality+real-cheapness+not-a-trap, below 50 by the no-edge rule (Selic/credit-cycle return, 1S26 margin
  compression, Selic-high financial income, valuation mid its cyclical range). PGFN ~0, BDO Sem Ressalva, Cury/Sayeg
  control with Tarpon minority. Decision D-009.
- progress (2026-11-14): ETER3 done (6 of 8). Decision AVOID, p_beat 41, ref R$ 2,90. Dossier dossiers/ETER3.md
  (sha256 afd3f068), one new ledger row (2026-11-14T07:23:17Z). Finding: ETER3 stacks every trap of the wave. It
  shortlisted on CFO/EV (rank 6, 22,3%), the ALPK3/COCE5 class, and the signal fails BOTH checks — the CFO TTM R$ 76,0
  mi is gross of most interest (only R$ 1,9 mi "juros pagos" in operating vs R$ 23,8 mi financial expense; the rest
  capitalized or in the gross financing rollover), and after capex R$ 75,9 mi the FCF is ~R$ 0,1 mi (FCF/EV ~0%). Plus
  the POSI3 FX leverage (60% of debt in USD, R$ 108,8 of 181,6 mi) on a collapsing EBIT (345,6 in 2021 -> 38-52 TTM;
  NI 269,4 -> 30,5), coverage 1,6-2,2x. The SYNE3 minority check CLEARED (2.03.09 ~R$ 0,0, real consolidation, P/VPA
  0,21x is real — deepest discount of the wave). Three reusable findings (NOTES, D-010): (a) the screen's
  x_recovery_or_liquidation=False MISSED the asbestos-driven recuperacao judicial — SAMA mines/sells chrysotile
  (STF-banned 2017, Goias export-only), RJ filed 2018, labor-class creditor assemblies still in Apr/May 2024 (IPE),
  while the cad shows FASE OPERACIONAL; read IPE for creditor assemblies before trusting x_recovery=False. (b) EBIT-TTM
  restatement (LESSON 20 cousin): screen EBIT 38,3 uses the 2026 ITR's restated H1'25 comparative (32,9) vs the
  original 19,5 (=51,7); report both. (c) a CEIS "hit" on subsidiary root 02014622 is a CPF/CNPJ collision (a person's
  CPF 02014622736), LESSON 18. ETER3 is the worst 12m relative of the wave (-31,3% price vs SMAL11 -13,6%, no bonus
  artifact — real loss), illiquid (R$ 0,41 mi/day), dividend shrinking (44 -> 5 mi). Control dispersed (D+1 FIA ~27%,
  Luiz Barsi ~5%), auditor changed to RSM Brasil ~2024, PGFN R$ 12,4 mi all Garantia/suspended, CEIS/CNEP clean, Sem
  Ressalva. Held at 41 (band floor, above SYNE3 40) for the deep real discount + debt-light balance + dividend, kept at
  the floor by the stacked traps + asbestos/RJ tail + worst 12m relative. Decision D-010.
- progress (2026-11-14): HBRE3 done (7 of 8). Decision AVOID, p_beat 38, ref R$ 1,79. Dossier dossiers/HBRE3.md
  (sha256 316538bd), one new ledger row (2026-11-14T08:25:10Z). Finding: the screen measured a company that changed form
  days before the reference date — HBR Realty won the OPA de permuta of Helbor (HBOR3) on 2026-10-28, acquiring 83,16%
  of the homebuilder paying in its own shares (issued 90.776.347 new shares, settled 2026-11-09), so the share count
  nearly DOUBLED (103,2 -> ~194,0 mi) and HBR now consolidates Helbor's debt; every per-share and EV number from the
  2026-09-30 ITR is stale (cousin of LESSON 20/17, more severe — a changed entity). HBR is also the SYNE3 mirage,
  confirmed NOT cleared (minority 2.03.09 = 33% of equity, 67% of consolidated NI TTM), with half the EBIT being
  non-cash fair-value revaluation of investment property (R$ 185,7 of 378,0 mi), recurring EBIT ex-FV (192,3) below the
  financial expense (222,0; coverage 0,87x), CFO gross of interest (ALPK3, interest R$ 180,6 mi in financing 6.03.10/11),
  and extreme leverage (EV 90% debt). All-BRL debt (passes the POSI3 FX check). Worst 12m relative of the wave by far
  (-60,5% vs SMAL11 -13,6%, no bonus artifact). Used one public source (OPA terms/result), allowed. p_beat 38 is below
  the 41-45 band and below the prior floor (SYNE3 40): the weakest name of the wave on fundamentals, held 2-3 points
  below the floor (not lower) by the deepest discount (0,105x controller book) + Selic optionality + an un-measurable
  post-merger value. PGFN zero all dumps (parse confirmed), CEIS/CNEP clean, BDO Sem Ressalva, Borenstein family control.
  Decision D-011.
- progress (2026-11-14): MTRE3 done (8 of 8, LAST of the wave). Decision AVOID, p_beat 45, ref R$ 3,01. Dossier
  dossiers/MTRE3.md (sha256 d91f0851), one new ledger row (2026-11-14T09:20:55Z). Finding: the SYNE3 minority check
  gives a SPLIT result, and the split is the finding — minority is only 4,5% of equity (BPP 2.03.09 = R$ 48,6 of
  1.073,8 mi) but 34% of consolidated NI TTM (DRE 3.11.02 = R$ 33,4 of 99,0 mi; 31% in 2025), real cash out (DFC 6.03
  dividends to non-controllers R$ 27,5 mi 2025). So the book discount is REAL (P/VPA controllers 0,31x, the deepest
  of the non-trap names) but the EBIT/consolidated-P/L multiples overstate what the common holder captures (P/L
  controllers 4,85x, ROE 6,4%). A "partial mirage": real on book, parcial on earnings. New NOTES rule: run the minority
  check on BOTH legs (equity 2.03.09 AND income 3.11.02). Otherwise MTRE passes every inherited check (IAS 7 interest in
  operating, no capex trap, no fair-value trap, all-BRL debt, no dilution, no M&A staleness after the HBRE3 IPE check,
  PGFN ~nil, CEIS/CNEP clean, EY unchanged, Sem Ressalva). Drags vs TRIS: ROE half (6,4% vs 12,4%), net debt/EBIT 4,5x
  (highest of the shortlist). 12m price -16,9% (3.62->3.01, no bonus artifact), roughly in line with SMAL11. Decision
  D-012. The T-006 wave (8 dossiers: SYNE3, POSI3, ALPK3, COCE5, TRIS3, ETER3, HBRE3, MTRE3) is now COMPLETE, all AVOID.
- next: none. The wave is complete. T-007 (Q3 updates of the 7 dossiers) is ready; the idea queue P-001 is ready when
  no scored task remains. Next run should take T-007 (first ready agent task after this one closes).

### T-007 Deep research: Q3 updates of the 7 dossiers
- status: done (2026-11-17, 7 of 7) | owner: agent
- progress (2026-11-14): the structured open-data 3T26 is not published yet for any of the 7 names. A fresh download
  of the CVM ITR 2026 accumulator (itr_cia_aberta_2026.zip) has server last-modified 2026-11-08 and newest DT_RECEB
  2026-11-07. All 7 names (CSUD3, DEXP3, TECN3, VITT3, EUCA4, BLAU3, RSUL4) show only DT_REFER 2026-03-31 and
  2026-06-30 in it; the global count of 2026-09-30 rows the 7 need is 0 (positive control passed: DEXP3 present, grep
  works). The names filed 3T26 on RAD on 11-10 or later, after the 11-08 batch. By rule 8 / LESSON 11 I did NOT parse
  the RAD/ENET document to front-run the structured file (it would also break comparability with the CSV-schema
  baseline). Decision D-013. Added the latency fact to deep-research/NOTES.md. Downloaded zips kept in
  deep-research/dossiers/scratch-DEXP3/q3 (stale 11-08 batch) with a README.
- progress (2026-11-17, gate open + RSUL4 done): re-checked the ITR 2026 accumulator (C-012): server last-modified
  2026-11-15 (past 11-08) and all 7 names now show DT_REFER 2026-09-30 (593 rows globally, DEXP3 control present).
  Flipped to ready (D-028). Did the first name, RSUL4, chosen as the highest-value update (WATCH closest to the fence,
  p_beat 47, and the 3T26 ITR is its explicit BUY/AVOID gate; TECN3 already had 3T26 from the RI PDF). Read the 3T26
  from the STRUCTURED CVM ITR (rule 8 / LESSON 11), cross-checked against the dossier (3T25 EBIT 29.6 matched exactly).
  Result: RSUL4 WATCH -> BUY, p_beat 47 -> 55 (D-029). The pre-registered BUY trigger (3T26 receita >=115 and EBIT
  >=25) was met on clean numbers (119.9 ; 25.8), net cash rose to 50.0, falsifiable claim 1 (margin >=18%) holds;
  caveat: EBIT -12.8% YoY and weak CFO. One new DR/LEDGER.csv row appended (no old row edited). Dossier updated
  (dated banner + section 11, new sha256 2a7839fd); original 2026-11-10 read preserved. Scripts/numbers in
  deep-research/dossiers/scratch-RSUL4/q3/. Fresh ITR + IPE zips (batch 2026-11-15) in scratch-DEXP3/q3.
- progress (2026-11-17, DEXP3 done): second name. Read the 3T26 from the STRUCTURED CVM ITR (rule 8 / LESSON 11,
  batch 2026-11-15, HEAD-checked 2026-11-17 no newer batch). Three cross-checks pass exactly (1S26 847,2/116,5;
  1S25 1.200,5/144,2; Dec/25 net debt -102,4). Result: DEXP3 WATCH held, p_beat 45 -> 48 (D-030). The structured Q3
  confirms an operational recovery (receita -1,9% YoY after 1S26 -29%, EBIT +17,8% in the quarter, gross margin up,
  net cash grew to 141,5, 9M CFO 111,2), which raises confidence in the WATCH->BUY path and cushions the litigation
  tail. But NOT a BUY: both decision gates are footnote/news-gated and unreadable from structured data -- the
  "Incentivo Fiscal" per-quarter line (the literal BUY trigger / claim 1) is DFP nota 2.1(d), and the criminal /
  Lei 14.789 tail (AVOID trigger) lives in Fato Relevante + news; fresh IPE (to ~11-14) has no new material filing.
  One new DR/LEDGER.csv row appended (no old row edited). Dossier updated (dated banner + section 11, new sha256
  27947f03); original 2026-11-10 read preserved. Scripts/numbers in deep-research/dossiers/scratch-DEXP3/q3/dexp3work/.
- progress (2026-11-17, VITT3 done): third name, and the first Q3 decision flip to AVOID. Read the 3T26 from the
  STRUCTURED CVM ITR (rule 8 / LESSON 11, batch 2026-11-15, HEAD-checked 2026-11-17 no newer batch). Three
  cross-checks pass exact (9M25 receita 561,8 / bruto 160,9 = margem 28,6%; 3T25 receita 325,0). Result: VITT3
  WATCH (bias AVOID) -> AVOID, p_beat 42 -> 40 (D-031). Unlike DEXP3, the decision gate is READABLE from structured
  data: the dossier's pre-registered AVOID trigger (3T26 EBIT < R$50 mi) fired -- reported EBIT 44,3 and
  ex-impairment 49,4 both below the floor, and the BUY arm (clean EBIT >= 60) is unreachable. The miss is
  volume-driven (receita -13,3% YoY) while margins rose (gross 33,1% vs 32,2%). Falsifiable claim 1 (9M26 gross
  margin >= 28,6%) narrowly falsified (28,2%). 9M CFO fell 43% (60,2 vs 106,1) and net debt crept up (157,5 vs
  Dec/25 151,6 on the ITR with-leasing basis), weakening claim 2; claim 3 is footnote-gated (unresolved). Fresh IPE
  (to ~11-14): only the routine 3T26 package, no new Fato Relevante/JCP/debt/governance event. One new DR/LEDGER.csv
  row appended (no old row edited). Dossier updated (dated banner + section 11, new sha256 1a857d44); original
  2026-11-10 read preserved. Scripts/numbers in deep-research/dossiers/scratch-VITT3/q3/vitt3work/.
- progress (2026-11-17, EUCA4 done): fourth name, second flip to AVOID. Read the 3T26 from the STRUCTURED CVM ITR
  (rule 8 / LESSON 11, con, max VERSAO, batch 2026-11-15, HEAD-checked 2026-11-17 no newer batch: last-modified
  2026-11-15, content-length 28783604). EUCA4 is an agribusiness name, so the decision metric subtracts the
  biological fair-value line (3.02.01) from EBIT (3.05). Three cross-checks pass EXACT (3T25 EBIT ex-bio 111,7 =
  claim 1 baseline; JCP payable 2.01.05.02.01 = 93,0 = 30/06/2026; 9M25 receita 2.327,1 < FY2025 3.104). Result:
  EUCA4 WATCH -> AVOID, p_beat 42 -> 40 (D-032). The pre-registered BUY trigger (claim 1: 3T26 EBIT ex-bio >= R$85
  mi) FAILED: it came R$72,6 mi, below 2T26 (79,2) and far below 3T25 (111,7). A margin squeeze (gross margin 31,7%
  vs 36,9%) even though revenue grew +3,3% YoY -- the feared tariff effect (first full quarter at 37,5%). The other
  two BUY-gate arms did not fire: no BTG block sale (fresh IPE to ~2026-11-14 shows only the routine 3T26 package),
  and the 2S26 free-cash arm is not yet readable (needs DFP 2026). Honest counter-point on record: 9M cumulative
  EBIT ex-bio is slightly UP YoY (342,2 vs 324,2) and net debt fell R$108 over 9M (577,8 -> 469,9) -- not a
  collapse, a soft tariff quarter, so p_beat floored at 40 not lower. One new DR/LEDGER.csv row appended (no old row
  edited). Dossier updated (dated banner + section 11, new sha256 99e75729); original 2026-11-10 read preserved.
  Scripts/numbers in deep-research/dossiers/scratch-EUCA4/q3/euca4work/.
- progress (2026-11-17, CSUD3 done): fifth name. Read the 3T26 from the STRUCTURED CVM ITR (rule 8 / LESSON 11,
  consolidated from the shared batch 2026-11-15; individual DRE extracted from the same-batch zip itr_2026_1117.zip;
  HEAD-checked 2026-11-17 no newer batch). Five cross-checks pass (3T25 EBIT con 30,5 vs 30,4; 3T25 lucro 23,8 exact;
  1S26 equity-method ind -21,7 vs CSU Intl -22,5; net debt 30/06 67,9 and 31/12 47,9 both exact). Result: CSUD3 AVOID
  held, p_beat 38 -> 37 (D-033). The 3T26 confirms the bear thesis across the board and no flip-gate fired. Claim 1
  (US loss >= 8/qtr) holds via PROXY: the US-specific equity-method figure is note 7 (not structured), so I read the
  total individual equity-method line (3.04.06) -10,1 3T26, -31,8 9M26 vs -15,9 9M25 (US drag ~doubled YoY), with the
  1S26 reconciliation (-21,7 total vs -22,5 US) showing it is a tight proxy; D-030 discipline, not flipped on the
  proxy. Claim 2 (free cash after leases < 30 in 2026) on track to hold: 9M26 CFO 87,9 (-32% YoY), capex 66,7, lease
  27,7 -> free cash -6,6 (negative; +1,0 at 1S26). Claim 3 (remuneration) pending the 2027 AGO. Readable financials:
  revenue +13,4% YoY, gross margin up (42,5% vs 40,2%), but EBIT down (-3,3% qtr, -7,8% 9M) on G&A +32,6%, net debt
  still rising to 74,5. p_beat floored at 37 (not lower) by the real top-line strength and the already-priced cheap
  multiple; a checkpoint quarter, the decision gates are the DFP 2026 and the 2027 AGO. Fresh IPE (to ~11-14) only the
  3T26 package. One new DR/LEDGER.csv row appended (no old row edited). Dossier updated (dated banner + section 11,
  new sha256 8fe870ce); original 2026-11-10 read preserved. Scripts/numbers in
  deep-research/dossiers/scratch-CSUD3/q3/csud3work/.
- progress (2026-11-17, BLAU3 done): sixth name. Read the 3T26 from the STRUCTURED CVM ITR (rule 8 / LESSON 11,
  shared con batch 2026-11-15, HEAD-checked 2026-11-17 no newer batch: last-modified 15 Nov 2026 10:48:31 GMT,
  content-length 28783604). BLAU3 reports consolidated, max VERSAO 1 (no restatement). Four cross-checks pass EXACT
  (3T25 receita 475,2 / EBIT 91,6 / lucro 105,5; net debt 30/06/26 -31,8). Result: BLAU3 AVOID held, p_beat 42 -> 44
  (D-034). The 3T26 is a real operational recovery -- receita +6,6% YoY, gross margin +2,6 p.p. (43,2%), EBIT +17,7%
  YoY (107,8 vs 91,6), EBIT margin +2,0 p.p., net cash +R$ 35,8 mi in the quarter (-31,8 -> -67,6) -- the first clean
  YoY EBIT-growth quarter against the dossier's EBIT-decline thesis, so +2. But AVOID held (not flipped, not +3):
  neither BUY trigger is readable from structured data. Claim 1 (CFO 2026 ex-cessao > capex) is DFP-2026 + footnote
  gated -- the 9M26 free cash +162,8 passes 150 on the surface but the 3rd R$ 50 mi receivables cessao (approved to
  30/09, Ata 2026-09-29) does not come out of structured data, so the strong 3T26 CFO (~186,8) is not provably
  organic (exactly flag 2). Claim 2 (EBITDA recorrente 2S26 > 240) needs the 4T26 (3T26 EBITDA ~128,2). Claim 3 (P&D
  -> revenue) holds: fresh IPE (to ~2026-11-10) shows only the routine 3T26 package since 2026-11-04, no Anvisa
  pembrolizumabe event. Counter-points on record: quarterly profit FELL YoY (69,0 vs 105,5, Prothya one-off gone),
  9M26 EBIT still below 9M25, and the free-float / dividend-payable / dividend-tax / capitalized-P&D overhangs are
  unchanged -- so +2 not +3 (D-030 discipline: no proxy flip on a footnote gate). One new DR/LEDGER.csv row appended
  (no old row edited). Dossier updated (dated banner + section 11, new sha256 6ce61525); original 2026-11-10 read
  preserved. Scripts/numbers in deep-research/dossiers/scratch-BLAU3/q3/blau3work/.
- progress (2026-11-17, TECN3 done): seventh and LAST name, which CLOSES the wave. TECN3 is the only first-wave
  name whose 3T26 was already in the dossier (read from the RI PDF on 2026-11-10), so this is a PDF-vs-structured
  RECONCILIATION, not a first read. Read the 3T26 from the STRUCTURED CVM ITR (rule 8 / LESSON 11, shared con batch
  2026-11-15, HEAD-checked 2026-11-17: Last-Modified 15 Nov 2026 10:48:31 GMT, content-length 28783604, no newer
  batch). TECN3 reports consolidated, max VERSAO 1 (no restatement). Every PDF-sourced number reconciles EXACT
  (C-012): receita a/a 3T26 +12,1%, gross margin 3T26 +2,9 p.p., TTM receita 503,1 / EBIT 110,8 / lucro 128,4
  (dossier 503,1 / 110,9 / 128,4), net debt 30/09/26 -0,5 and 31/12/25 8,7, inventory 194,5, CFO 9M26 66,3,
  buybacks 9M26 27,7. Result: TECN3 WATCH held, p_beat 50 -> 50 (D-035). Unlike the other six (where the structured
  3T26 was NEW data), TECN3's 3T26 was already priced into the 50, so a reconciliation that matches confirms the
  basis of the estimate -- it does not add information, and bumping would double-count the 3T26 quarter. The decisive
  gate (a SEFAZ-AM decree renewing the additional ICMS credit by 31/12/2026) is a state act, outside the structured
  file, still open; the readable financials support the direction of claims 2 and 3 but neither is decidable before
  the DFP 2026 (~Mar 2027). Fresh IPE (to ~2026-11-14) shows only the routine 3T26 package + a 2026-11-09 Fato
  Relevante on treasury-share cancellation + a new buyback (already in the dossier). One new DR/LEDGER.csv row
  appended (no old row edited; prior TECN3.md sha 027f6659 -> 8467f0b7). Dossier updated (dated banner + section 11);
  original 2026-11-10 read preserved. Scripts/numbers in deep-research/dossiers/scratch-TECN3/q3/tecn3work/.
- next: none. T-007 is DONE -- all 7 first-wave Q3 updates complete (RSUL4 BUY, DEXP3 WATCH, VITT3 AVOID, EUCA4
  AVOID, CSUD3 AVOID, BLAU3 AVOID, TECN3 WATCH). The next ready agent task is T-013 (I1 debenture-meeting thesis),
  which is the one thesis currently in flight. Do NOT start P-001 while T-013 is open (one-thesis rule).

### T-012 E14 restatement-event drift test (new thesis)
- status: done (2026-11-16) | owner: agent | holdout: locked
- source: picked 2026-11-15 from the P-001 idea queue, catalog id E14 (DECISIONS-LOG D-019).
- thesis: a financial-statement re-presentation (ITR or DFP index row with VERSAO >= 2), dated at that version's own
  DT_RECEB, predicts the stock's forward total return vs BOVA11 over a short horizon (post-event drift), small and mid
  caps. The date is point-in-time clean (the index keeps every version). It is a timing event, not a company-trait
  level, so it is not the B1/B2/J9/X1 failure mode. The raw files are already on disk (cvm-cache/itr/, and the DFP
  index), and the search prices 2023-2025 are on disk, so no operator download is needed for the search.
- progress (2026-11-15): confirmed the ITR index on disk carries VERSAO and DT_RECEB (header
  CNPJ_CIA;DT_REFER;VERSAO;DENOM_CIA;CD_CVM;CATEG_DOC;ID_DOC;DT_RECEB;LINK_DOC, years 2020-2026). The 2024 ITR index
  has 238 docs at version 2, 38 at 3, 8 at 4, 2 at 5, 1 at 6. No signal was joined with a return. No fish.score ran.
- progress (2026-11-15, full event set verified): wrote BASE/e14/characterize_events.py and BASE/e14/EVENT-SET.md
  (output e14/event_set.json). Read all 7 ITR index years (15,697 rows), built the restatement event set (a filing
  version >= 2, dated at its own DT_RECEB), filtered by DT_RECEB in the 2023-2025 price window. Full set: 771 events,
  340 companies (v2 630, v3 99, v4 28, v5 10, v6 4). Listed subset (217 J9 roots): 243 events, 119 companies, 139
  dates. Three findings fix the prereg. (1) A clerical-refiling filter is mandatory and binding: the listed median lag
  from the original filing is only 2 days, so ~half the events are a re-filing within 2 days; a lag threshold of 7 to
  14 days keeps 87 to 98 events. (2) LESSON 13 collisions are present: 17 companies restated more than one quarter on
  one day (43 events), so the event must be keyed (root, event_date) and deduped (217 distinct company-days before the
  clerical filter, order of ~85-95 after it). (3) The DFP plain index is NOT on disk; the E14 search is pinned to ITR
  only (D-020). Universe: no broad tradeable universe beyond J9 is on disk (universe.csv 10 names, deep-research
  universe 38), so the prereg reuses the J9 listed roots (returns + fundamentals attached, point-in-time, as X1 did).
  No signal joined a return. No fish.score ran. No frozen artifact, no holdout touched. Decision D-020.
- progress (2026-11-16, prereg SIGNED): wrote and froze BASE/PREREG-E14-restatement-event.md (sha256
  0e4f8a16...61d6, snapshot prereg_snapshots/0e4f8a16...d6.md per LESSON 19, signature with signed_at_utc
  2026-11-16T03:19:49Z), signed before any join of the event with a return (0 E14 ledger rows, verified; holdout
  untouched). Two on-disk facts verified first (C-012) and they shaped the design: (1) the ITR account files keep only
  the LATEST version per (CNPJ, DT_REFER) (TECN3's restated 2024-09-30 shows VERSAO 2 only in the 2024 ITR zip,
  LESSON 17), so the faithful value-change severity is NOT recoverable from cheap on-disk data; (2) the daily price +
  BOVA11 infra (b1/px_acn.parquet with fatcot, b2/px_acn_holdout.parquet locked) supports 21-day abnormal returns from
  arbitrary event dates. Pins: event = ITR version >= 2 at its DT_RECEB, deduped to one (root, event_date); clerical
  filter drops lag <= 14 calendar days (pinned on the mechanism, N=0/7 report-only); universe = 217 J9 roots, no size
  cut (large-cap drop report-only); window 21 trading days (63 report-only), abnormal vs BOVA11, price-only in search
  (fatcot-adjusted, marked, LESSON 6), total-return in holdout; signal = -version_count, one-sided (lag is a two-sided
  report-only gradient; direction ambiguous); null = company-block permutation via fish.score, bucketing+dedup fixed in
  BUILD-E14 before the join (LESSONS 3,13,14), FM dropped (sparse months); only E14-primary survivor-eligible;
  PASS = p_block<0.01, rho>0, same sign each year, holds w/o top company, >=50 kept events; holdout 2021-2022 locked,
  after a search PASS only. Honest limit: fish.score tests a severity gradient, not the binary mean-drift, and the panel
  is sparse, so INCONCLUSIVE is likely and acceptable. Decision D-021. No frozen artifact / ledger / holdout touched.
- progress (2026-11-16, BUILD-E14 dated): wrote and dated BASE/e14/BUILD-E14.md, the construction-decisions doc
  (the j9/DECISIONS.md and x1/BUILD-X1.md analog), before any code and before any join of the event with a return
  (LESSON 21). Decision D-022. The null period bucket is the calendar MONTH "%Y-%m" of the event date, with multi-event
  company-months folded to one row per (root, month) keeping the latest DT_RECEB (the B1 precedent, reused verbatim).
  Quarter bucket weighed and rejected (departs from precedent, non-native fish format, chases null power after the
  PREREG accepted low power). Fixed the clerical(lag<=14)-then-(root,date)-then-month-fold order, the lag/severity
  computation, the b1 ticker + 21/80%/R$200k liquidity rule (the frozen PREREG numbers = the B1 constants, NOT the x2
  63-session variant), the 15% spike guard (b1 default, LESSON 6 class), and all missing-input counters. Verified on
  disk (C-012): 217 J9 roots (universe), FCA 2023-2025, b1/px_acn.parquet BOVA11 present (749 rows) over 2023-01-02..
  2025-12-30, SMAL11 absent (not needed). Pinned a material counted drop: b1 prices end 2025-12-30, so events whose
  entry + 21 trading days run past that date have no complete window and drop; this lowers the kept count toward the
  50-event floor (handled by the INCONCLUSIVE verdict). No fish.score ran. No frozen PREREG/SURVIVORS/ledger row/holdout
  touched. The 6 h agent-work cap started at the signature (2026-11-16T03:19:49Z).
- progress (2026-11-16, panel built + verified): wrote BASE/e14/build_e14.py (BUILD-E14 sections B, C, D) and ran it.
  It joins the event with the 21-day return but calls NO fish.score and reads NO holdout. Output e14/events_e14.csv
  (68 post-fold events, drop_reason on the 10 non-scoreable) and e14/build_e14_counts.json. Verified (C-012):
  (1) reconciliation against the independently-run event_set.json is all-pass (243 listed VERSAO>=2 in-window, v2 212 /
  v3 27 / v4 4; clerical keep at lag>14 = 87; all-company 771). (2) every (root, month) key unique across all 68 events
  and the 58 scoreable rows (fish.block_p will not raise, LESSON 13), asserted in code. (3) hand-check root 24230275 on
  2023-08-01 = 4 reps (lags 446/355/264/82, all survive), severity = max VERSAO = 3; hand-check most-liquid kept event
  ELET3 2024-08-22, entry 2024-08-23, ADV R$304.9mi, stock -2.82% / BOVA11 -3.32% / abnormal +0.49%. Counters: clerical
  dropped 156 / kept 87; 69 events after (root,date) dedup; 1 month-fold; 68 panel keys; return drops 7 liquidity /
  1 no-FCA / 1 spike / 1 end-of-calendar truncation. Panel = 58 scoreable events, 49 companies, 21 months, severity
  v2 43 / v3 14 / v4 1 (clears the 50-event floor; a count, not a result). Decision D-023: do NOT score in the same step
  that built the panel (one-shot irreversible ledger write; same-context confirmation bias; the one-step cadence and
  BUILD-E14 section I separate build from the scored run). No frozen PREREG/SURVIVORS/ledger/holdout touched.
- progress (2026-11-16, scored once): wrote BASE/e14/score_e14.py and ran it (outputs e14/results_e14.json,
  e14/RESULTS-E14.md). VERDICT FAIL (BUILD-E14 item 19), pending the mandatory fresh-context audit. The pre-registered
  signal points the WRONG way: observed Spearman of (-severity, abnormal) is -0.1819 (by year all negative
  -0.146/-0.262/-0.175, leave-top-out -0.103; the high-version subset confirms it, v>=3 mean abnormal -0.013 vs v==2
  -0.041), and item 19 FAIL fires on >=50 events (58) and rho <= 0.02. The FAIL rests on the computable rho, not on a
  null. Separate finding: the PREREG-pinned primary null (non-stratified fish.block_p, month bucket) is DEGENERATE on
  this sparse panel (41 of 49 companies have one event; permuted draws match a median of 5 pairs vs 58 observed, and
  7/2000 draws are empty and crash the un-guarded fish.spearman), so fish.score was not runnable; the stratified null
  computes (p 0.8686) but is low-freedom and report-only. Decision D-024: no E14 ledger row (fish.score non-runnable,
  and a FAIL mints no survivor), no fish.py edit (rule 7; the fish.spearman empty-input NaN guard is a separate future
  harness fix), holdout untouched. Verified: 0 E14 rows in fishing/ledger.csv, b2/px_acn_holdout.parquet mtime
  unchanged (2026-11-05). No frozen PREREG/SURVIVORS/ledger/holdout touched. Report-only (section F in RESULTS): the
  mean 21-day abnormal is -0.034 (sign test p 0.087) and event-localized (120-day placebo mean -0.006, p 1.0), a hint
  of the binary restatement-is-bad-news effect, which is NOT the severity gradient the primary tested.
- progress (2026-11-16, mandatory audit done, round 1): pinned the 9 audited files by sha256
  (audit-e14/r1/SHAS.txt, all verified intact) and ran four fresh-context auditors on the canonical axes read verbatim
  (correctness from audit-convergence, plus quant-harness/axes/ look-ahead, stats-validity, blind-replication) and a
  false-positive evaluator, each barred from the locked holdout and from writing outside its scratch dir. Recorded
  `audit-ledger record keranos-e14-restatement 1 --real 2 --latent 0 --fp 2 --repo .../e14 --budget 3` (rounds=1
  budget=3 clean_streak=0 state=CONTINUE; scoped to e14/ because keranos-x1-redflag still holds the BASE scope, the X2
  precedent). Stats ZERO; correctness and blind reproduced the FAIL bit for bit (blind rebuilt the panel from the spec
  alone: 243 -> 87 -> 69 -> 68 -> 58, rho -0.1819, event-level max |abnormal diff| 0.0); leave-one-out (company and
  month) never crosses +0.02; the degeneracy claim is confirmed (fish.spearman([],[]) raises, a guarded null gives p
  0.5868). FP evaluator real 2 / latent 0 / fp 2, none verdict-changing. The two LOW real findings: F-A a stale
  score_e14.py docstring that said INCONCLUSIVE (fixed, documentation only, sha 61d6c03b -> 3bfc0a46) and F-B the b1
  spike guard's in-window panel membership (disclosed BUILD-E14 item 16; restoring the dropped event gives rho -0.1937,
  more negative, so it suppresses not inflates; recorded, not changed, rule 7). Closed the audit at round 1 (two clean
  rounds unreachable for a frozen FAIL run; a budget extension is the operator's call, C-097). Folded the audit into
  e14/RESULTS-E14.md, recorded the E14 row in research/INDEX.md, logged D-025. Holdout untouched (FAIL, no survivor).
  Files: audit-e14/r1/{correctness,lookahead,stats,blind}/FINDINGS.md, audit-e14/r1/fp/EVAL.md, audit-e14/r1/SHAS.txt.
- next: none. T-012 (E14) is done — FAIL / no survivor / wrong-sign gradient, audit-closed, recorded in INDEX. The
  one-thesis slot is now free. Next ready agent task: T-007 (blocked until 2026-11-17), then the P-001 idea queue when
  no scored task is ready. Do NOT start P-001 in the same run that closes E14. One optional future harness fix (a new
  non-result-driven change, not a patch to this run): a NaN guard on fish.spearman for an empty permuted sample, and
  the candidate sparse-null lesson beside LESSON 14 (D-024 item 5).

### T-013 I1 debenture-holder meeting as a covenant-distress event (new thesis)
- status: done (2026-11-18) | owner: agent | holdout: locked
- source: picked 2026-11-16 from the P-001 idea queue, catalog id I1 (DECISIONS-LOG D-026).
- thesis: the filing of a debenture-holder meeting call (IPE Tipo AGDEB, Especie "Edital de Convocação"), dated at its
  Data_Entrega, predicts a negative forward abnormal return vs BOVA11 over a short horizon (post-event drift), small and
  mid caps. A convening of debenture holders signals covenant stress or a waiver/restructuring request (Beneish and
  Press 1995; Nini, Smith, Sufi 2012). It is a dated timing event, not a persistent level, so it is not the
  B1/B2/J9/X1 company-trait failure mode (LESSONS 12, 15). The IPE index and the price + BOVA11 infrastructure are on
  disk, so no operator download is needed for the search.
- progress (2026-11-16): picked I1 over I12, I7, J9/K1/J10, FRE-11/M6 and the E-group (D-026). Verified on disk (C-012,
  signal-side only, no return joined): cvm-cache/ipe/ipe_cia_aberta_2022..2026.csv carry the structured fields
  (Categoria, Tipo, Especie, Data_Entrega, Data_Referencia, Versao); AGDEB rows per year 486/529/785/825/1000
  (2022-2026), far denser than E14's 58, so the null will be powered. No signal joined a return. No fish.score ran.
  No frozen PREREG/SURVIVORS/ledger/holdout touched.
- progress (2026-11-16, event set verified): wrote BASE/i1/characterize_events.py and BASE/i1/EVENT-SET.md (output
  i1/event_set.json). Signal side only, no return joined, no fish.score, no prereg signed. Read all 5 IPE years
  (236,805 rows). Event = Categoria=Assembleia, Tipo=AGDEB, Especie="Edital de Convocação" (the forward-looking call;
  Ata/Sumário are post-meeting, confirmed from the 2024 Especie map), dated at the first-delivery Data_Entrega, window
  2023-2025. Full set 493 events / 119 companies (per year 107/170/216). Listed subset (217 J9 roots): 147
  protocol-events / 35 companies / 79 dates -> 88 (root, event_date) company-day events after dedup (denser than E14's
  58, so the company-block null is powered). Four findings fix the prereg: (1) Data_Referencia is the MEETING date,
  median 21d after Data_Entrega (144/147 positive), so date at Data_Entrega (LESSON 2) — confirmed; (2) 35 (root,date)
  pairs carry >1 protocol (one company, several debenture series on one day; max CSMG3 7, SEQL3 6), key (root,date) and
  dedup (LESSON 13); (3) the premise is confounded — the 35 companies mix distressed names (BHIA3/MBLY3 em RJ, SEQL3,
  AZUL4) with routine heavy-debenture issuers (SBSP3, ELET3, TAEE4, EQTL3, NEOE3), and the reason lives only in the PDF
  (rule 8 keeps it out), so disclose as a limit (noise biases toward the null, not a false positive); (4) moderate
  concentration (top-1 SEQL3 14.8%, top-5 42%), so pin the company-block null + leave-one-company-out (LESSONS 12, 15).
  Versions trivial (1 of 147). Decision D-027. No frozen PREREG/SURVIVORS/ledger/holdout touched.
- progress (2026-11-18, PREREG SIGNED): wrote and froze BASE/PREREG-I1-debenture-meeting-event.md (sha256
  aff8b29a...d78, snapshot prereg_snapshots/aff8b29a...d78.md per LESSON 19, signature with signed_at_utc
  2026-11-18T03:15:01Z), signed before any join of the event with a return (verified C-012: 0 I1 ledger rows, holdout
  mtime unchanged 2026-11-05, no fish.score ran). The one load-bearing design choice, owned in D-036: the I1 signal is
  binary presence, so a Spearman over call events alone is degenerate; the primary is a treatment-and-control company-
  MONTH panel over the 35 effective-universe roots (call-month signal -1, the SAME root's non-call month signal 0, so
  the one-sided drift gives a positive Spearman, the E14 -severity trick), run through fish.score with the company-block
  null. The control is the same company's own non-call months, never the 182 roots that never call -- a within-company
  panel demeans each root by its own level and reads the TIMING of a call, not a calling-vs-non-calling company trait
  (LESSONS 12, 15). Call-month entry after Data_Entrega (no look-ahead); control-month entry at the month's first
  trading day; abnormal vs BOVA11; price-only search, total-return holdout; b1 liquidity + 15% spike; PASS bar mirrors
  E14 (p_block<0.01, rho>0, same sign each year, holds w/o top company, >=50 kept CALL-MONTHS). The classic mean-CAR
  event study is report-only (the direct read of the binary drift claim), with a 120-day date-placebo. Limits disclosed:
  routine-vs-distress confound, waiver-outcome ambiguity, concentration (SEQL3 ~15%, top-5 ~42%), thin 2023. Decision
  D-036. No frozen artifact / ledger row / holdout touched.
- progress (2026-11-18, BUILD-I1 dated): wrote and dated BASE/i1/BUILD-I1.md, the construction-decisions doc (the
  e14/BUILD-E14.md, x1/BUILD-X1.md and j9/DECISIONS.md analog), before any code and before any join of a signal with a
  return (LESSON 21). Decision D-037. The one genuinely new construction, with no E14 precedent (E14 scored event rows
  only), is the treatment-and-control monthly panel (BUILD-I1 section C): one cell per effective-universe root per
  calendar month 2023-01..2025-12 (up to 35x36=1,260), a call-month if the root filed a call with Data_Entrega in that
  month (signal -1) else a control-month (signal 0), one row per (root, month) so the key is unique and fish.block_p
  never raises (LESSON 13). Pinned: call-month entry = start_idx(earliest Data_Entrega of the month) (D+1 open),
  control-month entry = first trading day of the month (bisect_left), both exit at the close of day 21, abnormal vs
  BOVA11; the same-month fold (all calls of a root in a month fold to one call-month at the earliest Data_Entrega); the
  filter order (entry -> FCA ticker of the entry year -> liquidity -> explicit end-of-calendar truncation check, prices
  end 2025-12-30 -> 15% spike or missing-price drop) with the b1 constants (SPIKE 0.15, MIN_PRESENCE 0.80, MIN_VOL
  R$200k, LOOKBACK 21), not the x2 variant; the 50-floor counts KEPT CALL-MONTHS only; the root-to-CNPJ map from the 35
  roots' own call rows. Verdict read from the returned fish.score dict (not the survivor flag; FM dropped), the E14/X1
  precedent. On-disk facts confirmed this run (C-012): 217 J9 roots, IPE 2022-2026 236,805 rows (147 listed call events,
  35 roots, 88 company-day events), b1/px_acn.parquet 749 days 2023-01-02..2025-12-30 with BOVA11 present (749 rows,
  498 codes, 264,587 rows), FCA 2023-2025 present. Verified: 0 I1 ledger rows, holdout mtime unchanged 2026-11-05, no
  fish.score ran. No frozen PREREG/SURVIVORS/ledger row/holdout touched.
- progress (2026-11-18, panel built + verified): wrote BASE/i1/build_i1.py (BUILD-I1 sections B, C, D) and ran it. It
  builds the treatment-and-control monthly panel and the 21-day abnormal returns, calls NO fish.score and reads NO
  holdout. Output i1/events_i1.csv (1,260 cells, drop_reason on the non-scoreable) and i1/build_i1_counts.json.
  Reconciliation against the independently-run event_set.json is all-pass (147 listed call protocol-events -> 88
  distinct company-days -> 68 distinct (root, month) call-months; 59 same-day protocols folded, 20 same-month call-days
  folded). The 1,260-cell grid (35 roots x 36 months) = 68 call-month cells + 1,192 control-month cells; after the fixed
  filter order 991 cells are scoreable (52 kept call-months, 939 kept control-months). Drops: liquidity 68, no-FCA 72,
  no-candidate-share 6, end-of-calendar 32, spike-or-missing-price 91, no-trading-day 0, BOVA11-missing 0. The 50
  kept-call-month floor is met (52; by year 2023 8 / 2024 20 / 2025 24, so years_same_sign is testable). Verified
  (C-012, BUILD-I1 item I.1): every (root, month) key unique across the panel and the scoreable rows (assertions pass,
  fish.block_p will not raise, LESSON 13); the IPE call-row CNPJ string matches the FCA key format for all 35 roots
  (0 miss), so BUILD item 7/13 joins correctly, no deviation; hand-checked SEQL3 2025-04 (6 protocols on 2025-04-16
  fold to one call-month, entry D+1 2025-04-17), SEQL3/CSMG3 2025-12 (fold then end-of-calendar drop), SBSP3 2024-03
  (2 distinct call-days from 3 protocols, entry D+1 2024-03-21), and a SEQL3 control month 2023-04 (entry first trading
  day 2023-04-03). One diagnostic-only label fix pre-result (the hand-check conflated protocols with distinct days;
  headline numbers identical across the two runs). Decision D-038. Verified 0 I1 rows in fishing/ledger.csv (145 total),
  holdout mtime unchanged 2026-11-05. No fish.score ran. No frozen PREREG/SURVIVORS/ledger row/holdout touched.
- progress (2026-11-18, scored once): wrote BASE/i1/score_i1.py and called fish.score(name="I1-primary", family="I1",
  returns="price-only") ONCE on the 991 kept cells (52 call-months, 939 control-months). One new fishing/ledger.csv row
  I1-primary (35 companies, 34 months). The holdout was not read. VERDICT FAIL (BUILD-I1 item 19), pending the mandatory
  fresh-context audit (rule 6). The verdict reads off the dict, not the survivor flag (FM dropped): 52 >= 50 call-months
  and p_block 0.1984 >= 0.05, so FAIL. PASS fails three ways (p_block not < 0.01; years_same_sign False: 2023 +0.0948,
  2024 -0.0687, 2025 +0.0708; rho 0.0255 does not hold without the top company SEQL3, leave-top-out 0.0064). The
  stratified null agrees (p_block_strat 0.5012). Report-only (section F): the mean 21-day call-month abnormal is
  negative (-0.0415, sign test 33/52 neg, p 0.0704) but NOT event-localized -- the 120-day date placebo is also
  negative (-0.0251, LESSONS 4/15) -- and the drift concentrates in the distressed subset (8 call-months -0.1647 vs 44
  rest -0.0191), the PREREG's routine-vs-distress confound. So a broad "any debenture-meeting call" signal is not a
  tradeable timing signal. Decision D-039. Verified: exactly 1 I1 row in fishing/ledger.csv (147 total), holdout mtime
  unchanged 2026-11-05. No tuning (rule 7), no fish.py edit, no frozen PREREG/SURVIVORS/prior-ledger-row/holdout
  touched. Files: i1/score_i1.py, i1/results_i1.json, i1/RESULTS-I1.md.
- progress (2026-11-18, mandatory audit done, round 1): pinned the six audited i1/ files by sha256 (audit-i1/r1/SHAS.txt,
  all intact before and after) and ran four fresh-context auditors on the canonical axes read verbatim (correctness from
  audit-convergence, plus quant-harness/axes/ look-ahead, stats-validity, blind-replication) and a false-positive
  evaluator, each barred from the locked 2021-2022 holdout. Recorded `audit-ledger record keranos-i1-debenture 1 --real 2
  --latent 1 --fp 1 --repo .../i1 --budget 3` (rounds=1 budget=3 clean_streak=0 latent_total=1 state=CONTINUE; scoped to
  i1/, the X2/E14/X1 precedent). Correctness ZERO and blind ZERO reproduced every verdict-driving number bit for bit and
  the item-19 FAIL branch; FP evaluator real 2 / latent 1 / fp 1, NONE verdict-changing. The two REAL findings
  (call/control window overlap; the reused b1 15% spike guard's asymmetric in-window drop) both SUPPRESS not inflate
  (spike=False still FAIL: rho 0.0417, p_block 0.1009). The one LATENT finding (S-1) is a harness risk: the
  pre-registered fish.block_p primary null is off-centre on this unbalanced panel (LESSON 14), while the same-size
  stratified null sits at the 50th percentile — for I1 the off-centre bias only strengthens the FAIL, but a future
  bar-crossing run should read a near-bar verdict off p_block_strat. The blind ticker-source ambiguity is a FALSE-POSITIVE
  (resolved by the pinned b1 FCA rule; FAIL both ways). Folded the audit into i1/RESULTS-I1.md (dated section, verdict
  header now "audit-confirmed"), wrote the I1 row in research/INDEX.md (append-only, all prior rows preserved), logged
  D-040. Did NOT re-run to adopt the honest null (rule 7 / LESSON 21), did NOT edit the frozen PREREG/BUILD-I1. Holdout
  untouched (FAIL, no survivor; mtime unchanged 2026-11-05). Audit closed at round 1 (two clean rounds unreachable for a
  frozen FAIL run, the D-003/D-018/D-025 precedent; a budget extension is the operator's call, C-097). Files:
  audit-i1/r1/{correctness,lookahead,stats,blind}/FINDINGS.md, audit-i1/r1/fp/EVAL.md, audit-i1/r1/SHAS.txt.
- next: none. T-013 (I1) is DONE — FAIL / no survivor / wrong mechanism (a company trait + routine-vs-distress confound,
  not a tradeable timing signal), audit-closed at round 1, recorded in INDEX. The one-thesis slot is now free. The next
  ready agent task is the P-001 idea queue (pick the idea with the clearest economic mechanism and the cheapest clean
  data, write and sign its PREREG before any data join, search through fish.score). Do NOT start P-001 in the same run
  that closes I1. One optional FUTURE harness fix (a new, non-result-driven change, not a patch to this run): the
  off-centre fish.block_p primary null on an unbalanced panel (S-1) — read near-bar verdicts off p_block_strat, or make a
  same-size stratified null the default, with a candidate lesson beside LESSON 14.

### T-014 I6 late annual DFP delivery as a distress-timing event (new thesis)
- status: dropped (2026-11-18) | owner: agent | holdout: locked
- source: picked 2026-11-18 from the P-001 idea queue, catalog id I6 (DECISIONS-LOG D-041).
- thesis: a late delivery of the annual financial statements (DFP index row with CATEG_DOC "DFP", VERSAO 1, delivered
  after the regulatory deadline) predicts a negative forward abnormal return vs BOVA11 over a short horizon (post-event
  drift), small and mid caps. A late annual filing signals distress, an auditor dispute, or an internal-control problem
  (Alford, Jones, Zmijewski 1994; reporting-delay literature). The lateness is computable from the STRUCTURED DFP index
  alone (DT_REFER, VERSAO, CATEG_DOC, DT_RECEB), so no PDF parse and no free-text match (rule 8, LESSON 11, C-068). It is
  a dated timing event, not a persistent level, and late-filing is partly a chronic company trait, so the primary is a
  within-company treatment-and-control read (a firm's on-time years as control), the I1 design, to avoid the B1/B2/J9/X1
  company-trait failure mode (LESSONS 12, 15).
- progress (2026-11-18, picked + signal-side density verified): confirmed on disk (C-012, signal-side only, no return
  joined, no fish.score, no holdout read). The DFP index CSV lives inside each annual zip
  (deep-research/raw/dfp/dfp_cia_aberta_YYYY.zip, 2021-2026; 2019-2020 in x2/holdout-raw), header
  CNPJ_CIA;DT_REFER;VERSAO;DENOM_CIA;CD_CVM;CATEG_DOC;ID_DOC;DT_RECEB;LINK_DOC, CATEG_DOC "DFP". Across all CVM companies
  (December fiscal year, VERSAO 1), the count delivered after a rough FY-end+3-month deadline is 45 (FY2022), 86 (FY2023),
  49 (FY2024) -- the three cohorts whose late delivery falls in the 2023-2025 price window. Denser than E14's 58 and
  comparable to I1's 88 at the all-company base (the 217-root + liquidity restriction will shrink it; a figure to resolve
  at the event-set step). Decision D-041. No frozen PREREG/SURVIVORS/ledger row/holdout touched (holdout mtime unchanged
  2026-11-05).
- progress (2026-11-18, event set verified + DROPPED at the gate): wrote and ran BASE/i6/characterize_events.py and
  BASE/i6/EVENT-SET.md (output i6/event_set.json). Signal side only, no return joined, no fish.score, no prereg signed,
  holdout mtime unchanged 2026-11-05. Read the DFP index (deep-research/raw/dfp/dfp_cia_aberta_YYYY.zip, cohorts
  FY2022/FY2023/FY2024, deadlines 2023/2024/2025-03-31). Resolved the D-041 design choices with evidence (D-042):
  (a) event date = the regulatory deadline (DT_REFER + 3 months), not DT_RECEB (isolates lateness from content);
  (b) deadline = RCVM 80 art. 28 outer bound, restrict to December fiscal year (loses zero late listed cells);
  (c) do NOT extend to the late quarterly ITR (a weaker, clerical, different event; a construct-validity hazard);
  (d) the 217 J9 roots, (root, event_date) naturally unique (0 LESSON 13 collisions); (e) one-sided negative, benign
  delay disclosed. VERDICT at the event-set gate: DROP. All-CVM December-FY late = 178 cells (45/85/48, reconciles with
  the D-041 probe), but the priced 217-root subset has only 21 late treatment cells over 3 cohorts (5/9/7), from 14
  firms, concentrated (top-5 57%). The within-company read (the defense against the company-trait trap, LESSONS 12, 15)
  rests on 11 firms with both a late and an on-time cohort, 12 cells. 21 << the class-standard 50-event floor, so a
  scored run is pre-determined INCONCLUSIVE-by-floor and cannot open the holdout; the trusted estimator is unpowered and
  the only powered estimator is the trap; the universe cannot be widened without new price data or the locked holdout.
  Dropping protects the evidence and avoids a 21-cell artifact whose strong-looking stats would invite misreading. The
  standalone value (late annual filing is rare and firm-concentrated in the listed small/mid universe) is captured in
  EVENT-SET.md + event_set.json. Files: i6/characterize_events.py, i6/EVENT-SET.md, i6/event_set.json.
- next: none. T-014 (I6) is dropped at the event-set gate (D-042). The one-thesis slot is now free. The next ready
  agent task is the P-001 idea queue (pick the idea with the clearest economic mechanism and the cheapest clean data,
  write and sign its PREREG before any data join, search through fish.score). Do NOT start P-001 in the same run that
  dropped I6 (the one-step cadence, the T-012/T-013 precedent). A late-filing thesis is only revivable with a broader
  priced small/mid universe (an operator price download), which would be a new thesis, not a revival of I6.

### T-015 I12 blockholder relevant-participation crossing (art. 12) as a post-event drift signal (new thesis)
- status: done (2026-11-19) | owner: agent | holdout: locked
- source: picked 2026-11-19 from the P-001 idea queue, catalog id I12 (DECISIONS-LOG D-043).
- thesis: a CVM art. 12 relevant-participation crossing (IPE Tipo "Aquisição/Alienação de Participação Acionária
  (art. 12 da Instr. CVM nº 358)", dated at its Data_Entrega) predicts the stock's forward abnormal return vs BOVA11
  over a short horizon (post-event drift), small and mid caps. A blockholder sell-down (alienação) is informed selling
  and predicts negative drift; an acquisition (aquisição) is informed buying. The direction is a structured Especie
  enum (no PDF). This is the blockholder / 13D informed-trading class (Brav, Jiang, Partnoy, Thomas 2008). It is a
  dated timing event, not a persistent level, so it is not the B1/B2/J9/X1 company-trait failure mode (LESSONS 12, 15),
  and it is a different form and population from B1 (B1 = art. 11 insider/controller monthly forms via VLMO; art. 12 =
  any external blockholder crossing a 5% band). The IPE index and the price + BOVA11 infrastructure are on disk, so no
  operator download is needed for the search.
- progress (2026-11-19, picked + signal-side density/direction verified): verified on disk (C-012, signal-side only,
  no return joined, no fish.score ran, no prereg signed). The IPE index (cvm-cache/ipe/ipe_cia_aberta_2022..2026.csv)
  carries the structured fields (Categoria, Tipo, Especie, Data_Entrega). At the 217 J9 listed roots over 2023-2025:
  1,595 art. 12 rows, direction in the Especie enum (855 aquisição "Declaração de Aquisição ... Art.12"; 740 alienação
  "Declaração de Alienação ... Art.12, §4º"), Assunto empty on all 1,595 so the controlled-vocabulary Especie is the
  only direction source (the C-068 / LESSON 9 remedy, a structured field not a free-text match). Density is far above
  E14's 58 and I1's 88, so the company-block null will be powered. Checked the two next-best timing candidates and
  rejected them with the data: I7/D6 (RJ/RE) is 514 rows from only 16 distinct roots (a first-event test is ~16 events,
  the I6 sparsity problem), and I11 (dilution) carries the X1-F5 snooping hazard. No signal joined a return. No frozen
  PREREG/SURVIVORS/ledger row/holdout touched (holdout mtime unchanged 2026-11-05, 0 I12 ledger rows). Decision D-043.
- progress (2026-11-19, event set verified + PROCEED at the gate): wrote and ran BASE/i12/characterize_events.py and
  BASE/i12/EVENT-SET.md (output i12/event_set.json). Signal side only, no return joined, no fish.score, no prereg
  signed, holdout mtime unchanged 2026-11-05, 0 I12 ledger rows (verified C-012/C-050 against the real 147-row ledger).
  Read all 5 IPE years (236,805 rows). Event = Categoria "Comunicado ao Mercado", Tipo the art. 12 string, dated at the
  first-delivery Data_Entrega, window 2023-2025; direction from the structured Especie enum (aquisição 1,816 / alienação
  1,488 all-years; Assunto empty on every row, 0 unclassified -- the C-068/LESSON 9 remedy). All-companies in window:
  2,029 events, 298 companies. Listed subset (217 J9 roots): 1,594 protocol-events -> 1,535 signed (root,date,direction)
  company-days (817 aquisição, 718 alienação), 181 companies, years balanced (2023 517 / 2024 540 / 2025 537). Density
  far above E14's 58 and I1's 88. Reconciles with D-043's 1,595 rows (one 2-version aquisição protocol folds to 1).
  Four findings shape the prereg (D-044): (1) Data_Referencia lag to Data_Entrega is p50 0 (crossing ref ~ delivery),
  the OPPOSITE of I1's +21d future meeting date, so dating at Data_Entrega is clean (LESSON 2); tail outliers are
  data-entry quirks, immaterial. (2) two LESSON 13 collision shapes -- 57 same-(root,date,direction) multi-protocol keys
  (dedup to one) and 42 opposite-direction same-days (a signed-event ambiguity; 1,535-1,493 reconciles), pinned at the
  prereg (recommended drop the 42). (3) routine-vs-informed confound -- serial band-crossers (one root 59 crossings) are
  passive funds, not informed; the filer/reason is PDF-only (rule 8), so disclose as a limit (biases to the null).
  (4) concentration LOW (top-1 3.8%, top-5 16.1% vs I1's 42%), so the company-trait risk is the smallest of any slow
  test; within-company coverage rich (135 of 181 roots carry BOTH directions). Verdict at the event-set gate: PROCEED
  (unlike I6 dropped for sparsity; here the powered estimator and the trap-defense estimator coincide). No frozen
  PREREG/SURVIVORS/ledger row/holdout touched.
- progress (2026-11-19, PREREG SIGNED): wrote and froze BASE/PREREG-I12-art12-crossing-event.md (sha256
  94ebfbcb...a9a8, snapshot prereg_snapshots/94ebfbcb...a8.md per LESSON 19, signature with signed_at_utc
  2026-11-19T05:12:30Z), signed before any join of the event with a return. Verified first (C-012/C-050): 0 I12 ledger
  rows (146 data rows, grep success-path confirmed), holdout mtime unchanged 2026-11-05, no fish.score ran, i12/ holds
  only the three signal-side files. The signed-estimator choice, owned in D-045: TWO ONE-SIDED ARMS (I12-aq-primary
  treatment +1 positive drift; I12-al-primary treatment -1 negated, negative drift), each an I1-style within-company
  treatment-and-control one-sided test through fish.score, both survivor-eligible; the pooled +1/-1 signed test is
  report-only. Reason: the buy and sell mechanisms are economically asymmetric, so a pooled +1/-1 test would average and
  mask a one-arm effect (construct-validity hazard); each arm reuses the validated I1 design. Dropped the mixed cells
  (D-044 Finding 2): a (root, month) carrying both directions has an undefined expected sign. Control of both arms = the
  root's own quiet months; a pure-opposite-direction month is excluded from the other arm. Universe = the 181 of 217 J9
  roots that cross a band; b1 21-day window / 80% presence / R$200k / 15% spike; company-block null via fish.score +
  stratified report-only; verdict per arm mirrors I1/E14; holdout opens once per PASS arm only, on a search PASS. Pins
  the disclosed limits (routine-vs-informed confound, opposite-direction ambiguity, band-crossing frequency tail). The
  6 h agent-work cap started at the signature. Decision D-045. No frozen PREREG/SURVIVORS/ledger row/holdout touched.
- progress (2026-11-19, BUILD-I12 dated): wrote and dated BASE/i12/BUILD-I12.md (sha256 96419d78...d267), the
  construction-decisions doc (the i1/BUILD-I1.md, e14/BUILD-E14.md, x1/BUILD-X1.md and j9/DECISIONS.md analog), before
  any code and before any join of a signal with a return (LESSON 21). Decision D-046. It fixes, below the frozen PREREG:
  the 181-root x 36-month cell grid; the 4-way month class (quiet / pure-aq / pure-al / mixed) and how each arm takes a
  cell (aq arm treatment +1 pure-aq, al arm treatment -1 pure-al negated, quiet 0 shared as both arms' control, the
  pure-opposite-direction month EXCLUDED from the other arm so a low control cannot inflate rho, the mixed month DROPPED
  from both arms as net-ambiguous); the same-month same-direction crossing-day fold to one treated cell at the earliest
  Data_Entrega; the entry (treated = D+1 open after the arm-direction earliest Data_Entrega; control = first trading day
  of the month) and 21-day exit; the pinned b1 filter order (entry -> FCA ticker -> liquidity -> end-of-calendar
  truncation at 2025-12-30 -> 15% spike); all missing-input counters; the two fish.score calls (I12-aq-primary,
  I12-al-primary) and the per-arm verdict read from the returned dict, not the survivor flag (FM dropped). Confirmed on
  disk this run (C-012/C-050): 217 J9 roots, b1/px_acn.parquet 264,587 rows over 2023-01-02..2025-12-30 (749 days,
  BOVA11 749 rows, 498 codes), cal 749 days, FCA 2023-2025 present, cad registry present; 0 I12 ledger rows (146 total),
  holdout mtime unchanged 2026-11-05, no fish.score ran, i12/ holds only the 3 signal-side files + BUILD-I12.md. The 6 h
  agent-work cap started at the PREREG signature (2026-11-19T05:12:30Z). No frozen PREREG/SURVIVORS/ledger row/holdout
  touched.
- progress (2026-11-19, panel built + verified): wrote BASE/i12/build_i12.py (BUILD-I12 sections B, C, D) and ran it.
  It builds the two signed treatment-and-control monthly panels and the 21-day abnormal returns, calls NO fish.score and
  reads NO holdout. Output i12/events_i12.csv (6,516 candidate cells, drop_reason on the non-scoreable) and
  i12/build_i12_counts.json. Reconciliation against the independently-run event_set.json is all-pass: 1,594 listed
  protocol-events -> 1,535 signed (root,date,direction) company-days (817 aq / 718 al), 181 companies, 674 dates, 1,493
  direction-agnostic company-days, plus the two fold identities (1,594-1,535 = 59 same-(root,date,direction) folds;
  1,535-1,493 = 42 opposite-direction same-days). Month-fold: 687 (root,month,aq) and 601 (root,month,al) cells ->
  469 pure-aq + 383 pure-al + 218 mixed = 1,070 event cells; 5,446 quiet cells; 6,516 = 181 x 36. The 218 mixed
  (root,month) cells drop from both arms (>= the 42 opposite-direction same-days, since a month can mix across two days,
  e.g. 18328118 2023-02 across 02-03 and 02-22). After the pinned b1 filter order: kept pure-aq 390 (by year 134/140/116),
  kept pure-al 312 (100/101/111), kept quiet 4,421 (shared control); drops liquidity 611, spike-or-missing 331,
  end-of-calendar 154, no-FCA 72, no-candidate-share 6, no-trading-day 1. Both 50 kept-treatment-month floors met (390,
  312), all three years represented. Verified (C-012): every (root,month) key unique in the grid AND in each arm's score
  rows (assertions pass, fish.block_p will not raise, LESSON 13); hand-checked a pure-aq cell (ELET3 2023-03, entry D+1
  2023-03-29), a pure-al cell (ELET3 2023-04, entry 2023-04-26), a quiet control (ELET3 2023-02, entry first trading day
  2023-02-01), and the two named mixed drops (49669856 2023-12, 18328118 2023-02). One inert build-verification fix
  pre-result: the reconciliation comparator now reports unclassified=0 in by_direction so the shape matches
  event_set.json; the panel construction and every value are unchanged (no fish.score ran, no result seen), so it is not
  tuning (rule 7). Verified 0 I12 rows in fishing/ledger.csv (146 total), holdout mtime unchanged 2026-11-05. No frozen
  PREREG/SURVIVORS/ledger row/holdout touched. The 6 h agent-work cap continues from the PREREG signature
  (2026-11-19T05:12:30Z).
- progress (2026-11-19, scored once): wrote BASE/i12/score_i12.py and ran it once, which called fish.score twice (one
  per arm) and appended two new fishing/ledger.csv rows (I12-aq-primary 4,811 cells; I12-al-primary 4,733 cells). The
  holdout was not read. VERDICT per arm (BUILD item 19), pending the mandatory fresh-context audit (rule 6):
  I12-aq-primary INCONCLUSIVE (390 kept pure-aq months, rho 0.0269, p_block 0.0435 above the 0.01 bar, p_block_strat
  0.1374, years_same_sign True, rho_without_top 0.0237 -- the middle zone: not PASS, not FAIL); I12-al-primary FAIL (312
  kept pure-al months, rho 0.0108, p_block 0.1004 >= 0.05, years_same_sign False). Neither arm survives, so no holdout
  (hard constraint 1). Report-only (section F): the aq panel rho is not an event drift (event study mean -0.0029, sign
  p 0.0946; 120-day placebo MORE negative -0.0255); the al raw negative drift (-0.0196, sign p 0.0008) is a
  company-level + routine-crosser effect, not within-company timing (within-company diff +0.0014 wrong sign; 120-day
  placebo -0.0183; the six serial band-crossers -0.0915 vs rest -0.0117) -- the B1/B2/J9/X1 trait trap + the
  routine-vs-informed confound the PREREG named. Pooled signed read-only rho 0.0271, p_block 0.0160 but p_block_strat
  0.3293 (LESSON 14 divergence). Decision D-047. Verified (C-012/C-050): exactly 2 I12 rows in fishing/ledger.csv (149
  total), holdout mtime unchanged 2026-11-05, no tuning (rule 7), no fish.py edit, no frozen
  PREREG/BUILD/SURVIVORS/prior-ledger-row/holdout touched. Files: i12/score_i12.py, i12/results_i12.json,
  i12/RESULTS-I12.md.
- progress (2026-11-19, mandatory audit done, round 1): pinned the eight audited i12/ files by sha256
  (audit-i12/r1/SHAS.txt, all intact before and after) and ran four fresh-context auditors on the canonical axes read
  verbatim (correctness from audit-convergence, plus quant-harness/axes/ look-ahead, stats-validity, blind-replication)
  and a false-positive evaluator, each barred from the locked 2021-2022 holdout. Recorded `audit-ledger record
  keranos-i12-art12 1 --real 1 --latent 1 --fp 1 --repo .../i12 --budget 3` (rounds=1 budget=3 clean_streak=0
  latent_total=1 state=CONTINUE; scoped to i12/, the X2/E14/X1/I1 precedent). Correctness ZERO, look-ahead ZERO and
  blind ZERO reproduced every verdict-driving number bit for bit (blind rebuilt both arms cell for cell, max abnormal
  |diff| 0.000; treated entry strictly D+1 open after the filing). The FP evaluator adjudicated the three candidates
  REAL 1 / LATENT 1 / FALSE-POSITIVE 1, NONE verdict-changing. The one REAL finding (stats F1): the score_i12.py
  docstring claimed the company-block null is well-centred for both arms, but the measured null means are aq -0.0007
  (well-centred), al -0.0105 and pooled -0.0070 (below zero, anti-conservative) -- the LESSON 14 off-centre-null class
  (the I1 S-1). Fixed as a documentation correction (score_i12.py sha e34ca143 -> 0d18af74, no number changed); it only
  weakens the FAIL arm + the report-only pooled, so it cannot open the holdout. The one LATENT (stats F2): the as-run aq
  p_block 0.0435 is fragile (dropping the Comércio sector gives 0.0085) but no sector exclusion is pre-registered, so
  the sub-0.01 route is forbidden tuning (rule 7); the valid all-sector 0.0435 misses the bar. The one FALSE-POSITIVE:
  the look-ahead INFO (disclosed serial-crosser confound). Neither arm nears the 0.01 bar under any valid null (146
  prior tries), so the holdout-opening threat is not realized. Did NOT re-run to adopt a re-centred null (rule 7),
  did NOT edit the frozen PREREG / frozen snapshot / dated BUILD-I12. Folded the audit into i12/RESULTS-I12.md (dated
  section, verdict header "audit-confirmed round 1"), recorded the I12 row in research/INDEX.md (append-only, prior
  rows preserved; BULLDOZE_OK=1 for the additive append, the index carries uncommitted prior-session rows, T-004
  precedent), logged D-048. Holdout untouched (mtime 2026-11-05, exactly 2 I12 ledger rows, 149 total). Audit closed at
  round 1 (two clean rounds not worth the budget for a frozen non-survivor run; a budget extension is the operator's
  call, C-097). Files: audit-i12/r1/{correctness,lookahead,stats,blind}/FINDINGS.md, audit-i12/r1/fp/EVAL.md,
  audit-i12/r1/SHAS.txt.
- next: none. T-015 (I12) is DONE -- aq arm INCONCLUSIVE, al arm FAIL, no survivor (a company trait + routine-vs-informed
  confound, not a tradeable timing signal), audit-closed at round 1, recorded in INDEX. The one-thesis slot is now free.
  The next ready agent task is the P-001 idea queue (pick the idea with the clearest economic mechanism and the cheapest
  clean data, write and sign its PREREG before any data join, search through fish.score). Do NOT start P-001 in the same
  run that closes I12 (the one-step cadence, the T-012/T-013 precedent). One optional FUTURE harness fix (a new,
  non-result-driven change, not a patch to this run), the same one the I1 audit raised: make a same-size stratified null
  the default company-block null on an unbalanced panel, or read near-bar verdicts off p_block_strat, with a candidate
  lesson beside LESSON 14.

### T-016 E-family accruals anomaly (new thesis)
- status: done (2026-11-20) | owner: agent | holdout: locked
- source: picked 2026-11-20 from the P-001 idea queue, catalog E-family (E1 balance-sheet accruals is top-15 rank 13;
  E2 cash-flow accruals and E5 receivables-minus-revenue are the same family). DECISIONS-LOG D-049.
- thesis: the accruals anomaly (Sloan 1996; Hribar and Collins 2002). A high ratio of accruals to assets predicts a
  lower forward total return against BOVA11, small and mid caps. Primary measure = Hribar-Collins total accruals =
  (net income DRE 3.11 minus CFO DFC 6.01) / average total assets (BPA code 1, current and prior). It is a
  cross-sectional negative predictor, scored at each rebalance date as a quintile GAP and a Spearman with the
  company-block null (the J9 and X1 shape). Two reasons it beats the rest of the queue on the two P-001 criteria:
  (1) mechanism. It is the single most replicated accounting anomaly, and unlike B1/B2/J9/K1 the signal is a
  mean-reverting FLOW that varies within a company over time, so it is NOT pre-doomed to the static company-trait
  reading (LESSONS 12, 15). A within-company split and a signal-shift placebo must still be in the PREREG to tell a
  real accruals effect from a trait. (2) cheapest clean data. The inputs are already extracted point-in-time in the
  validated X1 panel (x1/fundamentals.csv: ni_ttm, cfo_ttm, assets_b1, assets_b0), dated by delivery DT_RECEB <= E
  (x1/build_fundamentals.py FLOW map 3.11/6.01/3.05, verified in x1/VERIFY-fundamentals.md), so no operator download,
  no PDF, no free-text match (no C-068 / LESSON 9 hazard). Returns + BOVA11 ride the validated J9 pipeline (rule 4).
- progress (2026-11-20, picked + signal-side density verified): verified on disk (C-012/C-050, signal-side only, no
  return joined, no fish.score ran, no prereg signed). Read only x1/fundamentals.csv (fundamentals, no return column;
  the returns live in j9/events_j9.csv and were NOT touched). Accruals-computable rows (ni_ttm and cfo_ttm present and
  assets_b1 > 0): 1,843 of the 1,879 X1 panel rows; 1,832 also carry assets_b0 > 0 for the average-assets scaler. The
  36 non-computable rows are the known X1 missing-fundamentals set (3 no DFP delivered <= E, 33 no clean TTM;
  fundamentals_counts.json). Coverage is 217 companies over the 10 J9 rebalance dates, 173 to 199 names per date
  (2023-11-30 198, 2023-12-08 199, 2024-01-25 193, 2024-05-16 185, 2024-07-18 183, 2024-10-23 183, 2025-01-17 176,
  2025-05-29 178, 2025-07-21 173, 2025-10-17 175), so every date is independently powered for a cross-sectional rank
  and the >=50 floor clears about 37x over. Raw sources confirmed present: DFP zips deep-research/raw/dfp/ (plus the
  2019-2020 holdout DFP in x2/holdout-raw/), ITR zips j9/itr-zips/. Verified invariants: holdout
  b2/px_acn_holdout.parquet mtime unchanged 2026-11-05, fishing/ledger.csv 149 rows, 0 accruals ledger rows, no
  accruals thesis dir yet. Decision D-049. No frozen PREREG/SURVIVORS/ledger row/holdout touched.
- progress (2026-11-20, event-set characterized + PROCEED at the gate): wrote and ran BASE/e1/characterize_events.py
  and BASE/e1/EVENT-SET.md (output e1/event_set.json). Signal side only: read x1/fundamentals.csv (fundamentals, no
  return) and only the sector label from j9/events_j9.csv (ret_total/ret_price/bova never read). No return joined, no
  fish.score, no prereg signed. Primary measure = Hribar-Collins (ni_ttm - cfo_ttm) / avg total assets; 1,832 computable
  rows (1,843 with the b1-only fallback), 217 companies, 10 dates, 172-199 names/date (floor >= 50 clears 3.4x on the
  thinnest date; the D-049 "37x" was the whole-panel count / 50, not the per-date floor). Four findings pin the prereg
  (D-050): (1) the 20 most extreme |accruals| are real large NI-vs-CFO gaps on billion-real asset bases, not a micro
  denominator (LESSON 9); no data DROP, but winsorize/leave-one-out needed. (2) the finding that separates this thesis
  from the whole B1/B2/J9/X1/I1/I12 trait-failure arc -- a one-way variance decomposition gives between-company share
  0.47, so a MAJORITY (53%) of accruals variance is within-company; 203 of 210 multi-date companies carry >= 2 distinct
  values, so the within-company split has real signal and the test is NOT pre-doomed to the trait reading. (3) the
  near-duplicate-date hazard (LESSON 3): lag-1 autocorr 0.77, 44% of consecutive within-company date pairs reuse the
  same filing (delta 0, worst pair 8 days apart), so the 10 J9 dates are ~3 independent annual cycles and
  years_same_sign is the honest independence check -- a design pin, not a DROP. (4) only the cash-flow accruals measure
  (E2) is computable; E1 balance-sheet and E5 receivables need a new extraction (no working-capital line items), and
  Hribar-Collins (2002) prefer the cash-flow form anyway. Verdict at the gate: PROCEED (power abundant, unlike I6's 21
  cells). Verified invariants (C-012/C-050): holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05,
  fishing/ledger.csv 149 rows with 0 accruals rows, e1/ holds only the three signal-side files, no PREREG-accruals.
  No frozen PREREG/SURVIVORS/ledger row/holdout touched.
- progress (2026-11-20, PREREG SIGNED): wrote and froze BASE/PREREG-E1-accruals-anomaly.md (sha256
  6612efc2565850feab658699da4608d3a57751d70b2176ce26f0bc4feff51a8b, snapshot prereg_snapshots/6612efc2...1a8b.md per
  LESSON 19, signature PREREG-E1-accruals-anomaly.md.signature, signed_at_utc 2026-11-20T05:15:39Z), signed before any
  join of the accruals signal with a return. The 6 h agent-work cap starts at the signature. Verified first
  (C-012/C-050, grep success-path confirmed by the I12 control appearing): 0 E1 ledger rows (149 data rows), holdout
  b2/px_acn_holdout.parquet mtime unchanged 2026-11-05, no fish.score ran, e1/ holds only the three signal-side files.
  The accruals thesis is the J9/X1 cross-sectional continuous shape, so the PREREG mirrors PREREG-X1/E14, not the I1/I12
  presence panel. D-049/D-050 fixed the measure (Hribar-Collins NI - CFO over avg assets, E1/E5 out of scope), the sign
  (signal -accruals, rho>0) and the PROCEED gate. D-051 owns the three open choices, each by "protect the evidence":
  (1) returns = 12-month TOTAL excess return in the SEARCH, not price-only -- EVENT-SET item 6's "price-only" is the
  21-day E14/I1/I12 reflex, but at 12 months LESSON 6 bites and X1-primary (the direct 12-month analog) scored total;
  verified the j9 return column is a genuine ~12-month total return (modal holding 12 months 194/201, 166/177, 165/179;
  the ~6% early exits are delisted names; forward window sourced externally via n_div/no_yahoo, so observed not
  censored). (2) drop 2023-12-08 (an 8-day duplicate of 2023-11-30: identical fundamentals, ~97% window overlap) -> 9
  effective rebalance dates; keeping it fakes a second 2023 cross-section and inflates precision; years_same_sign over
  the 3 annual cycles is the binding independence check. (3) within-company split + circular-shift placebo MANDATORY in
  the search, CLASSIFYING a PASS (between-company ranking vs within-company timing), not flipping the mechanical verdict
  (the company-block null is the valid null for a cross-sectional ranking claim, X1 D-018). Scaler = avg assets (1,832
  rows, 11 b0-less dropped; b1-only report-only). Bar = PREREG-E14/J9 verbatim (p_block<0.01, rho>0, same sign each
  year, holds w/o top company, >=50 events); one fish.score call (E1-primary, family E1, returns="total"); holdout
  2021-2022 opens once per PASS only. Eval-validity gate applied (pre-committed floor = the signed PREREG; negative
  control = the signal-shift placebo; unit = (root,date) with the duplicate drop; structured ratio not a keyword; window
  observed not censored). No frozen PREREG/SURVIVORS/ledger row/holdout touched.
- progress (2026-11-20, BUILD-E1 dated): wrote and dated BASE/e1/BUILD-E1.md, the construction-decisions doc (the
  x1/BUILD-X1.md, e14/BUILD-E14.md, i12/BUILD-I12.md, j9/DECISIONS.md analog), before any code and before any join of the
  accruals signal with a return (LESSON 21). Decision D-052. The frozen PREREG-E1 (sha256 6612efc2...1a8b, D-051) fixes
  the measure, sign, 9 effective dates, null, bar and verdict; BUILD-E1 fills the construction below them. Pinned: the
  scored rows reuse x1/fundamentals.csv + the e1/characterize_events.py accruals arithmetic bit for bit (acc_avg =
  (ni_ttm - cfo_ttm) / ((assets_b1 + assets_b0)/2), signal -acc_avg), primary = 1,832 rows with assets_b0 > 0, drop
  2023-12-08 (9 effective dates), join the 12-month total excess return ret_total - bova from j9/events_j9.csv (total,
  not price-only, D-051), drop only empty-return + non-computable rows (the J9 liquidity rule is already in the event
  set, the X1 precedent); the (lr,e) key uniqueness assertion before one fish.score(name="E1-primary", family="E1",
  returns="total") call, verdict read off the returned dict (p_block, rho, years_same_sign, rho_without_top, events), NOT
  the survivor key (FM dropped); the mandatory trap-defense computed inline with fish.spearman (within-company demean =
  rho_within + a per-company matching-sign count; circular-shift placebo per-company k = 1..n_i-1, pool companies with
  n_i > k, report rho per k + max|rho|), classifying a PASS not flipping the verdict; the report-only GAP quintile cut
  (k_d = max(1, floor(0.2*n_d)), lowest-accruals minus highest-accruals quintile mean, by year) + winsorized + median
  spread + leave-one-out + all-10-dates (fish.block_p direct, no extra ledger row) + assets_b1-only + normalized sector
  read + quintile tails + 24-month OMITTED (no column on disk); every drop/count to e1/build_e1_counts.json +
  e1/RESULTS-E1.md. Verified on disk (C-012/C-050, grep positive control I12-al-primary): x1/fundamentals.csv 1,879 rows,
  j9/events_j9.csv carries ret_total/bova/early_exit/sector, fish.py block_p raises on a shared key, fishing/ledger.csv
  149 lines with 0 E1 rows, holdout mtime unchanged 2026-11-05, e1/ held only the 3 signal-side files before the write.
  Did NOT write build_e1.py or call fish.score this run (one-step cadence; this run wrote BUILD-E1). No frozen
  PREREG/SURVIVORS/ledger row/holdout touched.
- progress (2026-11-20, panel built + verified): wrote BASE/e1/build_e1.py (BUILD-E1 section I step 1) and ran it. It
  joins the accruals signal (item 8 arithmetic reused bit for bit from e1/characterize_events.py) to the J9 12-month
  total excess return (ret_total - bova, item 5), applies the 9-date + computability drops (items 4, 6, 9), asserts the
  (lr,e) key uniqueness (item 3, LESSON 13) and the no-j9-event integrity count (item 7), and writes e1/events_e1.csv
  (1,879 rows, scored + drop_reason) and e1/build_e1_counts.json. It calls NO fish.score and reads NO holdout
  (build_e1.py imports no fish). Reconciliation vs event_set.json is all-pass (C-012): computable 1,843; primary 1,832;
  non-computable 36; b0-less 11; 2023-12-08 dropped 199; no-return 0; no-j9-event 0; scored 1,633 (1,832 - 199, 0 empty
  returns); rows-sum 1,879; every scored (lr,e) key unique. Per-date scored 172-198 (floor >=50 clears 3.4x on the
  thinnest date). Hand-checks reproduce the characterize values bit for bit (02950811 2024-10-23 acc_avg 1.606687;
  2024-05-16 1.465016; signal = -acc_avg; excess = ret_total - bova). One benign fact (not a choice): 215 of 217 primary
  companies are scored; the 2 dropped (22677520, 90441460) carry their only primary avg-assets row on the dropped
  2023-12-08 date (item 4). Decision D-053. Verified (C-012/C-050, grep positive control the I12-al-primary row):
  fishing/ledger.csv 149 lines with 0 E1 rows, holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05. No frozen
  PREREG/SURVIVORS/ledger row/holdout touched.
- progress (2026-11-20, scored once): wrote BASE/e1/score_e1.py (BUILD-E1 section I step 2) and ran it once, which
  called fish.score(name="E1-primary", family="E1", returns="total") ONCE on the 1,633 scored cells and appended one new
  fishing/ledger.csv row (1,633 events, 215 companies, 9 dates). The holdout was not read. VERDICT FAIL (BUILD-E1 item
  14), pending the mandatory fresh-context audit (rule 6). The verdict reads off the dict (FM dropped): the pre-registered
  signal points the WRONG way -- pooled Spearman of (-accruals, 12-month total excess return) -0.1081, company-block
  p 0.987, p_block_strat 0.9885, years_same_sign False (2023 one date, so the three-year sign is not stable), rho_without_top
  -0.0944; FAIL fires on 1,633 >= 50 and both rho <= 0.02 and p_block >= 0.05. The mandatory trap-defense agrees:
  rho_within -0.0412 and the circular-shift placebo max |rho| 0.1216 is larger than the true |rho|, so there is no
  within-company timing effect in the hypothesized direction. Report-only: GAP -15.12 pp (low-accruals quintile
  UNDERperformed the high-accruals quintile, the opposite of the anomaly); all-10-dates rho -0.0962 (keeping 2023-12-08
  moves nothing); assets_b1-only scaler rho -0.0947 over 1,843 rows (scaler moves nothing). So the accruals anomaly does
  NOT reproduce in this Brazilian small/mid-cap sample 2023-2025 -- the first E-family thesis, failing in the
  hypothesized direction. Decision D-054. Verified (C-012/C-050): exactly 1 E1 row in fishing/ledger.csv (150 total),
  holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05, no tuning (rule 7), no fish.py edit, no frozen
  PREREG/BUILD/SURVIVORS/prior-ledger-row/holdout touched. Files: e1/score_e1.py, e1/results_e1.json, e1/RESULTS-E1.md.
- progress (2026-11-20, mandatory audit done, round 1): pinned the eight audited e1/ files by sha256 (audit-e1/r1/SHAS.txt,
  all intact before and after) and ran four fresh-context auditors on the canonical axes read verbatim (correctness from
  audit-convergence, plus quant-harness/axes/ look-ahead, stats-validity, blind-replication) and a false-positive
  evaluator, each barred from the locked 2021-2022 holdout and from fish.score. Recorded `audit-ledger record
  keranos-e1-accruals 1 --real 0 --latent 0 --fp 0 --budget 3` (rounds=1 budget=3 clean_streak=1 latent_total=0
  state=CONTINUE; scoped to e1/). Round 1 is CLEAN: zero real findings on EVERY axis — correctness, blind, stats and the
  FP evaluator each reproduced the FAIL bit for bit (independent rho -0.1081 / -0.108086), look-ahead ZERO (real
  DT_RECEB <= E for all deadline-risk filings), the permutation null is well-centred (mean -0.0018, so LESSON 14 does not
  bite), leave-one-sector/company never flip the sign, GAP bootstrap CI fully negative. The FAIL / wrong-sign result is
  audit-confirmed a true result, not a code/look-ahead/stats artifact. Closed the audit at round 1 (D-055): a clean round 2
  WOULD formally CONVERGE and is within budget, but is not spent on a FAIL / no-survivor run that mints no survivor and
  opens no holdout (the D-003/D-018/D-025/D-040/D-048 precedent + C-077/C-097). Folded the audit into e1/RESULTS-E1.md
  (dated section, header now "FAIL, audit-confirmed round 1"), recorded the E1 row in research/INDEX.md (append-only, prior
  rows preserved). Holdout untouched (mtime 2026-11-05, exactly 1 E1 ledger row, 150 total). Files:
  audit-e1/r1/{correctness,lookahead,stats,blind}/FINDINGS.md, audit-e1/r1/fp/EVAL.md, audit-e1/r1/SHAS.txt.
- next: none. T-016 (E1 accruals) is DONE — FAIL / no survivor / wrong-sign (the accruals anomaly does not reproduce in
  the 2023-2025 Brazilian small/mid-cap sample; it fails in the hypothesized direction), audit-closed round 1 CLEAN,
  recorded in INDEX. The one-thesis slot is now free. The next ready agent task is the P-001 idea queue (pick the idea
  with the clearest economic mechanism and the cheapest clean data, write and sign its PREREG before any data join, search
  through fish.score). Do NOT start P-001 in the same run that closes E1 (the one-step cadence, the T-012/T-013/T-015
  precedent). One optional FUTURE harness fix, carried from the I1/I12 audits (a new, non-result-driven change, not a
  patch to this run): make a same-size stratified null the default company-block null on an unbalanced panel, or read
  near-bar verdicts off p_block_strat, with a candidate lesson beside LESSON 14.

### T-017 E5 revenue-quality divergence: receivables and inventory growth against sales (new thesis)
- status: done (2026-11-21) | owner: agent | holdout: locked
- source: picked 2026-11-21 from the P-001 idea queue, catalog id E5 (family E). DECISIONS-LOG D-056.
- thesis: a slow cross-sectional forensic signal. Receivables growth minus revenue growth (primary), with inventory
  growth minus COGS growth as a report-only secondary, predicts the stock's forward total return against BOVA11, small
  and mid caps. A firm whose receivables grow faster than sales is the canonical earnings-manipulation and
  channel-stuffing red flag (Beneish 1999 DSRI; Richardson, Sloan, Soliman, Tuna 2005). It is a cross-sectional trait, so
  the company-block null is the correct null and a PASS is a ranking result, not a timing signal (LESSONS 12, 15). It is a
  different mechanism from the just-failed E1 (aggregate Sloan accruals): E5 isolates the revenue-quality signal.
- why this over the alternatives (the two P-001 criteria, D-056): clearest mechanism plus cheapest clean data among the
  feasible catalog rows. The four inputs (receivables 1.01.03, inventory 1.01.04 from BPA; revenue 3.01, COGS 3.02 from
  DRE) are all in the on-disk DFP and ITR zips (deep-research/raw/dfp/) that x1/build_fundamentals.py already reads with
  the point-in-time first-DT_RECEB TTM machinery (LESSONS 17, 20). It reuses the E1 panel, the J9 events, the null and the
  scorer. It is dense (about 330 firms, like E1, so no E14/E12 degenerate-null trap), structured (no NL text-match, so no
  C-068/LESSON 9 trap, unlike E11/E13), and a continuous signal not a filing event (so no I1/I12 routine-versus-informed
  confound). Rejected: E2 (near-duplicate of the failed E1), E12/E13 (catalog "power is small", the E14 sparsity scale),
  E11 (text-match, notes-only, "absence is not zero"), J9/J10/K1 (the PGFN company-trait family), M6 (mirror + look-ahead).
- disclosed concerns, carried to the event-set and feasibility gate (the next step), before any prereg or join: (1) E5
  shares working-capital inputs with the failed E1, so the prior is low; disclose it, the company-block null and the
  untouched holdout protect the evidence. (2) Two legs means the PREREG pins ONE primary (receivables against revenue) to
  avoid the I12 two-arm multiplicity. (3) Use the change/divergence form, not the level, to cut the sector bias; the
  within-company split and a signal-shift placebo go in the search, not only the audit (LESSON 15). (4) Point-in-time by
  first DT_RECEB (LESSON 20); a filing restated after E drops.
- progress (2026-11-21): picked E5. Verified on disk (C-012, signal-side only, NO return joined, no fish.score): the
  ITR/DFP index and the BPA_con files (receivables 1.01.03, inventory 1.01.04) are on disk across 2020-2026; the DRE and
  DFC members (revenue 3.01, COGS 3.02, net income 3.11) live in the DFP and ITR zips under deep-research/raw/dfp/ that
  build_fundamentals.py reads; x1/fundamentals.csv carries the point-in-time two-period assets and intangibles but NOT
  revenue/receivables/inventory, so the panel needs a small extension. No signal joined a return. No fish.score ran. No
  frozen PREREG/SURVIVORS/ledger/holdout touched. This fills the one-thesis slot (T-017 now in flight; do NOT pick a
  second thesis).
- progress (2026-11-21, feasibility gate done: PROCEED, D-057): wrote and ran BASE/e5/characterize_events.py (output
  e5/event_set.json, note e5/EVENT-SET.md), signal side only. The point-in-time selection reuses x1/build_fundamentals.py
  verbatim; the four E5 codes come from the one annual DFP base delivered <= E, current FY (ÚLTIMO) vs prior (PENÚLTIMO),
  so LESSON 16 does not bite (t-1 is in the same filing). NO return joined, NO fish.score, NO prereg signed. Verified
  (C-012/C-050): 0 E5 rows in fishing/ledger.csv (150 lines unchanged), holdout mtime unchanged 2026-11-05 21:42, top
  extreme (root 10629105) hand-checks bit for bit (receivables +948%, revenue +87%, divergence +8.61). Gate numbers:
  1,852 of 1,879 events computable (215 companies, 176-198/date, floor cleared 3.5x) -> abundant power, not the I6/E14
  sparsity DROP. Between-company variance share 0.39, so 61% within-company -> a time-varying flow, not pre-doomed to the
  company-trait failure mode (more within-varying than E1's 53%). Redundancy with the failed E1 near zero (Pearson 0.017,
  Spearman 0.116 over 1,815 shared cells) -> E5 is economically distinct, de-risking the disclosed concern (1). Extremes
  are real growth jumps not denominator artifacts (LESSON 9 clear) but heavy-tailed, so the prereg pins leave-one-out +
  a winsorized/median GAP. Near-duplicate dates: the annual base makes the 10 J9 dates ~3 independent annual cycles
  (lag-1 0.77, 77.6% reuse the same base), handled by the company-block null + years_same_sign (a design pin, LESSON 3).
  0 financial-layout events, so the financials-exclusion concern is moot. No frozen PREREG/SURVIVORS/ledger/holdout
  touched.
- progress (2026-11-21, PREREG SIGNED): wrote and froze BASE/PREREG-E5-revenue-quality-divergence.md (sha256
  c48e7f25...b55e, snapshot prereg_snapshots/c48e7f25...b55e.md per LESSON 19, signature with signed_at_utc
  2026-11-21T05:12:13Z), signed before any join of the signal with a return. Verified first (C-012/C-050): 0 E5 ledger
  rows (fishing/ledger.csv 150 lines, 149 prior tries, unchanged), holdout mtime unchanged 2026-11-05 21:42, both
  near-duplicate J9 dates (2023-11-30, 2023-12-08) present in the 10-date panel, no fish.score ran. Pinned all 8
  EVENT-SET items: measure (receivables-vs-revenue growth, annual YoY ULTIMO vs PENULTIMO from the one annual DFP base
  <= E, ONE primary; inventory-vs-COGS report-only), sign convention (-divergence, rho>0), the 217 J9 roots over the
  effective dates, the MANDATORY within-company split + signal-shift placebo, total-return search and holdout, the
  company-block null via fish.score keyed (root,date) with the stratified variant reported, the pre-registered
  winsorize/median GAP + leave-one-out, and the bar (p_block<0.01, rho>0, same sign 2023/2024/2025, holds without the
  top company, >=50 events). Two pre-join design choices deviate from the EVENT-SET pre-suggestions, both precedented in
  PREREG-E1 (D-051), both decided pre-join pre-result on a mechanism (not LESSON 21), both more conservative: (1) DROP
  the near-duplicate 2023-12-08 (same FY2022 cross-section as 2023-11-30, 97% window overlap -> double-weighting +
  null-precision inflation), leaving 9 effective dates (all-10 report-only); (2) total return in the SEARCH not
  price-only (12-month horizon, LESSON 6, matching X1/E1). The heavy divergence tail (|div|<=9) cannot distort the
  verdict because the primary is a rank statistic (winsorized-signal check report-only). Decision D-058. No frozen
  PREREG/SURVIVORS/ledger/holdout touched. The 6 h agent-work cap started at the signature (2026-11-21T05:12:13Z).
- progress (2026-11-21, BUILD-E5 dated): wrote and dated BASE/e5/BUILD-E5.md, the construction-decisions doc (the
  e1/BUILD-E1.md, i12/BUILD-I12.md, i1/BUILD-I1.md, e14/BUILD-E14.md, x1/BUILD-X1.md and j9/DECISIONS.md analog), before
  any code and before any join of the signal with a return (LESSON 21). Decision D-059. The frozen PREREG-E5 (sha256
  c48e7f25...b55e, D-058) fixes the measure, sign, 9 effective dates, null, bar and verdict; BUILD-E5 fills the
  construction below them. Pinned: build_e5.py REUSES the e5/characterize_events.py functions
  (root/read/load_store/panel_e5/growth/pick) bit for bit to recompute divergence = rec_g - rev_g per (lr,e) from the
  annual DFP base delivered <= E (E5's signal is NOT persisted per-event like x1/fundamentals.csv, so the panel is
  reconstructed, not read from a CSV), signal = -divergence; the 12-month TOTAL excess return join (ret_total - bova from
  j9/events_j9.csv, D-058, not price-only, LESSON 6); the 2023-12-08 drop (202 J9 events, an exact FY2022-base duplicate
  of 2023-11-30); the (lr,e) key + uniqueness assertion (LESSON 13) and the no-j9-event count (expect 0); the quintile
  GAP cut (rank by divergence asc, k_d = max(1, floor(0.2*n_d)), tie-break (divergence,lr)) + winsorized GAP + median
  spread + leave-one-out + all-10-dates + the winsorized-SIGNAL rank-invariance check + sector normalization (two
  construction + machines spelling variants) + quintile tails; the mandatory within-company demean + circular-shift
  placebo computed inline with fish.spearman (no 2nd fish.score); the report-only inventory-vs-COGS secondary via
  fish.spearman + fish.block_p directly (one primary pinned, the I12 lesson); every missing-input counter. Verified on
  disk (C-012/C-050): ledger 150 lines (header + 149 tries) with 0 E5 rows (positive control: last data row E1-primary),
  j9/events_j9.csv carries ret_total/bova/sector, fish.py has score/block_p/block_p_stratified/spearman, the 10 J9 dates
  count 201/202/196/190/186/187/179/182/177/179, holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05. Did NOT
  write build_e5.py or call fish.score this run (one-step cadence; this run wrote BUILD-E5). No frozen
  PREREG/SURVIVORS/ledger row/holdout touched. The 6 h agent-work cap continues from the PREREG signature
  (2026-11-21T05:12:13Z).
- progress (2026-11-21, panel built + verified): wrote BASE/e5/build_e5.py (BUILD-E5 section J step 1) and ran it. It
  reconstructs the receivables-vs-revenue growth divergence per J9 event from the single annual DFP base delivered <= E,
  reusing the e5/characterize_events.py functions (root, read, load_store, panel_e5, growth, pick) bit for bit, joins the
  12-month total excess return (ret_total - bova from j9/events_j9.csv, read only at the join step), applies the
  2023-12-08 drop and the computability drop, asserts the (lr,e) key uniqueness, and writes e5/events_e5.csv (1,879 rows:
  1,654 scored, 27 non-computable, 198 on the dropped date) and e5/build_e5_counts.json. It calls NO fish.score and reads
  NO holdout. Reconciliation vs event_set.json is all-pass (C-012): computable primary 1,852; non-computable 27 (miss:
  receivables prior year <= 0 x17, revenue prior year <= 0 x24, overlapping); secondary div2 1,483; 2023-12-08 computable
  198; scored 1,654 plus 0 no-return; rows sum 1,879; the per-date computable counts (197/198/192/187/183/184/176/181/
  176/178) and the miss breakdown match event_set.json exactly; every scored (lr,e) key unique (fish.block_p will not
  raise, LESSON 13); no-j9-event 0. The 20 most extreme divergence rows hand-check bit for bit against the characterize
  extremes, including root 10629105 +8.612919 on 2024-05-16, whose base_ref shifts 2022-12-31 -> 2023-12-31 ->
  2024-12-31 across the dates (the point-in-time selection is correct). Each of the 9 effective dates clears the >= 50
  floor by >= 3.5x (thinnest 176). Benign fact (the E1 D-053 analog, not a choice): 215 computable distinct companies,
  213 scored; the 2 difference (roots 22677520, 90441460) carry their only computable row on the dropped 2023-12-08
  date. Decision D-060 (one-step cadence: do NOT score in the same run as the build; the E14/E1 D-023/D-053 precedent).
  Verified (C-012/C-050): exactly 0 E5 rows in fishing/ledger.csv (150 lines, positive control E1-primary present),
  holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05. No frozen PREREG/SURVIVORS/ledger row/holdout touched.
  Files: e5/build_e5.py, e5/events_e5.csv, e5/build_e5_counts.json.
- progress (2026-11-21, scored once): wrote BASE/e5/score_e5.py and ran it once. fish.score(name="E5-primary",
  family="E5", returns="total", n_perm=2000, seed=11) on the 1,654 scored cells appended exactly one E5 ledger row
  (1,654 events, 213 companies, 9 dates). VERDICT FAIL by BUILD-E5 item 14, pending the mandatory fresh-context audit
  (rule 6). The pre-registered signal does NOT predict and if anything points the opposite way: pooled Spearman rho
  -0.0302 (PASS needs >0, the FAIL leg rho<=0.02 fires), company-block p 0.8166 (PASS needs <0.01, the FAIL leg p>=0.05
  fires), stratified p 0.8691, years_same_sign True but all three years negative, rho_without_top -0.0231, GAP -3.66 pp
  (the low-divergence quintile UNDERperformed, the opposite of the anomaly). Trap-defense near-null (rho_within +0.0295,
  circular-shift placebo max|rho| 0.0756): no effect of either sign, not a hidden company trait (not the B2/J9/X1 mode).
  Report-only all agree: all-10-dates rho -0.0304 (block p 0.8226), winsorized-signal rho -0.0302 (rank-invariance
  holds), leave-one-company-out rho in [-0.039, -0.0231] over 213 companies (never positive); the inventory-vs-COGS
  secondary reads pooled rho +0.0809 but company-block p 0.2264 (not significant) and GAP -5.03 pp. Decision D-061:
  record as run, do NOT tune (rule 7, LESSON 21) and do NOT promote the secondary over the frozen primary (the I12
  two-arm pin); one new ledger row only, no fish.py edit, holdout untouched (FAIL, no survivor). Verified (C-012/C-050):
  fishing/ledger.csv 149->150 data rows with exactly one E5 row (positive control E1-primary present), holdout
  b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55. Files: e5/score_e5.py, e5/results_e5.json, e5/RESULTS-E5.md.
- progress (2026-11-21, mandatory audit done, round 1): pinned the eight audited e5/ files by sha256
  (audit-e5/r1/SHAS.txt, all intact before and after) and ran four fresh-context auditors on the canonical axes read
  verbatim (correctness from audit-convergence, plus quant-harness/axes/ look-ahead, stats-validity, blind-replication)
  and a false-positive evaluator, each barred from the locked 2021-2022 holdout and from fish.score. Recorded
  `audit-ledger record keranos-e5-revquality 1 --real 1 --latent 1 --fp 2 --budget 3` (rounds=1 budget=3 clean_streak=0
  latent_total=1 state=CONTINUE). Correctness, stats, look-ahead and blind reproduced the FAIL bit for bit (blind rebuilt
  the full panel from the frozen PREREG-E5 + BUILD-E5 + the raw DFP zips alone, 0 mismatches over 1,879 rows, rho -0.0302
  / p_block 0.8166); look-ahead ZERO (every sampled base delivered DT_RECEB <= E, 0 of 54 after E, PENULTIMO in the same
  filing as ULTIMO so LESSON 16 is clear, return observed not censored); the null is only mildly off-centre (+0.006,
  LESSON 14, strengthens the FAIL) and no single company or sector removal flips FAIL -> PASS (worst-case pooled rho
  -0.0125, GAP bootstrap 95% CI [-6.83, -0.33] pp). FP evaluator real 1 / latent 1 / fp 2, none verdict-changing. The one
  REAL finding (correctness, MEDIUM, report-only): score_e5.py sector_read reports the SECTOR_CANON-normalized sector
  concentration as "raw" (published 24 / 15.3% / 53.1%; true raw 26 / 14.33% / 48.55%, BUILD-E5's pre-registered
  reference), read by no verdict input, so it changes no rho/p/verdict/survivor/holdout. Did NOT patch the frozen run:
  re-running score_e5.py appends a 2nd E5 ledger row (rule 5/7); the sector_read code fix is a named follow-up for a
  future E-family reuse (the X1 D-018 F7 precedent). The LATENT off-centre null is the recurring LESSON-14 class
  (carried, not counted); the two FALSE-POSITIVES are the blind company-level basis reading (reproduces events_e5.csv
  exactly) and the undefined top-company rule (rho_without_top negative either way). Folded the audit into
  e5/RESULTS-E5.md (dated section), recorded the E5 row in research/INDEX.md (append-only, prior rows preserved), logged
  D-062. Holdout untouched (mtime 2026-11-05 21:42:55, exactly 1 E5 ledger row). Audit closed at round 1 (the one real
  finding resets the clean streak, but a round 2 is not worth the budget for a report-only mislabel on a non-promotable
  FAIL; the D-003/D-018/D-025/D-040/D-048/D-055 precedent; a budget extension is the operator's call, C-097). Files:
  audit-e5/r1/{correctness,lookahead,stats,blind}/FINDINGS.md, audit-e5/r1/fp/EVAL.md, audit-e5/r1/SHAS.txt.
- next: none. T-017 (E5) is DONE -- FAIL / no survivor / wrong-sign (the revenue-quality divergence signal does not
  predict in the 2023-2025 Brazilian small/mid-cap sample; it points the opposite way), audit-closed round 1, recorded
  in INDEX. The one-thesis slot is now free. The next ready agent task is the P-001 idea queue (pick the idea with the
  clearest economic mechanism and the cheapest clean data, write and sign its PREREG before any data join, search through
  fish.score). Do NOT start P-001 in the same run that closes E5 (the one-step cadence, the T-012/T-013/T-015/T-016
  precedent). Two optional FUTURE harness fixes (each a new, non-result-driven change, not a patch to this run): (a) the
  score_e5.py sector_read raw-vs-normalized concentration mislabel, fixed before the sector_read helper is reused in a
  future E-family thesis (report-only, verdict-irrelevant here); (b) the recurring LESSON-14 off-centre company-block
  null on an unbalanced panel (carried from I1/I12), make a same-size stratified null the default or read near-bar
  verdicts off p_block_strat.

### T-018 E13 going-concern / modified audit opinion as a distress-drift event (new thesis)
- status: dropped (2026-11-22) | owner: agent | holdout: locked
- source: picked 2026-11-22 from the P-001 idea queue, catalog id E13 (family E). DECISIONS-LOG D-063.
- thesis: a modified audit opinion (structured type Com Ressalva / Negativa de Opinião / Adverso) or a going-concern
  material-uncertainty paragraph in a company's ITR or DFP, dated at that filing's own DT_RECEB, predicts a negative
  forward total abnormal return against BOVA11 over a short horizon (post-event drift), small and mid caps. A
  going-concern qualification is the auditor's explicit doubt that the company survives, and a modified opinion is a
  documented distress red flag with negative post-announcement drift in thinly covered names (Menon and Williams 2010;
  Ogneva and Subramanyam 2007). It is a dated timing event with a CLEAN one-sided sign (bad news only), not a persistent
  cross-sectional level, so it sidesteps the B1/B2/J9/X1/E1/E5 company-trait failure mode (LESSONS 12, 15).
- why this over the alternatives (the two P-001 criteria, D-063): clearest mechanism plus cheapest clean data among the
  feasible, not-yet-exhausted catalog rows. Clearest mechanism: a going-concern opinion is the single most unambiguous
  distress signal in the catalog, and its sign is clean (no good-reason confound, unlike I1 debenture meetings or I11
  capital raises, and unlike E14 restatement which failed wrong-sign), so even a null is informative. Cheapest clean
  data: the structured opinion-type extraction is already built AND validated against boilerplate in x1/build_flags.py
  F6 (D-016, C-068 / LESSON 9 solved); the source zips are on disk (ITR 2020-2026 in j9/itr-zips, DFP 2021-2026 in
  ../deep-research/raw/dfp); dates are point-in-time by DT_RECEB (LESSON 2, 20); the J9 price and BOVA11 infra supports
  abnormal returns from arbitrary event dates (E14/I1 precedent). Rejected: E6/E7 (a 3rd/4th cross-sectional forensic
  ratio, the same 0-for-6 trait shape, no clean timing sign); I11 (a private capital increase shares I1's
  routine-versus-distress confound, a likely uninformative null); J9/J10/K1 (the PGFN company-trait family, known
  fail); FRE-11/M6 (look-ahead, rejected D-019); E11 (supplier-finance NL text, the C-068 trap); M2 (needs options
  data not on disk); I7 (first-RJ, clearest distress but too sparse, the E14/I6 DROP risk).
- disclosed concerns, carried to the event-set and feasibility gate (the next step), before any prereg or join: (1)
  DENSITY is the binding question. Modified + going-concern filings over the 217 J9 roots, deduped to distinct
  filing-events in the 2023-2025 window, may be near the >=50 floor (the E14/I6 sparse-null DROP risk). The gate
  decides PROCEED or DROP. (2) A standing going-concern opinion re-fires on consecutive filings (ITR Q1/Q2/Q3 + the
  annual DFP), so the event must be keyed (root, DT_RECEB) and a mechanism choice pinned in the PREREG: the FIRST
  modified/going-concern filing (a fresh-distress event) versus every such filing (which autocorrelates and
  double-weights the distressed company, LESSONS 3, 13). (3) Point-in-time by DT_RECEB; the yearly open-data file holds
  the latest version only (LESSON 17), and a report restated after E has its DT_RECEB after E and drops (LESSON 20).
  (4) Overlap with X1: X1 used the opinion as ONE of 7 annual cross-sectional exclusion flags (INCONCLUSIVE, driven by
  F5 not F6); a standalone event study at each DT_RECEB is a distinct test, but disclose it. (5) Salience: a
  going-concern opinion is public and salient, so the tradeable form is under-reaction drift in thinly covered
  small/mid-caps (the F1/B1/X2 pattern), not the immediate reaction.
- progress (2026-11-22): picked E13. Verified on disk (C-012, signal-side only, NO return joined, no fish.score, no
  prereg): the parecer zips are present (DFP 2021-2026 in ../deep-research/raw/dfp/, ITR 2020-2026 in j9/itr-zips/), the
  structured opinion-type column is populated (DFP 2024 across all listed companies: 39 Negativa de Opinião + 34 Com
  Ressalva + 5 Adverso = 78 modified opinions, plus the going-concern emphasis in TXT_PARECER_DECL), and the X1 F6
  extraction (x1/build_flags.py, the structured-field + validated emphasis-heading rule) is on disk to reuse. No signal
  joined a return. No fish.score ran. No frozen PREREG/SURVIVORS/ledger/holdout touched. This fills the one-thesis slot
  (T-018 now in flight; do NOT pick a second thesis).
- progress (2026-11-22, event set verified + DROPPED at the gate): wrote and ran BASE/e13/characterize_events.py and
  BASE/e13/EVENT-SET.md (output e13/event_set.json). Signal side only: no return joined, no fish.score (0 E13 rows in
  fishing/ledger.csv, positive control X1=5, C-050), no prereg signed, holdout untouched (b2/px_acn_holdout.parquet mtime
  2026-11-05). The event is a modified / going-concern auditor report (X1 F6 rule verbatim, D-016: structured type for the
  modified leg, the validated emphasis heading for the going-concern leg), dated at its DT_RECEB, over the 217 J9 roots,
  DT_RECEB in 2023-2025. Density: every flagged filing = 154 events but only 25 distinct companies; first per company = 25
  (BELOW the 50 floor); fresh onset (earliest-ever flagged filing in window, not left-censored) = 11 (BELOW). 14 of the 25
  in-window companies carry a standing opinion predating the window; 13 of the 25 fire 8 to 12 filings each.
  VERDICT at the event-set gate: DROP (D-064). The clean timing event (fresh distress onset, the thesis's premise) fires
  11 times over three years, far below the 50 floor and sparser than E14 (58) and I6 (21) -- a pre-determined
  INCONCLUSIVE-by-floor with a degenerate company-block null (the E14 sparse-null class, D-024). The only count-clearing
  framing (every flagged filing, 154) sits on 25 companies observed about six times each: a going-concern opinion is a
  persistent cross-sectional level, not a dated timing event, so it is the B1/B2/J9/X1/E1/E5 company-trait failure mode
  (LESSONS 1, 12, 15) the thesis claimed to sidestep, on a weak ~25-block null. The trusted estimator is unpowered and the
  only powered one is the trap -- the I6 shape (D-042). Dropping protects the evidence and the one-shot fish.score / slot.
  Standalone value captured in e13/EVENT-SET.md + event_set.json. Files: e13/characterize_events.py, e13/EVENT-SET.md,
  e13/event_set.json.
- next: none. T-018 (E13) is dropped at the event-set gate (D-064). The one-thesis slot is now free. The next ready agent
  task is the P-001 idea queue (pick the idea with the clearest economic mechanism and the cheapest clean data, write and
  sign its PREREG before any data join, search through fish.score). Do NOT start P-001 in the same run that dropped E13
  (the one-step cadence, the T-012/T-013/T-014 precedent). An auditor-opinion event study is revivable only with a broader
  priced small/mid universe (an operator price download), which would be a new thesis, not a revival of E13.

### T-019 E10 short-term debt share as a refinancing / rollover-risk signal (new thesis)
- status: done (2026-11-23) | owner: agent | holdout: locked
- source: picked 2026-11-22 from the P-001 idea queue, catalog id E10 (family E). DECISIONS-LOG D-065.
- thesis: a high and rising share of short-term debt predicts a lower forward total return against BOVA11, small and
  mid caps. Primary measure = short-term loans and debentures (BPP 2.01.04) over total loans and debentures
  (2.01.04 + 2.02.01), a ratio in [0,1]. A firm that funds short must refinance soon; over 2023-2025 the Selic sat
  near 15%, so a near-term rollover is punishing, which is a documented distress / under-performance channel (the
  debt-maturity and refinancing-risk literature: Almeida, Campello, Laranjeira, Weisbenner 2012; Valenzuela 2016). It
  is a cross-sectional trait scored at each J9 rebalance date, so the company-block null is the correct null and a PASS
  is a ranking result, not a timing signal (LESSONS 12, 15). The CHANGE of the share is the within-company flow that
  separates a real rollover signal from a static funding-style trait; the within-company split and the signal-shift
  placebo go in the PREREG, not only the audit (LESSON 15). It is a different mechanism from the just-failed E1
  (aggregate accruals) and E5 (revenue quality): E10 reads the financing structure alone.
- why this over the alternatives (the two P-001 criteria, D-065): clearest mechanism plus cheapest clean data among the
  feasible, not-yet-exhausted catalog rows, and the row least pre-doomed to the arc's two failure modes. Cheapest clean
  data: the two inputs are structured balance-sheet codes (2.01.04, 2.02.01) in the on-disk DFP zips
  (../deep-research/raw/dfp/) and ITR zips (j9/itr-zips/) that x1/build_fundamentals.py already reads with the
  point-in-time first-DT_RECEB machinery (LESSONS 17, 20); no operator download, no PDF, no free-text match (no C-068 /
  LESSON 9 trap). Dense and bounded: a [0,1] ratio, 451 listed companies carry both codes in DFP 2024 alone (see
  progress), so the 217-root subset is about E1/E5 scale and clears the >=50 floor several times over (not the I6/E13
  sparse DROP), and a bounded ratio has no denominator blow-up (the LESSON 9 risk that E8 interest-coverage and E9
  net-debt/EBITDA carry). Rejected: E2 (near-duplicate of the failed E1), E3/E4 (Beneish/Dechow composites of the
  failed accrual + receivables inputs), E6/E7 (narrower quality signals, weak small-cap return sign), E8/E9 (same
  mechanism but unbounded denominator, E9 also needs the DVA member), E11 (notes-only text match, C-068 trap),
  E12/E13 (the sparse-null class E13 just dropped at, D-064), the remaining I-family events (sparse / PDF-gated /
  routine-vs-distress confounded; I7, I11 rejected D-063), J/K/P/R (the B1/B2/J9/K1 company-trait family), and M/U
  (need options / microstructure / external-mirror data not on disk).
- disclosed concerns, carried to the event-set and feasibility gate (the next step), before any prereg or join: (1)
  the SHARE level carries a sector / funding-style trait component, so the within-company CHANGE and the within-company
  split must do the work of separating a flow from a trait (the event-set gate will measure the between/within variance
  share, as E1 gave 0.47 and E5 0.39). (2) E10 shares the structured-financials source with the failed E1 and E5, so
  the prior is low; disclose it, the company-block null and the untouched holdout protect the evidence, and the gate
  measures the redundancy with E1/E5 before any prereg. (3) ONE primary (the level share) to avoid the I12 two-arm
  multiplicity; the change form is a report-only companion unless the event-set gate shows the level is pure trait.
  (4) point-in-time by first DT_RECEB (LESSONS 17, 20); a filing restated after E drops. (5) quarterly ITR computation
  is possible and adds within-company variation, a choice to pin at the event-set / prereg step.
- progress (2026-11-22): picked E10. Verified on disk (C-012/C-050, signal-side only, NO return joined, no fish.score,
  no prereg): the DFP zips 2021-2026 (../deep-research/raw/dfp/) and ITR zips (j9/itr-zips/) are present; the DFP
  BPP_con member carries the standard CD_CONTA column; DFP 2024 BPP_con holds 906 rows at code 2.01.04 and 926 at
  2.02.01, resolving to 451 distinct listed companies with both codes at the ÚLTIMO exercise (427 with positive total
  debt, 93% with a positive short-term leg) -> abundant power, not the I6/E13 sparsity DROP. Invariants intact:
  fishing/ledger.csv 150 data rows with 0 E10/E9/E8 rows (positive control: the grep returns the real rows, C-050),
  holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55. No signal joined a return. No fish.score ran.
  No frozen PREREG/SURVIVORS/ledger/holdout touched. This fills the one-thesis slot (T-019 now in flight; do NOT pick a
  second thesis).
- progress (2026-11-22, event-set gate: PROCEED): wrote and ran BASE/e10/characterize_events.py (output
  e10/event_set.json, write-up e10/EVENT-SET.md). Signal side only: no return joined, no fish.score (0 E10 rows in
  fishing/ledger.csv, 150 real data rows present as positive control, C-050), no prereg signed, holdout
  b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55 before and after. The signal is the short-term debt
  share = BPP 2.01.04 / (2.01.04 + 2.02.01), bounded [0,1], from the one annual DFP base delivered <= E over the 217 J9
  roots, reusing x1/build_fundamentals.py point-in-time machinery. Findings: (0) a LAYOUT GUARD is required — code
  2.02.01 is "Depósitos" for 10 banks and 2.01.04 is "Capitalização" for 2 insurers (the E5 financial-layout trap), so
  both codes must carry DS "Empréstimos e Financiamentos"; drops 0 J9 events but mechanically required. (1) DENSE: 1,804
  rows, 207 companies, 170-193/date, >=50 floor cleared 3.4x (matches E1/E5, not the I6/E13 sparse DROP). (2) LESSON 9:
  14 rows total debt < R$1mi, 21 < R$10mi; near-debt-free firms pin share at 0/1 (root 14110585 share 1.0 on R$132k) ->
  a pre-registered minimum-debt floor is mandatory. (3) between-company variance share 0.78 (vs E1 0.47, E5 0.39, the
  most trait-like of the arc; lag1 0.92) -> the level is a stable funding-style trait. (4) the CHANGE is mean-zero
  symmetric (921 up/852 down), no distress-directional flow. (5) nearly orthogonal to failed E1 (Pearson -0.146) and E5
  (Pearson -0.049). (6) 26 sectors, top-1 13.5%. Decision D-066: PROCEED — E10 meets none of the harness DROP triggers
  (all prior DROPs were sparsity/look-ahead/data-unavailability), the company-block null is well-powered and
  non-degenerate, and the primary is a cross-sectional RANKING claim for which the trait dominance is consistent (not
  the B1/B2/J9/X1 timing-claim-refuted-by-trait failure). The LEVEL stays the single primary; the CHANGE stays
  report-only (its mean-zero symmetry means elevating it would be worse, decided pre-join, not a LESSON-21 change). The
  prior of a PASS is the lowest of the arc (a funding-style tilt, 6 prior traits failed), disclosed; the untouched
  holdout protects the evidence either way. No frozen PREREG/SURVIVORS/ledger/holdout touched.
- progress (2026-11-22, PREREG SIGNED): wrote and froze BASE/PREREG-E10-short-term-debt-share.md (sha256
  537f0ff9...835f, snapshot prereg_snapshots/537f0ff9...835f.md per LESSON 19 re-hashed to match, signature with
  signed_at_utc 2026-11-22T08:11:45Z), signed before any join of the share with a return. Verified first (C-012/C-050):
  0 E10 ledger rows in fishing/ledger.csv (positive control: 150 real data rows, last E5-primary, grep works), holdout
  b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55. The prereg pins all 9 items from e10/EVENT-SET.md.
  Three choices had latitude, decided now pre-join/pre-result (not a LESSON-21 change), D-067: (1) minimum-debt floor =
  total loans+debentures < R$ 10 mi excluded (economic ground: rollover risk needs material debt; drops the 21
  near-debt-free micro-filers; R$ 1 mi and no-floor are report-only sensitivities; the share is bounded [0,1] and the
  verdict is a rank statistic, so no signal winsorization enters the verdict). (2) drop the 2023-12-08 near-duplicate
  date (9 effective dates), identical mechanism/precedent to E1 (D-051) / E5 (D-058) — same FY2022 annual base, ~97%
  window overlap. (3) total returns in the search, not price-only (12-month horizon, LESSON 6, the X1/E1/E5 precedent).
  The 0.78 between-company trait dominance is pinned up front as the honest central limit: the primary is a
  cross-sectional funding-style RANKING claim read by the company-block null, the within-split + signal-shift placebo
  describe a PASS, they do not rescue it. The 6 h agent-work cap starts at the signature. No frozen artifact edited.
- progress (2026-11-22, BUILD-E10 dated): wrote and dated BASE/e10/BUILD-E10.md, the construction-decisions doc (the
  e5/BUILD-E5.md, e1/BUILD-E1.md, x1/BUILD-X1.md and j9/DECISIONS.md analog), before any code and before any join of the
  share with a return (LESSON 21). Decision D-068. It fills the construction below the frozen PREREG-E10 (sha256
  537f0ff9...835f, confirmed intact this run): build_e10.py REUSES e10/characterize_events.py (root, read, pick, to_float,
  load_store, share, panel_e10) bit for bit, signal = -share; the layout guard reads the structured DS_CONTA field (not
  free text, so no C-068 trap); the R$ 10 mi floor is applied in build_e10.py after the share (panel_e10 does not floor);
  the (lr,e) key + uniqueness assertion (LESSON 13), the drop of 2023-12-08 (193 computable rows), the 12-month total
  excess return join (ret_total - bova, D-067), the quintile GAP (rank by share ascending, k_d=max(1,floor(0.2*n_d)),
  tie-break (share,lr)), winsorized-return GAP, median spread, leave-one-out, floor sensitivity (R$1mi / no floor),
  all-10-dates sensitivity, the within-company demean + circular-shift placebo (LESSONS 12, 15, classify not flip), the
  CHANGE companion (delta, scored -delta, report-only per Finding 3), sector-label normalization, and every missing-input
  counter. Verified on disk (C-012/C-050): ledger 151 lines (header + 150 tries) with 0 E10 rows (positive control:
  name is column 2, so `,E10-`=0 while `,E5-`/`,E1-`=1 each — a true absence), j9/events_j9.csv carries
  ret_total/bova/sector over 1,879 events, fish.py exposes score/block_p/block_p_stratified/spearman, DFP zips 2021-2026
  and x1/build_fundamentals.py present, holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55. The
  instrument-validity gate was checked (CASE-level keying, structured-field guard not keyword, placebo negative control,
  external fresh-context audit, pre-committed bars + floor); items 10-12 do not apply (fully-observed 12-month window,
  forward cross-sectional test, fixed universe). Did NOT write build_e10.py or call fish.score this run (one-step
  cadence). No frozen PREREG/SURVIVORS/ledger/holdout touched.
- progress (2026-11-22, panel built + verified): wrote BASE/e10/build_e10.py (BUILD-E10 section J step 1) and ran it. It
  reconstructs the short-term debt share per J9 event by reusing the e10/characterize_events.py functions (root, read,
  load_store, panel_e10, pick, share, to_float) bit for bit, applies the layout guard (item 10a) and the R$ 10 mi
  minimum-debt floor (item 10b, after the share), joins the 12-month total excess return (ret_total - bova), applies the
  2023-12-08 drop and the computability drops, asserts the (lr,e) key uniqueness (LESSON 13) and the no-j9-event
  integrity count, and writes e10/events_e10.csv (1,879 rows: 1,592 scored, 75 non-computable, 193 on the dropped date,
  19 below the floor) and e10/build_e10_counts.json. It calls NO fish.score and reads NO holdout. Reconciliation vs
  event_set.json is all-pass (C-012): computable 1,804; non-computable 75 (72 total-debt <= 0 + 3 no-DFP <= E);
  2023-12-08 computable 193; the all-10-date sub-floor characterization reproduces (21 below R$ 10 mi, 14 below R$ 1 mi);
  rows sum 1,879; scored + floor + no-return == computable-on-9-dates (1,611); every scored (lr,e) key unique; no-j9-event
  0; individual basis 0; bank/insurer layout 0. Panel = 1,592 scored cells, 203 companies, 9 dates, 168-189 names/date
  (>= 50 floor cleared ~3.4x). The floor drops 19 of the 21 sub-R$ 10 mi rows (2 fall on the dropped 2023-12-08 date,
  counted there). Hand-checked root 14110585 bit for bit vs the characterize extremes (share to 4 dp, total_debt exact):
  all 10 of its micro-debt rows dropped by floor or date, none scored. Decision D-069: do NOT score in the same run as the
  build (the one-step cadence; the E14 D-023 / E1 D-053 / E5 D-060 precedent). Verified (C-012/C-050): exactly 0 E10 rows
  in fishing/ledger.csv (150 data rows, positive control E5-primary + E1-primary present), holdout
  b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55. No frozen PREREG/BUILD/SURVIVORS/ledger row/holdout
  touched. Files: e10/build_e10.py, e10/events_e10.csv, e10/build_e10_counts.json.
- progress (2026-11-23, scored once): wrote BASE/e10/score_e10.py and ran it (outputs e10/results_e10.json,
  e10/RESULTS-E10.md). VERDICT INCONCLUSIVE (BUILD-E10 item 15), pending the mandatory fresh-context audit (rule 6). One
  new ledger row X/E10-primary (1,592 scored cells, 203 companies, 9 dates): rho +0.0848, company-block p 0.0265
  (stratified 0.0945), years_same_sign False (by year 2023 +0.028 / 2024 -0.008 / 2025 +0.194), rho_without_top +0.0721
  (top 38456921). Not a PASS (p_block 0.0265 >= the strict 0.01 bar AND the sign is not stable across the three years),
  not a FAIL (rho 0.0848 > 0.02 and p_block 0.0265 < 0.05) -> INCONCLUSIVE. The honest read, as the PREREG disclosed up
  front: the share is 78% a between-company funding-style trait, so this is a weak, unstable cross-sectional tilt, not a
  tradeable rank. Trap-defense (classifies, does not flip): within-company rho_within -0.03 over 1,585 demeaned pairs
  (92/196 multi-date companies own-sign positive), circular-shift placebo max|rho| 0.128 >= the true 0.0848 -> a
  between-company reading, not within-company timing (the expected B2/J9/X1 shape given 0.78 between). Report-only: GAP
  +19.16 pp (2023 +8.4 / 2024 +5.9 / 2025 +35.1, one-year driven), winsorized GAP +19.21 pp, median spread +11.71 pp,
  LOO rho min 0.0721; floor sensitivity moves nothing material (R$ 1 mi p 0.0235, no floor p 0.0165); all-10-dates rho
  0.0807 p 0.0275; sector-neutral rho 0.0947; quintile tails low mean -0.152 vs high mean -0.339, per-date GAP sign test
  8+/1- p 0.039; the CHANGE companion (delta) rho +0.0275 p 0.0965 (mean-zero, weak), report-only, never promoted.
  Decision D-070: no holdout opens (INCONCLUSIVE is not a survivor; hard constraint 1), no fish.py edit, no second
  fish.score. Verified (C-012/C-050): ledger grew 151 -> 152 lines with exactly 1 E10 row (positive control E5-/E1-
  present), holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55. No frozen PREREG/SURVIVORS/BUILD/prior
  ledger row/holdout touched. Files: e10/score_e10.py, e10/results_e10.json, e10/RESULTS-E10.md.
- progress (2026-11-23, mandatory audit done, round 1): pinned the 9 audited files by sha256 (audit-e10/r1/SHAS.txt, all
  intact; PREREG matches 537f0ff9, fish.py d5aebe50) and ran four fresh-context auditors on the canonical axes read
  verbatim (correctness from audit-convergence, plus quant-harness/axes/ look-ahead, stats-validity, blind-replication)
  and a false-positive evaluator, each barred from the locked holdout and from writing outside its scratch dir. Recorded
  `audit-ledger keranos-e10-debtmaturity 1 --real 1 --latent 0 --fp 3 --repo .../e10 --budget 3` (rounds=1 clean_streak=0
  state=CONTINUE; scoped to e10/ because keranos-x1-redflag still holds the BASE scope, the E14/E1/E5/I12 precedent).
  Correctness and look-ahead ZERO (0/1592 scored events use a DFP base delivered after E; restatement fallback reaches
  backward only); blind reconciled bit-for-bit (rho +0.08476, INCONCLUSIVE reproduced, counts 1879->1804->193->19->1592).
  The stats MEDIUM (S-1: item15_verdict reads the non-stratified block_p 0.0265, off-centre on this unbalanced panel per
  LESSON 14; the valid same-sample stratified null 0.0945 is FAIL-side) was ruled FALSE-POSITIVE by the evaluator because
  the outcome is invariant (INCONCLUSIVE and FAIL both open no holdout, PASS independently blocked) -- the I1 S-1 class;
  it is disclosed in RESULTS as the FAIL-boundary reading so the record does not read as a near-miss. S-2 (FM drop
  justified) and S-3 (sector sharpening) also FALSE-POSITIVE. REAL=1 is B-1 (LOW, report-only): miss_breakdown omits the
  3 "no-DFP-delivered-<=E" rows (root 43776517); non_computable 75 / computable 1804 are counted independently, so no
  verdict-entering number is affected; the one-line counter fix is a named future harness follow-up, NOT patched into the
  frozen run (rule 7). Decision D-071. Folded the audit into e10/RESULTS-E10.md, recorded the E10 row in research/INDEX.md.
  Verified (C-012/C-050): holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55, fishing/ledger.csv still
  exactly 1 E10 row (positive control E5-/E1- present). No frozen PREREG/SURVIVORS/BUILD/prior ledger row/holdout touched.
  Files: audit-e10/r1/{correctness,lookahead,stats,blind}/FINDINGS.*, audit-e10/r1/fp/EVAL.md, audit-e10/r1/SHAS.txt.
- next: none. T-019 (E10) is DONE -- INCONCLUSIVE as computed / FAIL-boundary under the valid stratified null / no survivor
  / company trait (0.78 between-company), audit-closed, recorded in INDEX. The one-thesis slot is now FREE. The next ready
  agent task: T-007 is done, T-005 blocked on operator (COTAHIST download), so the next pick is the P-001 idea queue. Do
  NOT start P-001 in the same run that closes T-019 (one-thesis cadence; the E14 D-024 precedent). One optional future
  harness fix (non-result-driven, not a patch to this run): the characterize_events.py miss_breakdown counter (B-1) and,
  separately, item15_verdict reading the stratified block_p near the bar (the recurring LESSON 14 / I1 S-1 class).

### T-020 I10 fato-relevante burst as a disclosure-intensity timing signal (new thesis)
- status: done (2026-11-24) | owner: agent | holdout: locked
- source: picked 2026-11-23 from the P-001 idea queue, catalog id I10 (family I). DECISIONS-LOG D-072.
- thesis: an abnormal BURST of Fato Relevante filings, measured as a company's trailing material-fact count against its own
  longer-run base rate, predicts a lower forward total return against BOVA11, small and mid caps. The count is read from the
  structured `Categoria = "Fato Relevante"` field of the CVM IPE index (no free-text match, so no C-068 / LESSON 9 trap),
  dated by `Data_Entrega` (first delivery, LESSONS 2, 20). The signal is a WITHIN-company flow (a deviation from the firm's
  own disclosure rate), not a static balance-sheet level, so it is a different class from the eight cross-sectional traits
  that failed (A1, B1, B2, J9, E1, E5, E10, X1) and directly targets the timing dimension (LESSONS 12, 15). Mechanism: a
  cluster of material-fact disclosures signals heightened uncertainty and adverse information flow (restructuring, litigation,
  management or control change), which in thinly-covered small caps is a documented negative-drift channel (the disclosure-
  intensity / information-uncertainty literature).
- why this over the alternatives (the two P-001 criteria, D-072): clearest feasible mechanism plus cheapest clean data among
  the not-yet-exhausted catalog rows, and the row least pre-doomed to the arc's two failure modes. Cheapest clean data: the
  input is one structured field in the on-disk `cvm-cache/ipe/` index (2022-2026), joined to the 217 J9 roots on the CNPJ
  first-8; no operator download, no PDF, no free-text keyword match. Dense: 6,189 FR rows fall on the J9 roots over 2022-2025
  and all 217 roots file at least one, so the cross-section at each J9 rebalance clears the >= 50 floor several times over
  (not the I6 / E13 sparse DROP). Within-company flow: the burst-vs-own-base framing is a deviation, not a level, so it is the
  one design in the queue that attacks the between-company trait dominance head-on rather than adding a ninth trait.
  Rejected: FRE-9 net share issuance (the clearest-sign anomaly left, but the share-count source is the FCA/FRE dataset, NOT
  on disk, so it needs a download AND is exposed to the LESSON 17 "open-data holds only the latest version" look-ahead
  hazard); the remaining slow traits E6/E7 (narrow quality, weak small-cap sign, D-065), E8/E9 (unbounded denominator,
  LESSON 9), E11 (notes text match, C-068); the distress-specific events I2/I7/I9 (the clearest sign but a keyword match on a
  sparse subset -> text trap plus sparse DROP, the E13/I6 class); I5 (overlaps the dropped I6, text-gated); J/K/P/R (the
  company-trait family); M/U (data not on disk).
- disclosed concerns, carried to the event-set and feasibility gate (the next step), before any prereg or join: (1) DIRECTION
  AMBIGUITY is the central risk. A burst mixes good news (a large contract, an acquisition) with bad (distress, litigation),
  so a signed signal can wash to zero. The event-set gate will decide whether a one-sided distress reading is defensible; if
  not, the honest verdict is INCONCLUSIVE / FAIL, which is a recorded result that closes the disclosure-intensity idea for
  this universe. This is the I1 routine-vs-distress confound handled the I1 way: pin the sign up front, disclose the two-sided
  risk, do not tune after the result. (2) the burst metric needs a base window and a measurement window; both must be pinned
  at the event-set / prereg step from the data shape, not after any return is seen (LESSON 21). (3) a big-cap files more FRs
  structurally, so the metric must be the deviation from the firm's OWN base, and the event-set gate will measure the
  between/within variance share (as E1 gave 0.47, E5 0.39, E10 0.78) to confirm the within-company part is non-degenerate.
  (4) point-in-time by `Data_Entrega`; a restated / re-filed FR (`Versao` >= 2) must be keyed to its first delivery
  (LESSONS 2, 20) and company-days deduped (LESSON 13). (5) the leading design is the cross-sectional-at-J9-rebalance form
  (reuse the frozen J9 pipeline and the E10 scaffolding, company-block null, within-split + circular-shift placebo), with an
  event-study form as the alternative; the choice is pinned at the event-set / prereg step.
- progress (2026-11-23): picked I10. Verified on disk (C-012/C-050, signal-side only, NO return joined, no fish.score, no
  prereg): `cvm-cache/ipe/ipe_cia_aberta_2022..2026.csv` are present and carry the structured fields (CNPJ_Companhia,
  Codigo_CVM, Categoria, Tipo, Especie, Assunto, Data_Entrega, Versao). `Categoria = "Fato Relevante"` is a dense structured
  value: 10,882 FR rows across all companies 2022-2025, of which 6,189 fall on the 217 J9 roots (per year 1,493 / 1,456 /
  1,597 / 1,643), and every one of the 217 roots files at least one FR (join on CNPJ first-8, 100% coverage). The per-(root,
  year) FR count has median 6, mean 7.65, max 86, p90 16 over 809 (root, year) cells, so a trailing rate and a deviation are
  computable for nearly every name at every J9 date -> dense, not the I6 / E13 sparse DROP. Within-company variation is real:
  204 roots carry >= 3 years, the median within-root stdev of the annual FR count is 2.12 (on a mean of ~7.65), and 32 roots
  show a clear burst year (max annual >= 2x their own mean and >= 3), so the burst-vs-own-base metric is non-degenerate.
  Invariants intact: `fishing/ledger.csv` 152 lines with 0 I10 rows (positive control: `,E10-` and `,E5-` each return 1, a
  true absence), holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05 21:42:55. No signal joined a return. No
  fish.score ran. No frozen PREREG / SURVIVORS / ledger row / holdout touched. This fills the one-thesis slot (T-020 now in
  flight; do NOT pick a second thesis).
- progress (2026-11-23, event-set gate done): PROCEED to the pre-registration (D-073). Wrote and ran
  `BASE/i10/characterize_events.py` (output `event_set.json`, write-up `BASE/i10/EVENT-SET.md`), signal side only: no return
  column read (only j9 `size`/`sector`), no fish.score, no prereg. Pinned from the data shape: primary measure `excess =
  n_recent - base_count*(90/365)` (90-day recent FR count vs the firm's own 365-day base rate), structured `Categoria = "Fato
  Relevante"`, dated at the first `Data_Entrega` (LESSON 20; only 37/12,950 protocols multi-version). Core result (Finding 1):
  the DEVIATION is 84% within-company (between-company variance share 0.16), the LOWEST of the arc, vs the LEVEL at 0.48 — the
  first design that escapes the between-company trait dominance, and the gate proved it. Finding 2: `excess` is orthogonal to
  size (Spearman -0.037) while the base rate tracks size (+0.31), so the burst is not a size tilt (T-020 concern 3 cleared).
  Dense: 1,879 cells, 217 companies, 10 dates, 177-202 names/date, >= 50 floor cleared 3.54x; 216 clear bursts. Honest central
  risk (Finding 3): DIRECTION AMBIGUITY — FR carries no structured subtype (`Tipo`/`Especie` empty for all 7,402 listed
  protocols), so the one-sided sign rests on the economic prior alone; handled the I1 way (pin sign, disclose, no post-result
  split). Cross-sectional-at-J9-rebalance form pinned; panel keyed (root, e), FR deduped to first delivery; near-duplicate
  2023-11-30/12-08 dates read through the company-block null (LESSON 3). C-012 hand-check reproduced (root 43776517, excess
  10.548). Invariants intact: ledger 152 lines / 0 I10 rows, holdout mtime unchanged 2026-11-05. No frozen artifact touched.
- progress (2026-11-23, prereg SIGNED): wrote and froze `BASE/PREREG-I10-fato-relevante-burst.md` (sha256
  cae40e04...3074, snapshot `prereg_snapshots/cae40e04...3074.md` per LESSON 19, signature
  `PREREG-I10-fato-relevante-burst.md.signature` with signed_at_utc 2026-11-23T08:15:18Z), signed BEFORE any join of the
  signal with a return. Verified first (C-012/C-050): fishing/ledger.csv 152 lines, 0 I10 rows (positive control `,E10-`
  = 1), holdout mtime unchanged 2026-11-05 21:42:55, IPE on disk covers 2022-2026, the 10 J9 dates with the near-duplicate
  pair present. No fish.score ran, no frozen artifact / ledger / holdout touched. Two design choices decided now,
  pre-join, on the mechanism (D-074). (1) Return horizon = 21 trading days primary (63-day report-only): I10 is a
  transient within-company flow (deviation 0.16 between-company), so it uses the short-horizon E14 / I1 abnormal-return
  leg (price-only search, total holdout), NOT E10's 12-month trait horizon; no J9 date's 21-day forward window hits the
  2025-12-30 price edge, so no end-of-calendar truncation. (2) Dropped the near-duplicate 2023-12-08, keeping 2023-11-30
  (9 effective dates; all-10 report-only) — the 90-day windows overlap ~91% and the forward windows share December 2023,
  so scoring both double-weights a near-identical 2023 cross-section; this diverges from EVENT-SET item 5 (keep 10) for
  the pooled-rho double-weighting reason, and matches the E1 / E5 / E10 drop on the same J9 schedule. Primary: `-excess`
  from the structured `Categoria = "Fato Relevante"` field, cross-sectional at the 9 J9 dates over 217 roots,
  company-block null via fish.score, mandatory within-split + circular-shift placebo, E10 / I1 / J9 conjunctive bar; 180-d
  window / level / pois_z / ratio / 63-d / GAP all report-only (one primary, no I12 two-arm multiplicity). Pinned limits:
  DIRECTION AMBIGUITY (FR has no structured subtype, one-sided sign on the prior; null = clean INCONCLUSIVE / FAIL) and
  the holdout needs IPE 2020-2021 (not on disk -> operator download, hard stop, only on a search PASS).
- progress (2026-11-23, BUILD-I10 dated): wrote and dated `BASE/i10/BUILD-I10.md`, the construction-decisions doc (the
  e10/BUILD-E10.md / i1/BUILD-I1.md / e14/BUILD-E14.md analog), before any code and before any join of the signal with a
  return (LESSON 21). No fish.score ran, no holdout read, no frozen PREREG / SURVIVORS / ledger row edited. Verified first
  (C-012 / C-050): fishing/ledger.csv 152 lines, 0 I10 rows (positive control `,E10-` and `,E5-` each 1), holdout
  b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55, j9/events_j9.csv 1,879 cells ALL carrying a non-empty
  ticker + ret_total (0 empties), event_set.json per-date counts and variance numbers re-read (between DEVIATION 0.1614 /
  LEVEL 0.4837, size Spearman of excess -0.037, 2023-12-08 = 202 cells). BUILD-I10 pins the gaps the frozen PREREG
  (sha256 cae40e04...3074) leaves open and records TWO new construction choices, both decided pre-join / pre-result on
  the mechanism (D-075): (1) reuse the audited J9-resolved ticker per (root, date) cell and swap only the exit horizon to
  21 trading days, NOT a second FCA max-ADV resolution (the I1/E14 path needed that only because their event sets were
  not the J9 panel; I10 IS the J9 panel, so reuse keeps the cross-section identical in membership to E1/E5/E10 and adds
  no post-hoc resolution parameter); (2) entry = bisect_left(P.cal, E), the first trading day ON OR AFTER E (the I1
  control-cell mechanics, PREREG "on or after E"), NOT b1.start_idx (bisect_right = D+1) — the strict [E-90, E) window
  makes E's open look-ahead clean. I10 is a hybrid: J9/E1/E5/E10 signal + null, E14/I1/I12 21-day return leg from
  b1/px_acn.parquet. Decision D-075.
- progress (2026-11-23, panel built + verified): wrote `BASE/i10/build_i10.py` (BUILD-I10 section J step 1) and ran it.
  It joins the burst with the 21-day return but calls NO fish.score and reads NO holdout. Reuses the characterize_events.py
  helpers and window arithmetic (item 6) and the b1 price machinery (items 10-14). Verified (C-012): the signal
  reconciliation against the independently-run event_set.json is ALL-PASS on 12 checks — n_cells 1,879, 217 companies, 10
  dates, per-date counts, excess sign split 821/992/66, between LEVEL 0.4837 / DEVIATION 0.1614, size Spearman of excess
  -0.037298 / base_count 0.306518 / level 0.212356, degeneracy 216, and the anchor root 43776517 2024-07-18 (n_recent 14,
  base_count 14, expected 3.452055, excess 10.548). Dropped 2023-12-08 (202 cells, D-074), leaving 1,677 signal cells over
  the 9 effective dates. Return-side drops: 6 liquidity, 78 spike/missing-price, 0 end-of-calendar, 0 no-ticker, 0
  no-trading-day, 0 missing-BOVA11 — so 1,593 scored cells, 212 companies, 165-192 per date (>= 50 floor cleared ~3.3x on
  the thinnest date 2025-10-17). Every (lr, e) key unique (the LESSON 13 asserts passed). The anchor hand-checks end to
  end: root 43776517 = SBSP3, entry 2024-07-18, stock +0.193466 / BOVA11 +0.039761 / abnormal +0.153705, scored. Output
  events_i10.csv (1,879 rows, drop_reason on the non-scored) + build_i10_counts.json. Invariants intact:
  fishing/ledger.csv 152 lines / 0 I10 rows, holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55. No
  frozen PREREG / SURVIVORS / ledger row / holdout touched. Did NOT score in the same run that built the panel (the D-023
  one-step cadence: the fish.score call is a one-shot irreversible ledger write, kept in a separate context from the build
  to avoid confirmation bias; BUILD-I10 section J makes build / score / audit one step each).
- progress (2026-11-24, scored once): wrote `BASE/i10/score_i10.py` (BUILD-I10 section J step 2) and ran it. One
  `fish.score(name="I10-primary", family="I10", rows, returns="price-only", n_perm=2000, seed=11)` call on the 1,593
  scored cells `[(lr, e, -excess, abnormal)]`, appending exactly one `I10` row to `fishing/ledger.csv` (152 -> 153
  lines, 0 -> 1 `I10`, positive control `,E10-` = 1). VERDICT INCONCLUSIVE (BUILD-I10 item 18, pending the mandatory
  audit): rho 0.05, company-block p 0.0255 (stratified 0.047), years_same_sign False, rho_without_top 0.0442, events
  1,593. Not a PASS (p_block not < 0.01, sign not same across 2023/24/25); not a FAIL (rho 0.05 > 0.02, p_block < 0.05).
  The pre-registered likely outcome under DIRECTION AMBIGUITY (FR has no structured good/bad subtype; a mixed burst
  washes the signed effect toward zero). Trap-defense (descriptive, no PASS to classify): rho_within 0.035 ~ pooled
  0.05, circular-shift placebo max |rho| 0.0462 (as strong as the true rho), so the weak positive does not survive the
  placebo — noise, not a within-company burst-timing flow. Report-only GAP +1.11 pp. NO holdout (INCONCLUSIVE is not a
  survivor, hard constraint 1): holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05 21:42:55 (C-050). A C-012
  guard ran before the ledger write (recompute the 90-day burst from the characterize helpers, assert it reproduces the
  frozen `events_i10.csv` excess bit for bit on every scored cell; passed). No frozen PREREG (sha256 cae40e04...3074,
  verified intact) / SURVIVORS / prior ledger row / holdout touched. Decision D-076. Files: `i10/score_i10.py`,
  `i10/results_i10.json`, `i10/RESULTS-I10.md`.
- progress (2026-11-24, mandatory audit done, round 1): pinned the 10 audited files by sha256 (`audit-i10/r1/SHAS.txt`,
  re-verified intact before AND after the round; PREREG matches the frozen cae40e04, fish.py d5aebe50) and ran four
  fresh-context auditors on the canonical axes read verbatim (correctness from audit-convergence, plus `quant-harness/axes/`
  look-ahead, stats-validity, blind-replication) and a false-positive evaluator, each barred from the locked holdout and
  from `fish.score`. Recorded `audit-ledger record keranos-i10-fato-relevante 1 --real 5 --latent 2 --fp 1 --budget 3`
  (rounds=1 budget=3 clean_streak=0 state=CONTINUE). Verdict UNCHANGED: INCONCLUSIVE, no survivor, holdout never opened
  (mtime 2026-11-05 21:42:55). Correctness ZERO; blind ZERO (rebuilt from the frozen spec alone, reconciled bit-for-bit:
  abnormal diff 0.0 / excess 1e-7, rho 0.05 / p_block 0.0255 / scored 1,593 reproduced); look-ahead no leak (the [E-90, E)
  window strictly excludes E) with one REAL robustness caveat (E+1 entry halves rho 0.05 -> 0.030, moves AWAY from PASS).
  FP evaluator confirmed PASS is blocked by two independent recompute-verified conjuncts (p_block 0.0255 >= 0.01 AND
  years_same_sign False, 2023 rho -0.0542, no leave-one-out flips it); the companion level p 0.004 is report-only /
  survivor-ineligible. The 4 REAL doc findings (the "near-balanced panel" premise false at 58.5% complete + the
  non-stratified primary is the more lenient null; the stratified null is itself conservative; the FM report-only reason
  "overlapping dates" wrong, real reason 9 periods / ~3 cycles; prior-tries 152 -> 151) were corrected in RESULTS as a
  dated note (no re-run, no better-p adopted, frozen PREREG untouched). The 2 LATENT items (PREREG PASS rho>0 vs FAIL
  rho<=0.02 seam for future specs; fish.py:172 survivor embeds an FM gate the PREREGs disown, immaterial to I10,
  program-wide) are named future work, NOT patched (rule 7). Audit closed at round 1 (two clean rounds unreachable for a
  frozen non-survivor; a budget extension is the operator's call, C-097). Decision D-077. Folded into RESULTS; INDEX row recorded.
  Files: `i10/RESULTS-I10.md` (dated audit section + 4 inline corrections), `audit-i10/r1/{correctness,lookahead,stats,blind}/FINDINGS.md`,
  `audit-i10/r1/fp/EVAL.md`, `audit-i10/r1/SHAS.txt` (post-audit note), `research/INDEX.md`.
- next: none. T-020 (I10) is DONE — INCONCLUSIVE / no survivor / audit-closed / recorded in INDEX. The one-thesis slot is
  now free. The next ready agent task is the P-001 idea queue (BASE/PLAN-alt-signals.md). Do NOT start P-001 in the same
  run that closed T-020 (one thesis in flight at a time; the next drain run picks it). One optional future harness fix
  (a non-result-driven change, not a patch to this frozen run): the fish.py `score()` survivor flag embeds `fm_p < 0.05`
  while every PREREG disowns FM as a gate (stats F3 / D-077 LATENT), and the PREREG PASS `rho>0` vs FAIL `rho<=0.02` seam
  wants a verdict-total next prereg template.

### T-021 D3 CVM-forced re-filing (exigência) as a regulator-flag distress-drift event (new thesis)
- status: done (2026-11-25, FAIL, audit-confirmed round 1) | owner: agent | holdout: locked
- source: picked 2026-11-24 from the P-001 idea queue, catalog id D3 (DECISIONS-LOG D-078).
- thesis: a document re-filed because CVM issued an exigência (IPE `Tipo_Apresentacao` = "RC - Reapresentação por
  Exigência"), dated at its `Data_Entrega`, predicts a negative forward abnormal return vs BOVA11 over a short horizon
  (post-event drift), small and mid caps. A forced re-filing is the regulator flagging a deficiency in a public filing
  (an accounting / disclosure / governance problem), so the market learns a distress signal at the re-filing date. It is
  a dated timing event, not a persistent cross-sectional level, so it is not the B1/B2/J9/X1/E1/E5 company-trait failure
  mode (LESSONS 12, 15). It is distinct from E14: E14 tested restatement SEVERITY (a version-count gradient on the
  ITR/DFP account index) and FAILED with the wrong sign; D3 is a BINARY regulator-FORCED subset on the IPE document
  surface (all document types, not just financial statements), the sharp form of E14's one suggestive report-only
  finding (binary restatement-is-bad, mean abnormal -0.034, sign-test p 0.087). The IPE index and the price + BOVA11
  infrastructure are on disk, so no operator download is needed for the search.
- progress (2026-11-24, pick + signal-side density verified): verified on disk (C-012, signal-side only, no return
  joined, no fish.score, no prereg signed). IPE 2023-2025 (`cvm-cache/ipe/ipe_cia_aberta_2023..2025.csv`) carries 120
  `Tipo_Apresentacao` = "RC - Reapresentação por Exigência" events at the 217 J9 listed roots over the price window
  (46/35/39 by year), far above the 50-event floor that killed E14 (58) and I6 (21), so the company-block null will be
  powered and will not repeat the E14/E13 degenerate sparse null. The direction lives in the structured
  `Tipo_Apresentacao` enum (230 RC rows all companies, 13,033 RE spontaneous, 136,057 AP normal), not free text and not
  the PDF, so it satisfies rule 8 natively and dodges the C-068 keyword-match trap. RC rows carry real in-window
  `Data_Entrega` (e.g. GAFISA entrega 2024-04-26 for a 2021-08-25 reference period — which is exactly why the event must
  be dated at `Data_Entrega`, LESSON 2, not the reference date). RC rows span document types (blank Tipo, AGE, financial
  statements), so D3 is broader than E14's account-restatement surface. Ledger untouched (153 lines, 0 D3 rows, positive
  control I10 = 1), holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05 21:42:55. Decision D-078.
- progress (2026-11-24, event set verified): wrote `BASE/d3/characterize_events.py` + `BASE/d3/EVENT-SET.md` (output
  `d3/event_set.json`), signal-side only (no return joined, no fish.score, no prereg signed). Read all 5 IPE years
  (236,805 rows). Event = IPE row `Tipo_Apresentacao = "RC - Reapresentação por Exigência"`, all document types, dated
  at the first RC `Data_Entrega` over the protocol (LESSON 20). Enum all-companies: RC 289 / RE 20,921 / AP 215,595.
  Full in-window set 228 protocol-events / 132 companies. Listed subset (217 J9 roots): 119 protocol-events, 65
  companies, 81 dates -> **87 (root, event_date) company-days** -> **82 RC-months** (the I1 panel cell and the floor
  metric). Clears the 50 floor comfortably (I1 had 52, E14 58-but-degenerate, I6 21), so the company-block null is
  powered. Resolved the 5 construct-validity choices (D-079): (a) KEEP ALL document types — financial-statement-only is
  13 RC-months, below the floor (the E14/I6 degenerate-null trap); all-types is 82 and matches the literal thesis;
  financial-only kept report-only. (b) key + dedup by (root, event_date) binding — 17 LESSON-13 collisions, GERDAU
  batch-refiled 13 docs on 2 days -> 2 company-days. (c) company-block null + leave-one-company-out + the I1
  control-month within-company panel (65 event-carrying roots). (d) one-sided negative, minor-exigência + benign-outcome
  ambiguity disclosed (most RC are Comunicado/Assembleia/FR/policy, not financial statements; severity in the PDF, rule
  8 keeps it out). (e) reuse the b1 rule (21-day / 80% / R$200k / 15% spike guard), the I1/E14 precedent. Finding 1:
  lag Data_Entrega-minus-Data_Referencia p75 723d / p90 2244d / max 2499d (104/119 refer-before-entrega), so date at
  Data_Entrega (LESSON 2). Finding 4: concentration LOW after dedup (top1 4.6%, top3 12.6%, 51/65 roots single-event),
  much flatter than I1. Hand-checks: GAFISA 2024-04-26 (code of conduct ref 2021-08-25 lag 975d + bylaws, 2 protocols
  fold to 1 company-day); GERDAU 14 protocol-events on 2 days fold to 2. Verified untouched (C-012/C-050): holdout
  `b2/px_acn_holdout.parquet` mtime 2026-11-05 21:42:55, 0 D3 rows in `fishing/ledger.csv` (153 lines), no PREREG-D3.
- progress (2026-11-24, prereg SIGNED): wrote and froze `BASE/PREREG-D3-forced-refiling-event.md` (sha256
  5b30632c45103c15bcdd3fa4608e1dec35dee91e3f80049b73abfd1a34442cdd), snapshot
  `prereg_snapshots/5b30632c...2cdd.md` (LESSON 19, byte-verified), signature `PREREG-D3-forced-refiling-event.md.signature`
  with `signed_at_utc 2026-11-24T08:10:33Z`. Signed before any join of the event with a return, the I1 prereg as template.
  Pins the 7 items from d3/EVENT-SET.md: the RC event + Data_Entrega dating + (root, event_date) dedup; the 217 J9
  universe (65 carry events, large-cap GERDAU/CCR drop report-only); the 21-day BOVA11 abnormal window (price-only
  search, total-return holdout, b1 liquidity + 15% spike rule); one-sided negative binary signal; the company-block null
  through fish.score on the I1 control-month (root, month) panel (stratified reported, FM report-only); the disclosed
  limits (minor-exigência confound, benign-outcome ambiguity, large lag forces Data_Entrega dating); the bar
  (block p < 0.01, rho > 0, same sign each year, holds without top company, >= 50 kept RC-months) + FAIL/INCONCLUSIVE
  rule, only D3-primary survivor-eligible. Posture from E14: a binary presence read, not the severity gradient E14
  failed. Verified (C-012/C-050): `fishing/ledger.csv` 153 lines, 0 D3 rows, positive control ,I10- = 1; holdout
  `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05 21:42:55; no prior PREREG-D3. No return joined, no fish.score
  ran, no frozen PREREG/SURVIVORS/ledger/holdout touched. Decision D-080.
- progress (2026-11-24, BUILD-D3 dated): wrote `BASE/d3/BUILD-D3.md`, the construction-decisions doc (the
  `i1/BUILD-I1.md` / `e14/BUILD-E14.md` / `x1/BUILD-X1.md` / `j9/DECISIONS.md` analog), dated before any code and before
  any join of a signal with a return (LESSON 21). Decision D-081. D3 reuses the I1 treatment-and-control monthly panel
  verbatim (RC-month signal -1, control-month of the same root signal 0, one row per (root, month), the LESSON 12/15
  within-company control), so BUILD-D3 is the I1 build with a D3-specific event. It fixes, below the frozen PREREG: the
  65-root x 36-month cell grid (2,340 candidate cells); the two-fold order — first the (root, event_date) dedup (17
  collisions, GERDAU 8 protocols on 2025-02-21 and 5 on 2025-01-10 fold to one company-day each; 119 protocol-events ->
  87 company-days), then the same-month fold to one RC-month with entry at the earliest Data_Entrega (87 -> 82
  RC-months); the b1 reuse (`Prices`/`window_return`/`adv`/`in_universe`/`start_idx`/`load_fca` and the constants
  `SPIKE, MIN_PRESENCE, MIN_VOL, LOOKBACK = 0.15, 0.80, 200_000.0, 21` at line 30); the fixed filter order with named
  counters (entry D+1 after Data_Entrega for an RC-month / first trading day for a control-month, ticker by max 21-day
  ADV + `in_universe`, end-of-calendar truncation checked before `window_return`, then the 15% spike + missing-price
  guard); the verdict read from the returned dict (FM dropped as a gate, `p_block` primary, `p_block_strat` reported,
  PASS/FAIL/INCONCLUSIVE verbatim, 50-floor on kept RC-months); the report-only set matching the PREREG exactly (no new
  read added after the freeze). Verified on disk this run (C-012/C-050): 217 J9 roots; `b1/px_acn.parquet` 264,587 rows
  / 498 codes / 2023-01-02..2025-12-30 / 749 trading days with BOVA11 present and `cal.parquet` the same 749 days; the
  three `fish.py` guards (`SEARCH_FIRST_MONTH "2023-01"` line 12, pre-2023 raise line 151, duplicate-key raise line 70);
  `fishing/ledger.csv` 153 lines, 0 D3 rows, positive control `,I10-` = 1; holdout `b2/px_acn_holdout.parquet` mtime
  unchanged 2026-11-05 21:42:55. No return joined, no fish.score ran, no frozen PREREG/SURVIVORS/ledger/holdout touched.
- progress (2026-11-24, panel built + verified): wrote `BASE/d3/build_d3.py` (BUILD-D3 sections B, C, D) and ran it.
  It joins the event with the 21-day return but calls NO fish.score and reads NO holdout. Verified (C-012):
  reconciliation against the independently-run event_set.json is all-pass (119 listed RC protocol-events -> 87
  (root, event_date) company-days -> 82 RC-months; 65 companies, 81 dates); every (root, month) key unique across the
  2,340 candidate cells and across the scoreable rows (fish.block_p will not raise, LESSON 13), asserted in code; the
  folds reconcile 119 -> 87 (32 same-day protocols) -> 82 (5 same-month RC-days). Hand-checks match the named anchors:
  GAFISA 01545826 2024-04-26 (two protocols -> one company-day, Codigo de Conduta ref 2021-08-25 lag 975d), GERDAU
  33611500 2025-01-10 (5 protocols) and 2025-02-21 (8 protocols) each fold to one company-day and score, SEQUOIA
  01599101 / TIM 02421421 single-event. Panel = 64 kept RC-MONTHS (clears the 50 floor; by year 28 / 18 / 18), 1,786
  kept control-months, 51 RC-carrying companies, 65 total. Drop counters sum exact: liquidity 213 + spike/missing 158 +
  end-of-calendar 53 + no-candidate 18 + no-FCA 48 = 490 = (82-64) RC + (2258-1786) control; multi-CNPJ roots dropped 0.
  Verified untouched (C-012/C-050): fishing/ledger.csv 153 lines, 0 D3 rows (positive control I10 = 1, grep works),
  holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55, frozen PREREG-D3 untouched. No fish.score ran,
  no return beyond the build join, no frozen PREREG/SURVIVORS/ledger/holdout touched. No new decision: the universe,
  panel shape, signal, filter order and build-then-score cadence (D-023) were all frozen in PREREG-D3 and the dated
  BUILD-D3, and the kept count 64 >= 50 needs no judgment call. Files: d3/build_d3.py, d3/events_d3.csv,
  d3/build_d3_counts.json.
- progress (2026-11-25, scored once): wrote `BASE/d3/score_d3.py` (the I1 `score_i1.py` reused verbatim with D3 paths,
  the RC-month count metric, the D3 note, and item 27 swapped from the I1 distressed subset to the financial-statement
  subset) and ran the single `fish.score(name="D3-primary", family="D3", rows, returns="price-only")` over the frozen 64
  kept RC-months + 1,786 control-months. VERDICT FAIL (BUILD-D3 item 19), pending the mandatory fresh-context audit. The
  signal points the wrong way and near zero, like E14: rho -0.0196 (<= 0.02), p_block 0.7046 (>= 0.05), p_block_strat
  0.8396 (both nulls agree), by-year rho +0.0439 / -0.0414 / -0.0771 (years_same_sign False), rho without the top company
  (root 07882930, MTRE3) -0.0113, FM dropped (fm_p 0.5640). 64 kept RC-months clears the 50 floor, so the mechanical
  branch is FAIL (not INCONCLUSIVE). Report-only, all null: 21-day RC-month mean abnormal -0.0117 (sign test 33 neg /
  31 pos, p 0.9007), flat 120-day placebo (-0.0005), so the binary drift E14 hinted at (-0.034, p 0.087) does NOT
  survive on this broader all-document surface; within-company split 27/51 roots negative; 63-day rho 0.0006; lag
  gradient (two-sided) -0.1554; large-cap drop keeps rho near zero; financial-statement subset 9 RC-months (sub-floor,
  mean +0.0098, coin-flip), labeled, never a re-pick (LESSON 21). Decision D-082: a FAIL mints no survivor so no holdout
  opened, no `fish.py` edit (rule 7), exactly one ledger row appended (D3-primary, 153 -> 154 lines, no prior row
  touched). Verified (C-012 / C-050): the D3 row is on disk and matches the printed numbers, holdout
  `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05 21:42:55, frozen PREREG-D3 + signature keep their 2026-11-24
  mtimes. Files: d3/score_d3.py, d3/results_d3.json, d3/RESULTS-D3.md.
- progress (2026-11-25, mandatory audit done, round 1): pinned the 10 scored d3 files + the frozen PREREG + fish.py by
  sha256 (`audit-d3/r1/SHAS.txt`, all verified intact before AND after; PREREG 5b30632c, fish.py d5aebe50), wrote and
  validated a threat model (`audit-d3/r1/THREAT-MODEL.md`), and ran four fresh-context auditors on the canonical axes read
  verbatim (audit-convergence correctness, plus `axes/` look-ahead, stats-validity, blind-replication) and a
  false-positive evaluator, each barred from the locked holdout and from writing outside its scratch dir. Recorded
  `audit-ledger record keranos-d3-forced-refiling 1 --real 2 --latent 2 --fp 1 --repo .../d3 --budget 3` (rounds=1
  budget=3 state=CONTINUE). The FAIL reproduces and is robust: blind rebuilt the panel from the frozen spec + raw data
  alone bit-for-bit (64 kept RC-months, 64 treated abnormals identical < 1e-6, rho -0.0191 vs -0.0196, p_block 0.7061 vs
  0.7046); look-ahead ZERO (dating at the earliest RC Data_Entrega never Data_Referencia, entry D+0/+1/+2 all negative,
  flat event-date curve, no mapping/overlap leak); correctness ZERO blocking/medium; stats ZERO on the null (primary
  company-block null centred -0.0068, 0/65 leave-one-company-out and 0/20 leave-one-sector-out turn rho positive). The
  FAIL misses PASS on four independent conjuncts, so nothing opens the holdout. The one FALSE-POSITIVE is the blind
  18-extra-control-row gap (an artifact of the audit withholding the CVM FCA file). The 2 LATENT are future-spec notes
  (item19 PASS/FAIL band overlap, not triggered; PREREG under-specifies the ticker-candidate source). The 2 REAL findings
  are accuracy defects in frozen PROSE, both verdict-safe (R1 the FM-drop rationale "fm_p is nan" is false here, fm_p
  0.564, FM report-only never a gate; R2 the "near-balanced panel, the two nulls almost agree" claim is false, panel
  83.7% balanced, 0.7046 vs 0.8396, the designated primary block_p unaffected), corrected in d3/RESULTS-D3.md as a dated
  note only (no re-run, no better-p, the frozen PREREG/BUILD-D3/score_d3.py stay byte-for-byte). Audit closed at round 1
  (two clean rounds unreachable for a frozen FAIL; a budget extension is the operator's call, C-097). Folded the audit
  into d3/RESULTS-D3.md and added the D3 row to research/INDEX.md. Verified (C-012/C-050): the 10 pins still verify, the
  ledger holds exactly one D3 row (154 lines), the holdout `b2/px_acn_holdout.parquet` mtime is unchanged
  (2026-11-05 21:42:55). Decision D-083.
- next: none. T-021 (D3) is DONE — FAIL / no survivor / holdout locked / wrong-sign near-zero gradient, audit-closed,
  recorded in INDEX (D3 row) and DECISIONS-LOG (D-078..D-083). The one-thesis slot is now free. The next ready agent
  task is the P-001 idea queue (one new pre-registered thesis at a time). Do NOT start P-001 in the same run that closes
  D3 (one-thesis rule; the next run picks it).

### T-022 E8 interest coverage as a cross-sectional distress rank (new thesis)
- status: blocked | owner: operator | holdout: approved (spent, one-shot lock refuses a second run)
- source: picked 2026-11-25 from the P-001 idea queue, catalog id E8 (DECISIONS-LOG D-084 picked J10, D-085 reversed the
  pick to E8 after a contamination check). One thesis in flight.
- why NOT J10/K1 (the reversal, D-085): I first picked J10, then a C-050 verification of the search ledger found that the
  J9 test (2026-11-10, runs J9/J9b/J9c) had ALREADY scored BOTH J10 (-new FGTS + social-security registrations / assets,
  rho ~0.025, p_block ~0.15, weak) and K1 (-new registrations, 3 files / assets, rho ~0.057-0.065, p_block ~0.046-0.068,
  marginal) as report-only companion signals on the J9 panel. Their signal was already joined with the 12-month return.
  Rule 1 / hard constraint 2 lets me sign a pre-registration only BEFORE any join of its signal with returns, and K1's
  marginal p near 0.05 would make a fresh run a rule-7 / LESSON-21 tuning trap (chasing the 0.01 bar on a seen result). So
  the whole on-disk PGFN family (J9 done; K1, J10 seen report-only) is used up as a clean pre-registration candidate.
- why NOT M6 (the best new mechanism): M6 (fund short book) is clean (never joined) and the clearest NEW directional
  mechanism, but its CVM FI-CDA data is NOT on disk anywhere under keranos, so it needs a 96+ monthly-file fetch with the
  catalog's hardest look-ahead problem (the confidentiality date, month end + 90). It fails "cheapest clean data" and is a
  poor fit for an unattended one-step worker. It is the top runner-up once its data is mirrored.
- thesis: interest coverage = EBIT (DFP DRE code 3.05, "Resultado Antes do Resultado Financeiro e dos Tributos") over the
  absolute value of financial expenses (DFP DRE code 3.06.02, "Despesas Financeiras"), read from the one annual DFP
  delivered DT_RECEB <= E (point-in-time, LESSONS 17/20), ranks a company's forward 12-month total excess return vs BOVA11,
  small and mid caps. A low coverage is a direct solvency red flag (can the firm pay its interest), so the hypothesis is
  one-sided: low coverage predicts a LOWER return. The cleanest single-ratio distress measure, distinct in content from the
  E arc so far (E1 accruals, E5 revenue quality, E10 debt maturity) -- this is solvency, not earnings quality or maturity.
  It is the J9/X1/E1/E5/E10 cross-sectional-rank shape, NOT a timing event, so it carries the between-company trait risk the
  whole arc keeps hitting (LESSONS 12, 15); an honest likely outcome is FAIL/INCONCLUSIVE as a company trait.
- progress (2026-11-25, picked + signal side verified on disk; no return joined, no fish.score, no prereg signed): the data
  is fully on disk, so no operator download is needed. Verified (C-012): the search ledger holds ZERO interest-coverage rows
  (a grep for any EBIT/financial-expense coverage signal returns 0), so E8 is a clean pre-registration candidate (its signal
  has never been joined with a return). The DFP income statement (DRE) file on disk carries the exact codes the ratio needs:
  3.05 (EBIT), 3.06 (Resultado Financeiro), 3.06.01 (Receitas Financeiras) and 3.06.02 (Despesas Financeiras). The E-family
  panel infrastructure is on disk and reusable (BASE/e1/, BASE/e5/: point-in-time DFP by DT_RECEB, the b1 price panel +
  BOVA11 total return, the small/mid-cap universe, the company-block null via fish.score, the within/between split). No
  frozen artifact / ledger row / holdout touched. No signal joined a return. Decisions D-084, D-085.
- progress (2026-11-25, event set characterized + PROCEED gate): wrote BASE/e8/characterize_events.py and
  BASE/e8/EVENT-SET.md (output e8/event_set.json), signal side only. No return joined, no fish.score, no prereg signed, no
  frozen artifact / ledger row / holdout touched; the j9/e1/e5/e10 return columns were never read (only the j9 sector label
  + prior signals acc_avg/divergence/share, for redundancy). Verified on disk (C-012): primary coverage = EBIT (DRE 3.05) /
  abs(financial expenses DRE 3.06.02) is computable on 1,819 of 1,879 events, 213 companies, 173-195/date, >=50 floor
  cleared 3.46x; root 03847461 coverage 3463.7 reconciles bit-for-bit to its 2023-12-31 DFP. Found the E5/E10 layout trap in
  the DRE (a bank 3.05 is pre-tax result, 3.06.02 is "Diferido" deferred tax), so the layout guard pins DS "Resultado Antes
  do Resultado Financeiro e dos Tributos" on 3.05 and "Despesas Financeiras" on 3.06.02 (0 J9 drops, required). The three
  construct-validity choices for the prereg (decided at the gate, LESSON 21): (A) drop the 57 no-interest-burden events
  (finexp<=0), report-only sensitivity assigns them to the safe extreme; (B) keep negative EBIT (235 events, 214 negative
  coverage), it sorts to the distressed end; (C) 1/99 winsorize report-only for the rank p (Spearman robust to the raw
  max 6254), load-bearing only for a GAP, plus a disclosed burden<R$1mi sensitivity. Verdict PROCEED: dense, correct
  well-powered company-block null, nearly orthogonal to the failed E5 (0.09) and E10 (-0.03), clears every DROP trigger.
  Disclosed limits (carried, not DROP): the LEVEL is 85% between-company (lag-1 0.92), the MOST trait-like of the arc, so
  the primary is a cross-sectional RANKING claim with the lowest PASS prior of the arc; and a MODERATE +0.36 rank overlap
  with the FAILED E1 accruals (count the E-arc prior tries in the multiplicity view). Decision D-086.
- progress (2026-11-25, PREREG SIGNED): wrote and froze BASE/PREREG-E8-interest-coverage.md (sha256 73912e52...0779,
  snapshot prereg_snapshots/73912e52...0779.md per LESSON 19, signature BASE/PREREG-E8-interest-coverage.md.signature with
  signed_at_utc 2026-11-25T08:12:45Z), signed BEFORE any join of the coverage signal with a return (hard constraint 2).
  Verified first (C-012 / C-050): 153 total ledger tries, ZERO genuine E8 rows (the only two grep "E8" hits are the X2
  DESIGN sha256 substring e6e8fa64 in two X2 rows, not coverage rows); locked holdout b2/px_acn_holdout.parquet mtime
  2026-11-05 21:42:55 unchanged; J9 10-date set confirmed (column e, 2023-11-30 / 2023-12-08 near-duplicate present);
  J9 return columns ret_total / ret_price / bova present. Pins the 9 EVENT-SET items (measure + point-in-time, layout
  guard, decisions A/B/C, sign +coverage rho>0, mandatory within-split + circular-shift placebo with 85%-between
  disclosed, 213 J9 roots, company-block null via fish.score keyed (root,date), the J9/E1/E5/E10 conjunctive bar, the
  +0.36 E1 overlap + prior E-arc tries for multiplicity). Two pre-join corrections vs the EVENT-SET's own wording, each
  strictly more conservative, mechanism-based, matching the E1/E5/E10 precedent (not a post-result spec change, LESSON 21):
  (1) DROP the 2023-12-08 near-duplicate date -> 9 effective dates (E8 reads only the annual DFP base, so both 2023 dates
  pick the identical FY2022 cross-section; all-10 is report-only); (2) TOTAL returns in the SEARCH not price-only (12-month
  horizon bias, LESSON 6; the direct 12-month analogs all scored total). Decision D-087. No fish.score ran; no frozen
  PREREG / SURVIVORS / ledger row / holdout touched. The 6 h agent-work cap starts at the signature.
- progress (2026-11-25, BUILD-E8 dated): wrote BASE/e8/BUILD-E8.md, the construction-decisions doc (the e10/BUILD-E10.md
  analog), dated before any code and before any join of the coverage signal with a return (LESSON 21). It fills the gaps
  the frozen PREREG-E8 (sha256 73912e52...0779) leaves open: the (root,date) key uniqueness assertion (LESSON 13), the
  coverage arithmetic reused bit-for-bit from the e8/characterize_events.py functions (root, read, pick, to_float,
  load_store, coverage, winsor, panel_e8), the layout-guard + decision-A counters, the GAP quintile cut (rank by coverage
  ASCENDING, low=distressed losers, high=safe winners, GAP=high-low) and tie-break, the sign (+coverage, rho>0 is the
  anomaly, the mirror of E5/E10 which negated), and every missing-input counter. The E8-specific pin: coverage is
  UNBOUNDED, so the within-company demean (a mean op) runs on the 1/99 winsorized coverage (bounds frozen pre-join,
  -10.146904/26.476786) with the raw split beside it, while the primary rank verdict and the circular-shift placebo (rank
  statistics) run on raw coverage, transform-invariant (decision C). Verified on disk (C-012/C-050): ledger 153 tries,
  0 E8 rows on the case-sensitive ,E8- anchor (positive control ,E10-/,E5-/,E1- each 1); holdout mtime 2026-11-05 21:42:55
  unchanged; j9/events_j9.csv 1,879 events; e8/event_set.json reconciles (1,819 computable, 213 companies, 57 no-burden,
  214 negative-coverage, between 0.85). One correction vs BUILD-E10 section I: the DFP income-statement dir is
  out/deep-research/raw/dfp (sibling of nowcast-spike, NOT BASE-relative), member dfp_cia_aberta_DRE_{con,ind}_{year}.csv,
  confirmed present. No join, no fish.score, no frozen PREREG/SURVIVORS/ledger row/holdout touched. Decision D-088.
- progress (2026-11-25, panel built + verified): wrote BASE/e8/build_e8.py (the e10/build_e10.py analog) and ran it. It
  reconstructs interest coverage per J9 event from the annual DFP DRE base via the characterize_events.py functions bit
  for bit, joins the J9 12-month total excess return, and writes e8/events_e8.csv (1,879 rows, one per J9 event) +
  e8/build_e8_counts.json. It calls NO fish.score and reads NO holdout. Every event_set.json reconciliation target matches
  EXACTLY (C-012): 1,819 computable primary coverage, 60 non-computable (parts sum 60: 0 no-cnpj / 3 no-DFP / 0
  bank-insurer layout / 57 no-interest-burden decision A / 0 missing-leg), 235 negative-EBIT kept, 195 computable rows on
  the dropped 2023-12-08, 0 no-return drops, 1,624 scored rows (= 1,819 - 195 - 0), 211 distinct companies, per-date
  173-194 on the 9 effective dates (every date 3.46x+ over the 50-event floor), miss_breakdown {no interest burden 57,
  prior-year coverage undefined 21}, (lr,e) key uniqueness assertion PASS, rows-sum 1,879. Hand-check root 03847461 bit
  for bit: coverage 6254.509433962264 on the 2022-12-31 base and 3463.723484848485 on the 2023-12-31 base, point-in-time
  base switch correct. Decision D-089. Verified (C-050): fishing/ledger.csv 154 lines, 0 E8 rows on the case-sensitive
  ,E8- anchor (positive control ,E10-/,E5-/,E1- each 1), holdout b2/px_acn_holdout.parquet mtime 2026-11-05 21:42:55
  unchanged. No fish.score ran; no frozen PREREG/SURVIVORS/ledger row/holdout touched. The 6 h agent-work cap continues
  from the signature (2026-11-25T08:12:45Z).
- progress (2026-11-26, scored once): wrote BASE/e8/score_e8.py (the e10/score_e10.py analog) and ran the ONE
  fish.score call (name=E8-primary family=E8 returns=total n_perm=2000 seed=11 over the 1,624 scored rows). Raw search
  output, verdict read off the dict (item 16, FM dropped): search PASS -- events 1,624, rho 0.2446, company-block p
  0.0005, stratified block p 0.0005, years_same_sign True, rho_without_top 0.2336 (top 38456921). This is the FIRST
  E-arc PASS. But the mandatory trap-defense classifies it as a BETWEEN-company ranking, NOT a timing effect: within-
  company rho -0.0267 winsorized / -0.0265 raw, circular-shift placebo max|rho| 0.278 (as strong as the true rho) --
  the LESSON 12 / B2/J9/X1 signature, disclosed in advance (85% between-company). Per the frozen spec (item 21) the
  trap-defense CLASSIFIES a PASS, it does not flip the mechanical verdict; the company-block null is the valid null for
  a cross-sectional ranking claim (X1 D-018). Report-only GAP (high-coverage quintile minus low) +31.25 pp; decision-A,
  R$1mi-burden and all-10-dates sensitivities all move nothing material. Report-only CHANGE companion rho -0.0475, run
  with the LITERAL frozen -delta convention; I disclosed in RESULTS-E8.md that BUILD-E8 item 32's -delta is inverted vs
  the +coverage primary (rule 7 forbids retuning a frozen choice after the result), flagged for the audit. Decision
  D-090. Verified (C-012/C-050): ledger 154 data rows, exactly 1 ,E8- row (was 0; controls ,E10-/,E5-/,E1- each still
  1), logged_at 2026-11-26T00:18:11; holdout b2/px_acn_holdout.parquet mtime 2026-11-05 21:42:55 UNCHANGED; e8/
  results_e8.json + e8/RESULTS-E8.md written. No frozen PREREG/SURVIVORS/holdout touched; no prior ledger row edited.
  Holdout DEFERRED, not opened: a PASS makes E8 survivor-eligible (the 2021-2022 J9 holdout is unused, J9 is
  INCONCLUSIVE), but AGENTS rule 6 / BUILD-E8 item 17 put the mandatory audit before any result claim, SURVIVORS freeze,
  INDEX row or holdout open.
- progress (2026-11-26, mandatory audit done, round 1): pinned the 10 audited files by sha256 (audit-e8/r1/SHAS.txt, all
  verified intact this run; PREREG matches 73912e52, fish.py d5aebe50) and ran four fresh-context auditors on the canonical
  axes read verbatim (correctness from audit-convergence + quant-harness/axes/ look-ahead, stats-validity, blind-replication;
  concentration-robustness folded into stats CHECK 3/6 per the e10/e14/d3 precedent) plus a false-positive evaluator, each
  barred from the locked holdout and from fish.score (pure helpers only). Recorded `audit-ledger record
  keranos-e8-interestcoverage 1 --real 4 --latent 2 --fp 0 --budget 3` (rounds=1 last=1 budget=3 clean_streak=0
  state=CONTINUE). OUTCOME: the PASS is adjudicated REAL -- a genuine cross-sectional solvency-style ranking, not an artifact;
  (A) no finding changes the mechanical PASS, (B) no statistical/correctness reason to withhold opening the locked holdout.
  Stats (the pivotal axis) adjudicated the placebo-as-strong-as-the-true-rho as the pre-registered, statistically correct
  between-company signature (a time-shift of a near-constant per-company series cannot destroy the cross-section), the null
  well-centred (obs 4.7 sd out), robust to every leave-one-company (0.2336-0.2554) and leave-one-sector (0.2025-0.2662)
  removal, survives sector-neutralization, stable all 3 cycles; dropping the whole negative-coverage distress tail still
  clears <0.01 (rho 0.1438, p 0.0045). Look-ahead ZERO (0/1624 use a DFP base or version delivered after E). Correctness no
  logic bug (headline + counters + the raw DFP->coverage hand-check reconcile bit-for-bit). Blind reconciles (independent
  rebuild rho 0.2431, both PASS). FP evaluator REAL=4 LATENT=2 FP=0, all 4 REAL LOW: F1 cosmetic counter label (235 flag vs
  214 computable), F2 spec-prose sign error for decision A (code is data-correct, reproduces 57 no-burden; frozen PREREG line
  102 / BUILD-E8 item 10b say "finexp<=0", code drops the data-correct "finexp>=0"; frozen docs untouched, rule 7), F5 p
  reported at the 2000-draw floor (tightened true p <= 5e-5 clears the all-153 Bonferroni and the same-panel family,
  STRENGTHENS the result), F6 +31.25pp GAP is a gross long-short dominated by an un-shortable distressed short leg (long-only
  leg -9.2% excess, NOT tradeable alpha; verdict rests on the rank, not the GAP); the 2 LATENT are the con/ind granularity
  ambiguity (both readings PASS) and the duplicate-row pick determinism nit (root 58119199, frozen data yields the correct
  value, LOO-company min 0.2336). The frozen CHANGE -delta sign inconsistency was adjudicated a disclosed, report-only,
  zero-verdict-impact note (frozen, rule 7). Folded the audit into e8/RESULTS-E8.md, added the E8 INDEX row (the FIRST PASS of
  the arc), logged D-091. Verified (C-012/C-050): holdout b2/px_acn_holdout.parquet mtime 2026-11-05 21:42:55 UNCHANGED;
  fishing/ledger.csv still exactly 1 ,E8- row (154 data lines). No frozen PREREG/SURVIVORS/ledger row/holdout touched; no
  prior ledger row edited. Files: audit-e8/r1/{THREAT-MODEL.md, SHAS.txt, correctness/, lookahead/, stats/, blind/, fp/}.
- progress (2026-11-26, E8 survivor FROZEN as SURVIVORS.md S4): appended the S4 entry to fishing/SURVIVORS.md before any
  holdout read (LESSON 19). Stored the full current bytes to fishing/survivors_snapshots/0e1c6f6e...47d8.md and updated
  fishing/SURVIVORS.sha256 to 0e1c6f6e...47d8 (shasum -c OK; snapshot filename sha == content sha; prior e6cd882b snapshot
  preserved). S4 pins the measure + point-in-time annual-DFP rule, the layout guard, decisions A/B/C, the +coverage sign,
  the 9 effective search dates, the between-company ranking classification, the implementation files + frozen shas (PREREG
  73912e52, fish.py d5aebe50), the 2021-2022 J9 holdout sample (8 dates, b2/holdout_events_b2.csv + the locked
  b2/px_acn_holdout.parquet) and the exact inputs to rebuild coverage on holdout-period data, the F1/F2 documentation
  findings, and the report-only reads. Pass bar frozen (D-092): rho > 0, same sign in both holdout years, company-block
  p < 0.05/4 = 0.0125, rho >= 0.1223 (half the search rho 0.2446). Bonferroni count = 4: E8 is the fourth survivor sent (S1
  run, S2 run-then-withdrawn, S3 run-then-invalidated each spent a one-shot holdout read, so each counts for the multiple
  comparison); stricter than the frozen PREREG parenthetical "(one)", a disclosed documentation error, adopted because a
  stricter-after-PASS bar cannot be tuning-to-pass; frozen PREREG untouched (rule 7). Flipped holdout: locked -> approved
  (E8 is a qualified survivor: search PASS under the frozen spec + audit REAL + now frozen; the one-shot read is authorized,
  an agent action, not an operator hard stop). Closed a pre-existing integrity drift: SURVIVORS.sha256 had recorded
  e6cd882b while the live file was a60bafd5 (the T-003 S3 notes were appended without re-snapshot); diff confirmed only
  those notes differ and the frozen S1/S2/S3 definitions are byte-identical, and the S4 freeze re-establishes the hash
  match. Verified (C-012/C-050): holdout b2/px_acn_holdout.parquet mtime 2026-11-05 21:42:55 UNCHANGED; fishing/ledger.csv
  still exactly 1 ,E8- row; no frozen PREREG / ledger row / holdout touched; no prior SURVIVORS entry edited. Decision D-092.
- progress (2026-11-26, holdout coverage panel built, SIGNAL SIDE ONLY): split the one-shot holdout into a build run
  (this) and a separate score run (next), the D-023 build-before-score cadence, so the irreversible price read starts from
  a checked panel. Fetched FY2019 and FY2020 DFP from CVM open data (dados.cvm.gov.br, structured, rule 8 / LESSON 11, not
  a hard stop): both HTTP 200, exact content-length, valid zips, index + DRE con/ind present, DRE header matches the loader
  schema, 3.05 DS "Resultado Antes do Resultado Financeiro e dos Tributos" + 3.06.02 DS "Despesas Financeiras" present
  (bank-layout variants present and excluded). Installed under ../deep-research/raw/dfp (sha256 appended to SHA256SUMS:
  2019 bc82a116, 2020 8fb97d18). Wrote BASE/e8/build_holdout_e8.py, reusing e8/characterize_events.py VERBATIM (read, root,
  load_store, panel_e8); only the store year range differs (set to FY2019-FY2022 on the module at run time, the file on
  disk unedited). Output e8/holdout_events_e8.csv (1,749 rows) + e8/build_holdout_e8_counts.json. It reads NO price parquet,
  joins NO return, calls NO fish.score. Result: 1,749 events, 0 duplicate (root,date) keys (LESSON 13 assertion PASS),
  1,607 computable coverage, 142 non-computable (no-cnpj 0, no-DFP 19, bank/insurer layout 58, missing-leg 0, decision-A
  65; parts sum 142 reconcile), 228 negative-EBIT kept (decision B); per-date computable 195-205, floor-50 clearance 3.9x.
  Hand-check root 00001180 (Eletrobras) bit-for-bit vs the raw con DRE: 2021-04-19 base FY2020 coverage 0.79839,
  2022-04-22 base FY2021 coverage 1.53627, point-in-time base switch correct. Two findings surfaced for the score run +
  audit: (1) 30 of 1,749 events reach a 2022-dated annual base (non-December fiscal-year companies, latest annual delivered
  <= E has a 2022 DT_REFER), contradicting S4's parenthetical "bases reach FY2019/2020/2021"; including FY2022 applies the
  frozen point-in-time rule faithfully (panel_e8 verbatim, the search machinery), excluding it would use a stale base, so
  the build is the more-correct read, not a deviation; (2) the 2022-08-25 / 2022-08-29 pair is a 4-day near-duplicate (202
  roots, all with identical coverage, same FY2021 base), the LESSON 13/14 class; primary KEEPS the frozen 8-date sample
  (rule 10: no holdout on a spec changed after the freeze; S4 lists all 8 dates), the company-block null absorbs the
  within-company persistence (LESSON 3), and the score run adds a drop-08-29 report-only sensitivity. Decision D-093.
  Verified (C-012/C-050): locked b2/px_acn_holdout.parquet mtime 2026-11-05 21:42:55 UNCHANGED; fishing/ledger.csv still
  exactly 1 ,E8- row (controls ,E10-/,E5-/,E1- each 1); e8/characterize_events.py not edited. No frozen PREREG / SURVIVORS
  / ledger row / holdout parquet touched.
- progress (2026-11-26, holdout RETURN LEG built, SIGNAL SIDE ONLY, no rho): split the one-shot holdout a level deeper
  (the holdout_x2.py two-stage pattern, a sub-cadence of D-023): computed the 12-month total excess return vs BOVA11 per
  (root, holdout date) from the LOCKED b2/px_acn_holdout.parquet, reusing the J9 pipeline return machinery VERBATIM
  (build_events_j9 Prices index calendar + Yahoo splits/dividends + the H=252 window + the right-censoring drop). It joins
  NO coverage, reads NO coverage panel, and computes NO rank — a per-event excess return carries no information about the
  coverage hypothesis until paired with the signal rank, so it spends nothing of the one-shot read. Wrote
  BASE/e8/build_holdout_returns_e8.py, output e8/holdout_returns_e8.csv (1,749 rows) + build_holdout_returns_e8_counts.json.
  Result: 1,298 computable excess returns (= 1,749 - 118 financial-sector - 135 under-200-hist - 196 window-not-complete
  - 2 no-price-at-entry); per holdout event year 2021 = 711, 2022 = 587 (both far over the 50 floor). Hand-check root
  33000167 PETR4 2021-04-19 bit for bit vs the raw parquet: entry 2021-04-20, exit 2022-04-26 (not early), independent
  ret_price 0.235512 and bova -0.101809 match the stored values. Three pre-join choices frozen now (Decision D-094):
  (i) RIGHT-CENSORING: the locked parquet covers 2020-01-02..2023-12-28 (the S4 prose "COTAHIST 2020-2022" undercounted
  — 2023 is on disk, so NO COTAHIST download is needed), and a 252-session window is complete for every date up to
  2022-11-25 but NOT for 2023-02-09 (219 sessions after E < 252); all 196 window-not-complete drops are 2023-02-09, so the
  late date censors out and the holdout scores the 7 dates 2021-04-19..2022-11-25. (ii) SAME-SIGN YEAR = the dump reference
  year (2023-02-09 is the 2022_trimestre_04 dump → event year 2022), so the bar's two years (2021, 2022) are both present;
  moot since 2023-02-09 censors out. (iii) YAHOO: reuse build_events_j9.Yahoo verbatim against j9/yahoo (no new fetch);
  239 of 1,298 scored events (65 tickers, mostly names delisted by 2023) have no Yahoo record, so their total return misses
  dividends (fatcot still adjusts splits/bonus) — a CONSERVATIVE attenuating bias on a confirmation test, disclosed, with a
  drop-missing-Yahoo report-only sensitivity added in the score run and flagged for the post-holdout audit. Verified
  (C-012/C-050): locked b2/px_acn_holdout.parquet mtime 2026-11-05 21:42:55 UNCHANGED before and after; fishing/ledger.csv
  still exactly 1 ,E8- row (this build mints none). No frozen PREREG / SURVIVORS / ledger row / holdout parquet touched;
  no coverage read; no fish.score; no rho.
- progress (2026-11-26, holdout SCORED ONCE — PASS): wrote BASE/e8/holdout_e8.py (the holdout_x2.py analog, refuses to run
  twice on fishing/holdout_results_e8.csv) and ran the ONE irreversible read. It joins the checked coverage panel
  (e8/holdout_events_e8.csv, signal = +coverage) and the return leg (e8/holdout_returns_e8.csv, 12-month total excess vs
  BOVA11) on (root, date), asserts the (root, date) key is unique (LESSON 13), asserts every scored date is one of the 8
  frozen S4 dates and the event years are exactly 2021/2022, then scores ONCE via fish.spearman / fish.block_p /
  fish.block_p_stratified (NOT fish.score — the search scorer rejects pre-2023 rows and appends to the ledger; the holdout
  uses the fish primitives directly, the holdout_x2.py precedent). The locked parquet is never opened by the script (the
  return leg had already extracted the excess). Before the run I validated the join shape with a throwaway inspection that
  computed NO rho (1,236 joinable cells, 233 companies, 7 dates). VERDICT PASS, all four frozen S4 conditions: events
  1,236, companies 233, 7 dates (2023-02-09 right-censored out); pooled Spearman rho +0.2463 (reproduces the search
  +0.2446 out-of-sample); same sign each event year (2021 +0.2413, 2022 +0.2524); company-block p 0.0005 (bar <0.0125);
  stratified 0.0005; rho +0.2463 >= the 0.1223 half-effect bar. Report-only, neither flips the verdict: drop the 239
  dividend-missing events rho +0.2137 (still >0.1223, p 0.0005), drop 2022-08-29 rho +0.2505 (p 0.0005). This is the FIRST
  survivor of the program to confirm out-of-sample, but it stays a BETWEEN-company ranking (within rho ~ -0.03, placebo as
  strong as the true rho) and the +31 pp GAP is NOT tradeable (un-shortable short leg, long-only leg -9.2% excess) — no
  result is claimed yet. Decision D-095. Verified (C-012/C-050): locked b2/px_acn_holdout.parquet mtime 2026-11-05
  21:42:55 UNCHANGED before and after; fishing/ledger.csv still exactly 1 ,E8- row (no holdout row minted);
  fishing/SURVIVORS.sha256 matches the live file (shasum -c OK, 0e1c6f6e); fishing/holdout_results_e8.csv written once
  (did not exist before); the S4 freeze snapshot already existed, not rewritten. Files: e8/holdout_e8.py,
  fishing/holdout_results_e8.csv, e8/HOLDOUT-E8-RESULTS.md, research/INDEX.md (E8 row), research/DECISIONS-LOG.md D-095.
- progress (2026-11-26, mandatory POST-HOLDOUT AUDIT done, round 2): pinned the 17 holdout-chain files by sha256
  (audit-e8/r2/SHAS.txt, including the locked parquet 53d33333, unchanged before and after), wrote audit-e8/r2/THREAT-MODEL.md
  (the false-PASS model), and ran four fresh-context auditors on the canonical axes read verbatim (correctness from
  audit-convergence, plus quant-harness/axes/ look-ahead, stats-validity, blind-replication) and a false-positive evaluator,
  each barred from fish.score, from re-running holdout_e8.py, from deleting the one-shot lock, and from writing the locked
  parquet. Recorded `audit-ledger record keranos-e8-interestcoverage 2 --real 3 --latent 2 --fp 0` (rounds=2 budget=3
  clean_streak=0 state=CONTINUE). OUTCOME: the holdout PASS is audit-confirmed a REAL out-of-sample reproduction; the E8
  forward spec may open. Blind returned ZERO FINDINGS (independent rebuild reproduces rho +0.2463 and the four-conjunct
  PASS); look-ahead ZERO (every scored event uses a DFP base delivered DT_RECEB <= E; the FY2022 December base_ref rows sit
  only on the right-censored 2023-02-09 and none score); correctness bit-for-bit with the stricter honest-count bar; stats
  survives every valid null and every leave-one-company/sector removal and the drop-08-29 near-duplicate. The one REAL
  MEDIUM (verdict-safe): the dividend-missing (no-Yahoo) set INFLATES rather than attenuates the rank, so the honest
  out-of-sample effect size is the dividend-complete rho +0.2137 (still > the 0.1223 bar); corrected the
  HOLDOUT-E8-RESULTS wording and carried +0.2137 to the forward spec. Two LOW doc (239 vs 225 count; parquet span 2020-2023
  not 2020-2022) and two LATENT future-harness notes (a dead dedup assert; a print-not-raise base-year recon). No false
  positives; round-1 items raised no holdout-specific reason to revisit. Audit closed at round 2 (two clean rounds
  unreachable for a frozen one-shot PASS; a budget extension is the operator's call, C-097). Decision D-096. Verified
  (C-012/C-050): the locked b2/px_acn_holdout.parquet mtime 2026-11-05 21:42:55 and sha 53d33333 UNCHANGED; fishing/ledger.csv
  still exactly 1 ,E8- row (155 lines, no holdout row minted); the one-shot lock intact; SURVIVORS.sha256 matches 0e1c6f6e.
  Files: audit-e8/r2/{THREAT-MODEL.md, SHAS.txt, correctness/, lookahead/, stats/, blind/, fp/}, e8/HOLDOUT-E8-RESULTS.md
  (dated audit section + wording correction), research/INDEX.md (E8 row), research/DECISIONS-LOG.md (D-096).
- progress (2026-11-27, FORWARD spec written + FROZEN): wrote and froze BASE/e8/FORWARD-E8.md (sha256 8c01afa3...9e6e,
  signature e8/FORWARD-E8.md.signature, signed_at_utc 2026-11-27T03:14:46Z), signed BEFORE any 2026 cross-section is joined
  with a return (hard constraint 2). The spec applies the frozen S4 recipe (snapshot 0e1c6f6e, PREREG-E8 73912e52, fish.py
  d5aebe50) verbatim through e8/characterize_events.py, NO signal rule change. It frames E8 as a qualified survivor whose
  forward is the rule-6 read but whose finding is a non-tradeable between-company solvency rank (LESSON 10), so no trade
  follows a forward number whatever its sign; carries the honest holdout effect size +0.2137 (dividend-complete), not the
  headline +0.2463, plus the survivorship caveat; pins the 2026 forward sample (the J9 cross-sections extended to 2026, four
  seasonal dates, 12-month total excess vs BOVA11, scored through fish.score as E8-fwd-*), the confidence read (rho>0, same
  sign each season, significant company-block p, near +0.2137), and the limits. None of the four 2026 seasons is scoreable
  now: E8 holds 12 months, so the earliest completes about 2027-01 (the T-008/T-009 timing). Decision D-097. Verified
  (C-012/C-050): fishing/ledger.csv holds exactly 1 ,E8- row (E8-primary search) and 0 E8-fwd rows (no 2026 join preceded the
  signature); the locked b2/px_acn_holdout.parquet mtime 2026-11-05 21:42:55 UNCHANGED; the one-shot lock
  fishing/holdout_results_e8.csv intact; SURVIVORS.sha256 matches 0e1c6f6e; FY2024/FY2025 DFP bases on disk. No frozen
  PREREG / SURVIVORS entry / ledger row / holdout touched. T-022's active agent work is done; the one-thesis slot is FREE
  (the T-005 precedent: an operator-blocked forward frees the slot).
- next (owner: operator): the E8 forward is blocked on a B3 COTAHIST download (hard constraint 5) and on time. The J9 stock
  price panel (j9/px.parquet, b1/px_acn.parquet) ends 2025-12-30 and holds no 2026 session, so the 2026 cross-sections need
  COTAHIST 2026 (entry) and COTAHIST 2027 (the 12-month exit), re-parsed into the J9 price panel, plus the J9 pipeline
  extended to the 2026 PGFN dumps (universe + liquidity + 12-month returns). FY2024/FY2025 DFP are already on disk (no fetch).
  Nothing is scoreable before about 2027-01-15 (the first 2026 season's 12-month window). Exact ask: "Please download COTAHIST
  2026 (and 2027 as it is published) and re-parse the listed stocks + BOVA11 into the J9 price panel, and extend the J9
  pipeline to the 2026 rebalance dates." When those exist, flip T-022 back to owner: agent and run the forward through
  fish.score (E8-fwd-*, returns=total) per FORWARD-E8.md as each 2026 season completes. Two optional future-harness fixes
  carried from the audit (each a new, non-result-driven change, not a patch to a frozen run): make build_holdout_e8.py:266-268
  base-year recon `raise`, and drop the dead holdout_e8.py:129 dedup assert (uniqueness is enforced upstream).

### T-024 B1b within-company insider-buying flow as a timing event (new thesis)
- status: done (2026-11-28, FAIL, audit-confirmed round 1) | owner: agent | holdout: locked
- source: picked 2026-11-27 from the P-001 idea queue, catalog id B1b (the within-company variant the B1 RESULTS names).
  DECISIONS-LOG D-100. One thesis in flight.
- thesis: within a company, a shift to net insider buying after a run of net selling (or net buying above the company's
  own trailing norm), read from the CVM art. 11 monthly form (VLMO) and dated at the form's Data_Entrega, predicts a
  positive forward abnormal return vs BOVA11 over a short horizon (post-event drift), small and mid caps. This is a
  within-company FLOW / timing signal, demeaned by company, so by construction it is NOT the between-company level that
  made B1 FAIL. B1's pooled NPR was a company trait (company-block p 0.079, FM p 0.0025; LESSONS 12, 15), and B1's
  RESULTS explicitly names "a within-company version (demeaned by company, or 'first net buy after n months of
  selling')" as "a new pre-registration with its own multiple-testing count, not a rescue of this one." Clean
  directional sign: insiders turning net buyers is bullish.
- why B1b over the alternatives (the two P-001 criteria, D-100): clearest mechanism + cheapest clean data among the
  not-yet-exhausted catalog. Mechanism: insider buying predicting returns is one of the most documented signals in
  finance, and the within-company flow is a dated timing shape, the LESSON 12/15 test B1 itself pointed to, which
  sidesteps the between-company trait confound the whole arc keeps hitting. Cheapest clean data: the insider event panel
  is already built, parsed and PDF-cross-checked on disk (b1/events_b1.csv, 2,780 company-month rows: cnpj, ref month,
  Data_Entrega, ticker, buy_brl, sell_brl, npr), the price + BOVA11 panel is on disk (b1/px_acn.parquet), and fish.score
  is on disk; no operator download. Rejected: M6 (fund short book, the standing best NEW mechanism but its CVM FI-CDA
  data is NOT on disk anywhere under keranos, a 96+ monthly-file fetch, fails cheapest-clean-data); I2 (covenant-waiver
  AGD subset of I1, density risk over J9); E6/E7/E9 (more cross-sectional forensic ratios, the 0-for-N trait shape);
  D3/E13/I6/I7 (done or dropped).
- distinctness verified at the code/ledger level (D-099, C-050), signal side only, no return joined, no fish.score: the
  search ledger holds ZERO within-company insider rows. The only grep hits for within/demean are the J9-within-demeaned
  PGFN rows and I10's "within-company FR count" note, both other tests. The 10 B1 ledger rows (lines 55-64) are all
  POOLED NPR variants (primary, 5d, 63d, controller, board+officers, netvol/adv, buy-only, sell-only, no-spike, late);
  none demeans by company or uses a reversal/streak event. So B1b's signal has never been joined with a return, and it
  is clean for a fresh pre-registration (rule 1 / hard constraint 2).
- disclosed concerns carried to the next step (the event-set + feasibility gate), before any prereg or join: (1)
  DENSITY. The clean within-company event ("first net buy after a run of net selling") is a subset of the 2,780
  company-months, and events_b1.csv holds only months with an open-market trade, so a "run of selling" must be defined
  over the observed form sequence, not calendar months; the gate must confirm the kept event count clears the >=50 floor
  over the 215 B1 companies (the E13/E14/I6 sparse-null DROP risk). (2) SIGNAL FORM. Two candidate forms (demeaned NPR
  scored per form date; reversal-event "first net buy after k net-sell months") need one pinned as primary in the PREREG
  with the rest report-only (multiplicity). (3) KEY + DEDUP by (root, event_date), month-fold per LESSONS 13/14. (4)
  LESSON 6: price-only in search (fatcot-adjusted, marked), total return in holdout. (5) B1's known source gap (version-1
  forms the open-data file dropped, about 1 event in 8) is inherited; disclose, do not change the panel.
- progress (2026-11-27, picked + inputs verified on disk; signal side only): confirmed (C-012/C-050/D-099) the
  within-company insider signal is clean — 0 such rows in fishing/ledger.csv (155 rows total; the 11 "b1" hits are the 10
  pooled B1 rows + a J9 note substring; the 4 within/demean hits are J9 and I10). Confirmed the on-disk inputs:
  b1/events_b1.csv (2,780 company-month events, columns above), b1/px_acn.parquet (prices + BOVA11, used by B1),
  fish.score. No return joined, no fish.score ran, no prereg signed, no frozen PREREG / SURVIVORS / ledger row / holdout
  touched. This fills the one-thesis slot (T-024 in flight; do NOT pick a second thesis).
- progress (2026-11-27, event set characterized + PROCEED at the gate): wrote and ran BASE/b1b/characterize_events.py
  and BASE/b1b/EVENT-SET.md (output b1b/event_set.json). Signal side only: read only b1/events_b1.csv, joined NO
  return, opened NO price file (b1/px_acn.parquet untouched), called NO fish.score, signed NO prereg. The B1 insider
  panel is 2,780 forms / 223 roots, delivery dates 2023-2025, strongly net-selling (npr median -0.80), so a reversal
  to buying is the minority, meaningful state. REVERSAL event (npr>0 after a run of k observed net-sell forms, the
  I1/I12 treatment-and-control timing shape): k=1 315 events / 141 companies (by year 73/145/97), k=2 184/112, k=3
  122/87. The >=50 floor clears 6.3x at k=1 and 2.4x even at the strict k=3, with room for the ~8% B1 liquidity haircut
  (deferred to BUILD, reads prices). (root, delivery-date) key collisions ZERO at every k (LESSON 13 safe). Degenerate-
  null / power check (the E13/I6 gate): every treatment company ALSO carries control months (treat+control 141/112/87,
  treat-only 0), so the treatment-and-control company-block null is fully powered -- the opposite of the sparse DROP
  cases. Concentration LOWEST of the program (top-5 11.1% at k=1 vs I1's 42%, I12's 16%). Trait-vs-flow separation
  holds: full-sample between/within variance of npr is 0.39 / WITHIN 0.61 (majority within-company, the E1 structural
  check), so the signal is a genuine within-company flow, not pre-doomed to the between-company reading that made B1
  FAIL; within-company lag-1 autocorr 0.127 (low, unlike LESSON 3's 0.6 / E1's 0.77). One data quirk (PETZ3 2024-09 npr
  1.196 from a negative sell value) is inert for the reversal form, carried to the PREREG as a clip/refiled pin.
  Verdict at the gate: PROCEED (D-101) -- every criterion clears with margin (floor, non-degenerate null, trait-vs-flow
  separation, low concentration). Verified (C-012/C-050): 0 B1b rows in fishing/ledger.csv (155 total), holdout
  b2/px_acn_holdout.parquet mtime unchanged 2026-11-05. No frozen PREREG / SURVIVORS / ledger row / holdout touched.
  Infra note: the root volume was full (ENOSPC) at the start; freed ~10 GiB by removing only regenerable package
  download caches (~/.cache/uv, pip), no research evidence touched.
- progress (2026-11-27, PREREG SIGNED): wrote and froze BASE/PREREG-B1b-within-company-insider-flow.md (sha256
  2e2c17a233ad890dd47d470197a69a194c32ff9e04917ac1897652ad8109c07d, snapshot prereg_snapshots/2e2c...c07d.md per
  LESSON 19, signature with signed_at_utc 2026-11-27T09:12:30Z), signed before any join of the signal with a return.
  Pinned the two design choices the D-101 gate left open (D-102): (1) PRIMARY signal form = the REVERSAL event (Form A,
  within-company treatment-and-control monthly panel, the I1/I12 estimator; treatment = reversal to net buying, control =
  the company's own non-reversal insider-form months); continuous trailing-demean NPR (Form B) report-only. (2) PRIMARY
  run length k=1 (315 events / 141 companies, floor 6.3x, the literal "first net buy after a run of selling"); k=2/k=3
  report-only. One survivor-eligible primary B1b-primary (price-only, one-sided positive, company-block null via
  fish.score; stratified null + FM report-only). PASS bar: company-block p<0.01, rho>0, same sign 2023/2024/2025, holds
  without the top company, >=50 kept treatment-months. Multiplicity: 154 logged tries before this test (155 ledger lines,
  one header), one primary added. Verified first (C-012): fish.score/block_p API and the b1 liquidity constants
  (MIN_PRESENCE 0.80, MIN_VOL 200k, LOOKBACK 21, SPIKE 0.15), reused not re-invented. Disclosed limit pinned (not
  resolved): the control confound — the control includes net-sell months, so the primary partly reads "buying beats
  selling"; the within-company null is valid for the pinned claim, the bias is toward a larger effect (FAIL conservative),
  and a report-only net-buy control probe (reversal vs own other net-buy months) separates reversal-info from
  net-buying-level. Also pinned: npr==0 tie rule, PETZ3 clip, version-1 npr (refiled sensitivity report-only), B1
  source gap inherited. Verified at signing (C-012/C-050): 0 B1b rows in fishing/ledger.csv (155 total), holdout
  b2/px_acn_holdout.parquet mtime unchanged 2026-11-05, no fish.score ran, no return joined, snapshot byte-identical to
  the signed file. No frozen PREREG / SURVIVORS entry / ledger row / prior DECISIONS entry edited.
- progress (2026-11-27, BUILD-B1b dated): wrote and dated BASE/b1b/BUILD-B1b.md, the construction doc, before any code
  and before any join of the signal with a return (LESSON 21). Decision D-103. It fills the construction below the frozen
  PREREG (sha256 2e2c...c07d, re-verified intact this run): the reuse map (b1/score_b1.py Prices/window_return/adv/
  in_universe/start_idx + the b1 constants SPIKE 0.15 / MIN_PRESENCE 0.80 / MIN_VOL 200k / LOOKBACK 21, reused not
  re-invented, C-006); the panel source (the already-built b1/events_b1.csv form-months, no VLMO re-parse, stored ticker
  reused); the 141 reversal-root universe fixed BEFORE the return filters; the ordered-sequence k=1 prior-run lookup; the
  npr>0 / npr<=0 tie rule; the POSITIVE 1/0 signal encoding (NOT I1's negation, because the reversal is bullish so rho>0
  already supports); the entry at the open of the first trading day after `entrega` for BOTH treatment and control
  (removes the I12 within-month entry-day asymmetry); the fixed filter order with named counters; the end-of-calendar
  truncation (prices end 2025-12-30); one new ledger row only (report-only breakdowns via the pure fish functions); and
  the build-then-score split (D-023). One construction detail resolved before the join, not after a result: the frozen
  null period key is `ref` and fish.score raises on any period < 2023-01; exactly ONE of the 2,780 forms carries a
  pre-2023 ref month (2022-03, a CONTROL, delivered 2023-05-22, trades on 2023 prices), dropped with a named counter,
  0 treatments affected, the 50-floor and the verdict untouched. Also corrected the event-set liquidity-haircut note: the
  315 k=1 treatments are ALREADY liquidity-passed (events_b1.csv is post-in_universe), so the real haircut is the spike
  guard + December-2025 end-of-calendar, not ~8%; the kept count is confirmed at the build step, not assumed. Verified
  first (C-012/C-050): events_b1.csv 2,780 rows / 223 roots / 0 roots with >1 CNPJ / 0 (root,ref) collisions; 315 k=1
  treatments (0 pre-2023 ref) + 2,048 controls over 141 roots, 0 panel-key collisions; px_acn 2023-01-02..2025-12-30
  (749 days), BOVA11 749 rows; 0 B1b rows in fishing/ledger.csv (155 lines), holdout b2/px_acn_holdout.parquet mtime
  unchanged (2026-11-05 21:42), PREREG sha256 + snapshot byte-for-byte intact. No fish.score ran, no signal joined a
  return, no frozen PREREG / SURVIVORS entry / ledger row / holdout touched.
- progress (2026-11-28, panel built + verified): wrote BASE/b1b/build_b1b.py (BUILD-B1b sections B, C, D) and ran it.
  It joins the signal with the 21-day abnormal return but calls NO fish.score and reads NO holdout (the D-023
  build-then-score split). Reused (C-006) b1/score_b1.py Prices/window_return/adv/in_universe/start_idx + the b1
  constants and b1b/characterize_events.py root/company_sequences/reversal_events (the frozen reversal rule), imported
  not re-invented. Reconciliation against event_set.json all pass (C-012): 315 k=1 treatments, 141 reversal roots, 2,048
  controls (raw panel 2,363). The three zero-expected counters are all zero (no "no trading day after delivery", no
  "ticker absent", no "liquidity filter" drop). Return drops: 104 on a >15% spike or a missing price, 70 on the
  December-2025 end-of-calendar truncation, 1 the single pre-2023 reference-month control (GFSA3 2022-03, delivered
  2023-05-22, exactly the BUILD-B1b item-13 row). Kept panel 2,188 = 292 kept treatments + 1,896 kept controls; the 50
  kept-treatment floor clears 5.8x. (root, ref) unique over kept rows (0 collisions), so fish.block_p will not raise
  (LESSON 13). Hand-checks end to end: treatment PRNR3 ref 2023-02 enters 2023-03-08 (D+1 open after entrega 2023-03-07),
  abnormal -0.0398; a 2023-01 control of the same root enters 2023-02-09, abnormal +0.0158; the dropped 2022-03 GFSA3
  control carries the named drop reason. Decision D-104. Verified (C-012/C-050): 0 B1b rows in fishing/ledger.csv (155
  lines, unchanged), holdout b2/px_acn_holdout.parquet mtime unchanged (2026-11-05 21:42), no fish.score ran, PREREG
  sha256/snapshot intact. Files: b1b/build_b1b.py, b1b/events_b1b.csv, b1b/build_b1b_counts.json. No frozen PREREG /
  SURVIVORS entry / ledger row / holdout touched.
- progress (2026-11-28, scored once): wrote BASE/b1b/score_b1b.py and ran it ONCE (outputs b1b/results_b1b.json,
  b1b/RESULTS-B1b.md). VERDICT FAIL (BUILD-B1b item 22), pending the mandatory fresh-context audit. The pre-registered
  primary reads near zero: rho -0.0042 (not > 0), company-block p 0.5692 (not < 0.01), stratified p 1.0, by-year signs
  not in agreement, rho without the top company 0.0006, FM p 0.6078 (report-only). 292 kept treatment-months clear the
  50-floor 5.8x, so item-19 FAIL fires (rho <= 0.02 and p >= 0.05). The internal fish.score survivor flag (False) was
  ignored per item 22 (FM is dropped, fm_p nan). Every report-only cut agrees it is near zero: k=2 rho -0.033, k=3 rho
  -0.024, 63-day rho +0.009 (p 0.32), large-cap drop rho -0.009, net-buy control probe rho -0.047 (no reversal-specific
  information above plain net buying). The continuous demean (Form B) is the only positive read (rho +0.036) but p 0.28,
  report-only, never survivor-eligible. The event-study mean abnormal is -0.0075, but the 120-day placebo matches it
  (-0.0110), so the slight negative tilt is a baseline property of these names, not an event drift (LESSONS 4, 15). This
  closes the within-company escape B1's RESULTS named: the B-arc now FAILs on the pooled level (B1), the federal-debt
  level (B2) and the within-company reversal flow (B1b). Decision D-105. The scoring de-risks the one irreversible
  ledger write: the pure-function preview, the build cross-check and all report-only breakdowns run BEFORE the single
  fish.score call, and the cross-check reproduced the frozen events_b1b.csv bit for bit (2,188 kept rows, identical
  keys, max abnormal diff 0.0). Verified (C-012/C-050): exactly ONE B1b row in fishing/ledger.csv (156 lines now, was
  155), holdout b2/px_acn_holdout.parquet mtime unchanged (2026-11-05 21:42) and never read, no survivor minted, PREREG
  sha256 (2e2c...c07d) + snapshot intact. No frozen PREREG / SURVIVORS entry / prior ledger row / holdout touched.
- progress (2026-11-28, mandatory audit done, round 1): pinned the 12 scored/frozen/reused files by sha256
  (audit-b1b/r1/SHAS.txt) and wrote the threat model (audit-b1b/r1/THREAT-MODEL.md), then ran four fresh-context
  auditors on the canonical axes read verbatim (correctness from audit-convergence, plus quant-harness/axes/ look-ahead,
  stats-validity, blind-replication) and a false-positive evaluator, each barred from the locked holdout and from any
  pre-2023 month. Recorded `audit-ledger record keranos-b1b-insider-flow 1 --real 3 --latent 0 --fp 0 --budget 3`
  (rounds=1 budget=3 clean_streak=0 state=CONTINUE). Verdict-affecting findings ZERO: correctness, look-ahead, stats and
  blind each reproduced the FAIL bit for bit (independent rho -0.0042, company-block p 0.5692; 0 ordering inversions and
  entry strictly after Data_Entrega, robust to +/-1-day entry and the -60..+90 event-date curve; the company-block null
  well-centred at obs -0.14 sd, 0/141 leave-one-company removals cross the 0.02 bar, within-company split a coin flip
  t 0.39; blind rebuild to the digit, max abnormal diff 5e-7). The false-positive evaluator returned REAL=3 LATENT=0
  PLAUSIBLE=0 FALSE-POSITIVE=0, all documentation-class, none verdict-affecting: (1) the frozen PREREG universe line
  says "financial firms out" but the reused B1/B2 filter is liquidity-only (panel holds ITUB4/BBAS3/BBDC4/ITSA4; F32
  bounds it, rho stays -0.0092; PREREG frozen, NOT edited); (2) the stratified null returned 1.0 by construction (every
  root has a unique ref-month set -> singleton strata), contradicting the PREREG/BUILD "two nulls almost agree" claim
  and voiding the near-bar tie-breaker for this irregular-filing panel (recorded in RESULTS, not back-written); (3) a
  RESULTS 63-day sign word (fixed). Decision D-106: close the audit at round 1 (FAIL / no survivor, documentation-only
  findings change no number, two clean rounds unreachable within budget 3 for a frozen FAIL; the E14 D-025 / X2 D-003
  precedent; a budget extension is the operator's call, C-097). Folded the audit into b1b/RESULTS-B1b.md and recorded
  the B1b row in research/INDEX.md. Verified (C-012/C-050): holdout b2/px_acn_holdout.parquet mtime unchanged
  (2026-11-05 21:42) and never read, fishing/ledger.csv still 156 lines (the audit mints no row), frozen PREREG-B1b
  sha256 2e2c...c07d + snapshot intact. No frozen PREREG / SURVIVORS entry / ledger row / prior DECISIONS entry edited.
  Files: audit-b1b/r1/{SHAS.txt, THREAT-MODEL.md, correctness/FINDINGS.md, lookahead/FINDINGS.md, stats/FINDINGS.md,
  blind/FINDINGS.md, fp/EVAL.md + per-axis recompute scripts}.
- next: none. T-024 (B1b) is DONE — FAIL / no survivor / near-zero within-company reversal flow, audit-confirmed round
  1, recorded in INDEX. The one-thesis slot is now FREE. The next ready agent task is the P-001 idea queue; do NOT start
  it in the same run that closes T-024 (one-thesis cadence). Candidate future harness change (not a patch to this frozen
  run): a lesson beside LESSON 14 that a company-block stratified null collapses to p=1.0 when every company has a
  unique period-set, plus a guard in fish.block_p_stratified that flags all-singleton strata.

## Blocked

### T-023 E2 cash-flow accruals anomaly (new thesis)
- status: dropped (2026-11-27) | owner: agent | holdout: locked
- source: picked 2026-11-27 from the P-001 idea queue, catalog id E2 (DECISIONS-LOG D-098); dropped the same week
  at the event-set gate (DECISIONS-LOG D-099).
- thesis: the cash-flow form of the accrual anomaly (Sloan 1996). Accruals = (net income DRE 3.11 - cash from operations
  DFC_MI 6.01, with DFC_MD 6.01 as fallback) / average total assets (BPA 1, current and prior-year). The signal is
  -accruals: firms whose earnings rest less on accruals and more on cash earn higher forward total return vs BOVA11, a
  cross-sectional rank. One-sided, the E8 +coverage shape. This is NOT E1 re-run and NOT rule-7 tuning: E1 (FAIL) used
  the balance-sheet accrual measure, which Hribar and Collins (2002) show is contaminated by non-operating events (M&A,
  divestitures); the cash-flow measure here is the literature's recommended fix, a distinct signal with its own prereg.
  Caveat carried into the design, not a blocker: accruals are a company trait, and traits in this program have resolved
  to non-tradeable between-company ranks (LESSONS 10, 12, 15); the prereg will pin the within-company split and the
  company-block null that diagnose that. Data is one on-disk source, no text matching, no operator download.
- progress (2026-11-27): picked E2 over E6/E7 (investment, text-match risk), E9 (leverage trait, E8/E10 class), I8/I9
  (text-classified sparse events) and M6 (not on disk) (D-098). Verified on disk (C-012, signal side only, no return
  joined): DFP at out/deep-research/raw/dfp holds dfp_cia_aberta_{2019..2026}.zip; the 2024 zip carries DRE, DFC_MI,
  DFC_MD and BPA members; NI = DRE 3.11, CFO = DFC_MI 6.01, total assets = BPA 1, all three present with the expected
  labels; 444 consolidated companies carry all three legs in 2024 against the 217-root J9 universe. The reusable panel
  machinery (e8/characterize_events.py load_store / panel / read / root / to_float), the J9 returns panel
  b1/px_acn.parquet (BOVA11) and the locked 2021-2022 holdout b2/px_acn_holdout.parquet are all on disk. No signal
  joined a return. No fish.score ran. No PREREG-E2 signed. 0 E2 rows in fishing/ledger.csv (155 total, E8 control = 1),
  holdout untouched, no frozen artifact touched. The one-thesis slot is now held by T-023.
- progress (2026-11-27, DROPPED at the gate): the first step (characterize_events.py, the E8 analog) starts by
  verifying the inputs against the nearest prior test's code (C-012). That read E1's code, and the T-023 / D-098
  distinctness premise is backwards. E1 (T-016, FAIL) ALREADY used the Hribar-Collins CASH-FLOW accrual
  `acc = (ni_ttm [DRE 3.11] - cfo_ttm [DFC 6.01]) / avg total assets [BPA 1]`, signal = -accruals
  (e1/characterize_events.py:13-18, e1/build_e1.py:9,145-146); the balance-sheet measure "the on-disk panel cannot
  compute anyway (no working-capital line items)" and was never computed. So E2 equals E1 re-measured, differing only
  in the accounting period (annual DFP vs E1's ITR trailing-twelve-month) plus a direct-method CFO fallback. Same
  construct, sign, scaler, 217-root J9 universe, 2023-2025 search window. E1 is a settled FAIL on this sample (rho
  -0.1081, WRONG sign, company-block p 0.987, audit-confirmed round 1). Re-scoring it is tuning a failed test on the
  same data (AGENTS rule 7 / hard constraint 6), so E2 is dropped at the gate. No panel built, no join, no PREREG-E2
  signed, no fish.score, holdout untouched, no frozen artifact / ledger / prior DECISIONS entry edited. Decision D-099.
  Files: BASE/e2/DROP-NOTE.md (code-grounded), research/DECISIONS-LOG.md (D-099).
- next: none. T-023 is dropped. The one-thesis slot is free. The next ready agent task is P-001: pick ONE idea whose
  mechanism E1 / E5 / E8 / E10 did not already test (not a cross-sectional accrual or leverage ratio), add it as a new
  T-NNN, verify its inputs against the nearest prior test's code, then sign its pre-registration before any join. Do
  NOT reframe E2 into another accrual variant.

### T-008 J9 forward read
- status: blocked until 2027-01-15 | owner: agent
- next: score the forward window with the frozen J9 rules (BASE/j9/).

### T-009 F1 forward read
- status: blocked until 2027-01-15 | owner: agent
- next: extend BASE/fishing/forward_f1.py to Dec 2026 and score with the frozen rules.

### T-028 Monthly price download (operator, 2 minutes)
- status: recurring, first due now | owner: operator (B3 terms: manual browser download, captcha, personal use)
- why: every forward read waits on prices (lib/price_status.py). On 2026-11-28 the j9 panel ends 2026-11-04, the b1
  21-day panel ends 2025-12-30, and no raw COTAHIST file is on disk (the ~/Downloads copies are gone, the
  forward-data/COTAHIST_A2025.TXT link is broken). Without the raw files, no panel can be rebuilt or extended.
- steps: (1) open the B3 "Cotações históricas" page in a browser, solve the captcha, download COTAHIST_A2026.ZIP
  (the current-year annual file, cumulative to date); (2) save it under ~/Downloads and unzip it; (3) tell the agent
  "COTAHIST baixado". The agent re-parses with j9/parse_cotahist_j9.py and runs lib/price_status.py.
- next: repeat on the first working day of each month. In 2027-01 also download COTAHIST_A2027 for the exits.

### T-029 Combined avoidance book (next thesis shape, after T-025 leaves the slot)
- status: queued | owner: agent | holdout: locked
- idea: one pre-registered test of an equal-weight small and mid-cap book that drops the worst quintile of each of a
  FIXED set of distress signals (E8 coverage, J9 PGFN debt, the X1 flags), scored as one primary against the full
  universe, with the X1 50% kept-share floor. One test, not one per filter (multiplicity, lib/ledger_bar.py).
- before signing: lib/power.py on the combined panel; pick a horizon that the MDE supports; the 2021-2022 E8
  holdout is spent, so the out-of-sample read is the 2026 forward (no in-sample combined score was ever computed).
- note: T-026 S1 (E8 + J9) is the first slice of this shape; do not score T-029 on the same 2026 rows as T-026
  without counting it as a further read.

### T-030 Credit hypothesis: solvency signals vs debenture prices (source vetting done, collection blocked)
- status: blocked (operator decision on terms) | owner: operator, then agent | holdout: n/a
- idea: E8 coverage and J9 PGFN debt are default-risk signals. In equities they only help to avoid names; on
  debentures the same signal may price directly (a change in the %PU da Curva or the spread).
- vetting (2026-11-28, research/sources/DEBENTURES-FACTS.md): ANBIMA free rates hold only 5 days and its terms ban
  automated tools even for own use (clause 2.4); ANBIMA Feed is paid (R$ 1.144,16/month, hard stop). debentures.com.br
  (SND) has daily trade prices and %PU da Curva since 1992 and the issuer CNPJ, but it has no terms page, ANBIMA owns
  it, the trades are B3 (Cetip) registrations, and it says it will shut down (no date). CVM offer datasets (ODbL)
  give the issuer link and the terms, no prices.
- operator decisions: (1) collect from debentures.com.br or not: ask ANBIMA in writing / slow one-time backfill under
  the literal terms / stop; (2) accept the B3-rights uncertainty or not.
- next (agent, after a yes): measure the overlap of SND issuers (with a subsidiary-to-parent CNPJ map) with the J9
  roots and the no-trade-day rate BEFORE any PREREG; then lib/power.py on that panel.

### T-026 E8 long-only avoidance book + one stacked J9 filter, forward read
- status: blocked until 2027-01-15 (first 2026 window completes) | owner: agent | holdout: spent (E8), not used here
- source: operator request 2026-11-28 ("testa o filtro, e da pra testar mais filtros em cima deste primeiro").
- spec: BASE/e8/FORWARD-E8-LONGONLY.md (sha256 c1524179...a2b4, snapshot prereg_snapshots/c1524179...a2b4.md,
  signed 2026-11-28 before any 2026 join). P1 = equal-weight book without the lowest-coverage quintile vs the full
  universe. S1 = P1 book without the highest J9 debt quintile vs P1. Two reads only, one fish.score row each.
- progress (2026-11-28): in-sample quintile means were seen BEFORE the freeze (book without Q1 beat the universe on
  16 of 16 search and holdout dates, +5.9 pp / +4.2 pp, beat BOVA11 on 1 of 9 and 3 of 7). Declared report-only, no
  evidence. Verified: 0 E8L ledger rows (control: 1 E8-primary row), holdout parquet mtime 2026-11-05 21:42:55.
  Decision D-110.
- next: same data prerequisites as T-008 and FORWARD-E8 (COTAHIST 2026/2027 is an operator download, then the
  extended J9 pipeline). Score P1 and S1 once each with the frozen rules. A third filter needs its own frozen doc first.

### T-010 X1 pre-registration
- status: done (2026-11-14) | owner: agent
- result: SIGNED PREREG-X1-red-flag-exclusion.md, before any data join (no X1 ledger row, no x1/ dir existed).
  sha256 315753ed...e78e, bytes snapshotted to BASE/prereg_snapshots/315753ed...md (LESSON 19), signature
  BASE/PREREG-X1-red-flag-exclusion.signature, signed_at_utc 2026-11-15T02:16:34Z, 6 h agent-work cap starts now.
  Decision D-014. The spec is pre-join, complete and deterministic, and encodes LESSON 2/20 (delivery dates),
  LESSON 17 (FRE-version flags excluded), LESSON 3/12/15 (company-block null for a cross-sectional claim),
  the J9-audit drop of FM-NW, rule 4 (total returns vs BOVA11 from the J9 pipeline), rule 5/LESSON 7 (locked
  2021-2022 holdout, run once after a search PASS). Residual concerns carried to the search code + the mandatory
  audit, not blockers to the freeze: snooping (flags induced from the 2026 dossiers, mitigated by the strict bar
  and untouched holdout), F7 needs the LESSON 18 sentinel-root guard, and the holdout step must first confirm the
  J9 2021-2022 holdout is unseen.
- next: none. T-011 (X1 search run) is now ready.

### T-011 X1 search run
- status: done (2026-11-15) | owner: agent | holdout: locked
- progress (2026-11-15): wrote and froze BASE/x1/BUILD-X1.md, the construction-decisions doc (the j9/DECISIONS.md
  analog) for all 7 flags + scoring, before any code and before any flag joined a return (D-015). It pins, grounded in
  the data confirmed on disk this run: F1 = events_j9.csv `j9` worst quintile per date (ties by root); the fundamentals
  panel picks filings by delivery date DT_RECEB <= E (point-in-time, LESSON 17/20); the TTM formula reuses
  shortlist.py; F5 = IPE Tipo "Aumento de capital ... RCA" or grupamento/inplit text in (E-365,E]; F6 = the parecer
  auditor report joined to DT_RECEB, with the substring list + per-substring counts written to RESULTS (NL-text-match
  class, C-068 guard); F7 = PGFN "Benefício Fiscal" PRINCIPAL over group members / assets, worst quintile, with the
  LESSON 18 sentinel-root guard + dropped-root counter. Verified (C-012): 1,879 events over 10 dates, every (lr,e) key
  unique (no LESSON 13 collision), all carry a total return and BOVA11, basis 1,867 con / 12 ind. Data sources all
  present on disk: DFP 2021-2026, ITR 2020-2026, IPE 2022-2025, ITR+DFP parecer members, PGFN b2/extract/<dump>/
  snapshots (Benefício Fiscal present), b2/group_map.csv. No fish.score call ran, no frozen artifact touched, the
  2021-2022 holdout untouched. The 6 h agent-work cap started at the PREREG signature (2026-11-15T02:16:34Z).
- progress (2026-11-15, fundamentals panel built + verified): wrote BASE/x1/build_fundamentals.py (items 6-12) and
  ran it. Output x1/fundamentals.csv (1,879 rows, one per event, every (lr,e) key unique) + x1/fundamentals_counts.json.
  The panel dates by delivery (DT_RECEB <= E), reuses the shortlist.py TTM formula, fixes basis per company by the
  shortlist rule (con if any con DFP, else ind). Verified three ways (x1/VERIFY-fundamentals.md): (1) panel run as of
  2026-11-10 reproduces the shortlist EBIT and CFO TTM to the real for TRIS3 (con), COCE5 (ind) and HBRE3 (con), both
  ITR quarters; (2) where both pick an ITR balance, X1 total assets equal the independent events_j9.csv a1 in 1,813 of
  1,815 (the 2 off are restatements, zip-vs-cvm-cache vintage, LESSON 17/20); (3) basis is 1,879 con / 0 ind under the
  shortlist rule (J9 had 12 ind under its per-filing rule; item 9 fixes the per-company rule, D-015). Missing inputs:
  3 events no DFP base, 33 more no clean TTM (DFP base > 1 yr older than the ITR, non-December fiscal year or a
  consolidated-statement gap; shortlist.py has the same limit), 13 no b0 for F4. 1,876 carry account 1.02 so F4 can
  read intangibles; 0 bank-layout 1.02.04 in this universe. No fish.score ran, no frozen artifact / ledger / holdout
  touched. No new protocol decision (construction follows the frozen BUILD-X1; the J9 divergences are item 9 + LESSON 2
  look-ahead, both dated before the join in D-015).
- progress (2026-11-15, flags built + verified): wrote BASE/x1/build_flags.py (items 13-20) and ran it. Output
  x1/flags.csv (1,879 rows, F1..F7 per event, n_flags), x1/flags_counts.json, x1/flags_audit.json (the F5/F6/F7
  match detail + C-068 per-substring counts for RESULTS). Counts: F1 381, F2 372, F3 78, F4 126, F5 397, F6 84 (28
  modified opinion + 56 going-concern), F7 379; kept (n_flags==0) 669 of 1,879. F2 absent 36, F3 absent 36, F4 absent
  16, F7 absent 3 (all = missing fundamentals input, from the 3 no-DFP + 33 no-TTM events). Sentinel-root guard dropped
  0 (J9 already resolves group roots). Two construction refinements dated before any join (D-016): (1) F6 reads the
  STRUCTURED opinion-type field (ITR TP_RELAT_ESP, DFP TP_RELAT_AUD), not free text — a cross-tab proved the BUILD-X1
  item-18 substring rule invalid (bare "ressalva" fires on 462 clean filings), and the structured field is the faithful
  reading of the PREREG's opinion-type language (C-068 / LESSON 9); the going-concern leg stays the real emphasis
  heading. (2) a per-date quintile ranks only events with the signal and flags ceil(0.2*n_present) (F1 unaffected).
  Verified each flag against named events (C-012): F1 boundary exact/monotone on 2024-05-16; F5 AMER3/GFSA3 real RCA
  capital increases, ELET3 clean; F6 AMER3 structured Negativa de Opinião (FY2022 DFP), SEQL3 going-concern heading,
  ELET3 clean; F7 SEQL3 benefit_load recomputed matches bit-for-bit; F2/F3/F4 arithmetic reproduce (ARML3/TCSA3/FIQE3).
  No fish.score ran, no frozen PREREG/SURVIVORS/ledger row touched, the 2021-2022 holdout untouched.
- progress (2026-11-15, scored once + RESULTS written): wrote BASE/x1/score_x1.py (BUILD-X1 items 21-29) and called
  fish.score(name="X1-primary", family="X1", returns="total") ONCE. One new ledger row X1-primary (1,879 events, 217
  companies, 10 dates). The 2021-2022 holdout was not read. VERDICT INCONCLUSIVE (PREREG item 23), pending the mandatory
  fresh-context audit. The statistics clear their bars but one PASS condition fails: GAP +4.99 pp (bar +1.5), company-block
  p 0.0005 (bar <0.05), stratified p 0.0015, rho +0.1479, GAP by year all > 0 (2023 +1.58, 2024 +9.43, 2025 +2.24), but
  min kept share 0.335 < the 0.50 floor (the 7 flags exclude ~64% of names). Not FAIL (GAP >> +0.5 pp, no two years <= 0).
  Files: x1/score_x1.py, x1/results_x1.json, x1/RESULTS-X1.md. Report-only notes: F4 alone has a negative GAP (-1.86 pp);
  the 2-flag-threshold GAP is +4.98 pp while keeping far more names; item 28 (J9 residual test) deferred (no residual
  columns on disk, an unfrozen residualization would be post-hoc). Decision D-017. No frozen PREREG/BUILD/SURVIVORS/ledger
  row edited; one row appended (allowed, rule 3/5).
- progress (2026-11-15, mandatory audit done, round 1): ran the AGENTS-rule-6 audit over the pinned x1/ files
  (audit-x1/r1/SHAS.txt, all six verified intact first): four fresh-context auditors on the canonical axes read verbatim
  (correctness from audit-convergence, plus quant-harness/axes/ look-ahead, stats-validity, blind-replication) and a
  false-positive evaluator. Recorded `audit-ledger record keranos-x1-redflag 1 --real 4 --latent 0 --fp 4` (rounds=1
  budget=3 clean_streak=0 state=CONTINUE). Correctness ZERO and blind ZERO reproduced every verdict-driving number bit
  for bit; FP verdict real 4 / latent 0 / fp 4, NONE verdict-changing. The 4 REAL findings: (1) F7 look-ahead
  (build_flags.py group_at used a future FRE group for 681 events, dropped the J9 point-in-time guard, LESSON 17;
  immaterial and deflating — corrected GAP +4.99->+5.26 pp, min kept share 0.335 and INCONCLUSIVE unchanged); (2) the
  mean GAP rests on one microcap (AMBP3 +1398% on 2024-05-16 = 45% of the sum; the rank test is robust, leave-one-out
  GAP +3.02 pp); (3) p 0.0005 does not carry 144 prior tries (Bonferroni ~0.073); (4) F5 alone drives the headline
  (+5.52 pp; snooping, D-014). Verdict stays INCONCLUSIVE, audit-confirmed robust. Folded the findings into
  x1/RESULTS-X1.md (dated audit section), recorded the X1 row in research/INDEX.md, logged D-018. Did NOT re-run to adopt
  the corrected +5.26 (rule 7 / LESSON 21). Holdout untouched (not a PASS; hard constraint 1). Audit closed at round 1
  (two clean rounds unreachable for a frozen run; a budget extension is the operator's call, C-097).
  Files: audit-x1/r1/{correctness,lookahead,stats,blind}/, audit-x1/r1/fp/EVAL.md, audit-x1/r1/SHAS.txt.
- next: none. T-011 is done — INCONCLUSIVE, audit-closed, recorded in INDEX. Two follow-ups for a FUTURE run, each a NEW
  frozen pre-registered test, not a patch to this run (rule 7 / LESSON 21): (a) fix the F7 group_at future-FRE leak
  (reuse the J9 point-in-time guard) before F7 is ever used on a PASS/holdout/re-spec path; (b) a less-aggressive
  exclusion (e.g. the 2-flag threshold, which keeps far more names) is a new pre-registered test if the owner wants the
  kept-share floor met. X1's thesis slot is now free. Next ready agent task: T-007 (blocked until 2026-11-17), then the
  P-001 idea queue when no scored task is ready. Do NOT start P-001 in the same run that closes X1.

## Idea queue

### T-025 E7 investment anomaly: fixed-asset investment rate as a cross-sectional return signal (new thesis)
- status: done (2026-11-30, FAIL, audit-confirmed round 1) | owner: agent | holdout: locked
- source: picked 2026-11-28 from the P-001 idea queue, catalog id E7 (DECISIONS-LOG D-107).
- thesis: a high rate of fixed-asset investment predicts a lower forward 12-month total excess return vs BOVA11, small
  and mid caps (the investment factor: Titman, Wei and Xie 2004; Cooper, Gulen and Schill 2008; Fama-French CMA).
  Measure (pinned exactly in the PREREG, not here): net fixed-asset investment = the year-over-year change in
  (Imobilizado 1.02.03 + Intangivel 1.02.04) over lagged Ativo Total (code 1), on the annual DFP base, dated at
  DT_RECEB, scored against the J9 12-month total excess return. Primary sign: high investment, lower return. Capex /
  depreciation (the catalog measure) is a report-only companion, because capex needs a DFC text match (C-068/C-069).
  It is a cross-sectional annual rank on the J9 grid (the E1/E5/E8/E10 shape), not a rare event, so it clears the
  50-event floor by construction and avoids the I6 density trap.
- progress (2026-11-28, picked + inputs verified on disk, signal side only): confirmed on disk (C-012, no return
  joined, no fish.score, no PREREG signed, holdout mtime unchanged 2026-11-05 21:42). The three account lines live in
  dfp_cia_aberta_BPA_{con,ind}_{year}.csv inside deep-research/raw/dfp/dfp_cia_aberta_{year}.zip, the annual DFP base
  the E8 and E10 pipelines read. The 2024 consolidated file holds 938 Ativo Total, 904 Imobilizado, 904 Intangivel
  (a dense cross-section, far above the 50-floor). The bank/insurer layout reuses 1.02.03/1.02.04 for financial assets
  (20 and 14 rows); the E10 layout guard already handles it. E7 is otherwise untouched: no e7/ dir, no PREREG-E7, no
  E7 ledger row. Decision D-107.
- progress (2026-11-28, distinctness check PASS + event-set characterized, signal side only): ran the mandatory D-099
  distinctness check and the event-set step. Wrote e7/characterize_events.py (mirrors e10's validated machinery, BPA
  member, codes 1/1.02.03/1.02.04, layout guard) and e7/EVENT-SET.md (output e7/event_set.json). No return joined, no
  fish.score, no PREREG signed, holdout mtime unchanged (2026-11-05 21:42), 0 E7 ledger rows. Decision D-108.
  Distinctness (D-099) PASS, cleaner than D-107 assumed: the implemented E1 scores the cash-flow accrual
  (ni_ttm − cfo_ttm)/avg_assets, NOT the balance-sheet Sloan form, so its numerator never reads the fixed-asset lines
  1.02.03/1.02.04 (e1/build_e1.py:145, BUILD-E1 §B item 8). E7 invest vs E1 acc_avg: Pearson 0.106, Spearman 0.065
  (n 1,825) — near-orthogonal; not an E1 re-measurement (that was E2, dropped D-099). Event set: 1,862 of 1,879 J9
  events computable, 216 companies, 177-199 per date, floor-50 cleared 3.5x, unique (lr, e) key (LESSON 13 safe).
  LESSON 16 does NOT bite (t and t-1 from the same filing's ÚLTIMO/PENÚLTIMO, the E10-delta precedent; a first-year
  filer with no prior comparative drops cleanly, root 02421421). Layout guard mandatory (a bank relabels the codes as
  financial assets, 0 J9 drops). Winsorize mandatory (positive-skewed, p99 0.69, max 2.27, 0 tiny denominators — real
  acquisition events). Within-company 45% between (a genuine flow, less trait-like than E10). Verdict at the gate:
  PROCEED. Hand-reconcile (C-012): root 91333666 2024-05-16 invest 0.0179 matches event_set.json.
- progress (2026-11-28, PREREG SIGNED): wrote and froze PREREG-E7-investment-anomaly.md (sha256 590f5e28...e94c,
  snapshot prereg_snapshots/590f5e28...e94c.md per LESSON 19, signature signed_at_utc 2026-11-28T09:14:08Z), signed
  before any join of the signal with a return. Verified first (C-012/C-050): 0 E7 ledger rows — the one "e7" substring
  match is inside the E5-primary PREREG hash c48e7f25, not an E7 row; the locked holdout mtime is unchanged
  (2026-11-05 21:42:55) and was not read; shasum -a 256 reproduces the recorded E10 hash (method confirmed) and the
  snapshot is byte-identical. It pins the 9 e7/EVENT-SET.md items on the E10 / E1 / E5 template. Two pre-join design
  choices, each the evidence-protecting option, logged D-109: (1) TOTAL returns in the search, not the EVENT-SET item-7
  price-only — at the 12-month horizon price-only is a large asymmetric bias (LESSON 6) and the direct analogs
  X1/E1/E5/E10 all used total returns (mirrors D-051, D-058); (2) DROP the 2023-12-08 near-duplicate date (both select
  the identical FY2022 cross-section, event_set.json confirms min -0.447537 / max 2.270033 at both), leaving 9
  effective dates, the E1/E5/E10 precedent (all-10-dates is report-only). The mandatory winsorize is pinned (rate
  winsorized at 1/99%), but it is near-inert for the rank verdict (it enters only through ties at the two caps), so the
  raw-rate rho is report-only; the within-company split + circular-shift placebo are mandatory and pre-registered
  (E7 is 45% between-company, so the within split carries real content, unlike E10). Bar is PREREG-E1/E5/E10/E14/J9
  verbatim (p_block<0.01, rho>0, same sign each year, holds without top company, >=50 events); FM report-only. No
  fish.score, no return join, holdout untouched, no frozen PREREG / SURVIVORS / ledger row / prior DECISIONS entry
  edited.
- progress (2026-11-28, BUILD-E7 written): wrote e7/BUILD-E7.md, the construction-decisions doc, dated before any
  code and before any join of the signal with a return (LESSON 21), the e10/BUILD-E10.md analog. It pins every
  construction rule under the frozen PREREG-E7 (sha256 590f5e28...e94c): the exact invest arithmetic and point-in-time
  selection reused from e7/characterize_events.py (root, read, pick, to_float, load_store, panel_e7), the layout guard
  and its counter (0 J9 drops), the pooled winsorize over the scored panel (p1/p99 recomputed per panel so no search
  percentile leaks into the holdout; the raw rate is report-only, the one place E7 inverts E5), NO minimum-base floor
  (0 tiny denominators, the E10 debt floor has no analog), the (root,date) key uniqueness assertion (LESSON 13), the
  2023-12-08 drop (199 computable rows), the report-only GAP / leave-one-out / sector / asset-growth reads, the
  within-company demean and circular-shift placebo on -invest_winsorized, and every missing-input counter (17
  non-computable: 14 lagged-asset, 3 no-DFP). The capex companion stays report-only, dropped if its DFC match fails a
  hand-reconcile (C-068/C-069). Verified first (C-012/C-050): 0 E7 ledger rows (controls ,E10- / ,E1- each 1 over 155
  tries), holdout mtime unchanged 2026-11-05 21:42:55. No fish.score, no return join, no frozen artifact edited.
  Decision D-113.
- progress (2026-11-29, panel built + verified): wrote e7/build_e7.py (BUILD-E7 section J step 1, the
  e10/build_e10.py analog) and ran it. It joins the J9 12-month total excess return (ret_total - bova) but calls NO
  fish.score and reads NO holdout. Output e7/events_e7.csv (one row per J9 event, drop_reason on the 216 non-scored)
  and e7/build_e7_counts.json. Verified (C-012): the panel reconciles with event_set.json bit for bit. 1,879 events =
  17 non-computable (14 lagged Ativo Total missing or <= 0, 3 no DFP delivered <= E; events_no_cnpj 0, individual 0,
  bank/insurer layout 0) + 199 on the dropped 2023-12-08 near-duplicate date + 0 no-return + 1,663 scored over 214
  companies. The 9 effective dates carry 198/193/188/184/185/177/182/177/179 scored names (thinnest 177, about 3.5x the
  50-floor), matching per_date_counts_primary exactly. The pooled winsorize over the scored panel caps at p1 -0.18452
  and p99 0.66621 (near the event-set 0.692849 of the 10-date panel), 13 rows clipped low and 17 high, near-inert for
  the rank (signal == -invest_w on every scored row). Max invest 2.270033 (root 05197443, 2023-11-30) clips to 0.66621,
  mid rows untouched. Hand-check root 91333666 2024-05-16: ativo_tm1 58,155,000 / fixed_t 15,474,000 / fixed_tm1
  14,432,000 / invest 0.0179, equal to event_set.json. Every scored (lr, e) key unique (fish.block_p will not raise,
  LESSON 13), no orphan invest row. Verified first (C-050): 0 E7 ledger rows (anchor ,E7-, positive controls ,E10- and
  ,E1- each 1), holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55. Decision D-114. No fish.score
  ran, no return join under a changed spec, no frozen PREREG / SURVIVORS / ledger row / holdout touched.
- progress (2026-11-30, scored once): wrote e7/score_e7.py and ran it (outputs e7/results_e7.json, e7/RESULTS-E7.md),
  the one fish.score call (E7-primary, family E7, returns total, n_perm 2000, seed 11) over the 1,663 scored rows of
  e7/events_e7.csv. VERDICT FAIL (BUILD-E7 item 16), pending the mandatory fresh-context audit. rho 0.0042 (<= 0.02)
  and company-block p 0.4508 (>= 0.05) both trip the FAIL rule; years_same_sign False, rho_without_top -0.0038 (top
  00242184), stratified block p 0.2129, FM report-only 0.0038 / p 0.4816, 1663 events / 214 companies / 9 dates. The
  investment anomaly does not reproduce; no survivor. The report-only reads agree (no edge, mostly wrong sign): quintile
  GAP -13.53 pp (low-invest firms did WORSE, opposite the anomaly), within rho_within 0.0701 sits below the
  circular-shift placebo max |rho| 0.0863 (no within-company timing signal), asset-growth companion (item 30) rho
  -0.0529 wrong-sign. The capex/depreciation companion (item 31) is DROPPED (no reliable DFC free-text line, C-068/C-069;
  the PREREG "Report only" allows it). Matches the modest prior: the power MDE is ~0.15-0.20 on the 12-month grid vs the
  observed 0.0042 (LESSON 23), and six prior cross-sectional traits produced no tradeable rank. Decision D-115. Verified
  (C-050): exactly one new E7 ledger row (anchor ,E7-, logged 2026-11-30T00:15:05; positive controls ,E10- and ,E1- each
  1), holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55 before and after. No re-run (rule 7), no
  holdout opened (hard constraint 1), no fish.py or frozen artifact edited; the one ledger row is an append by
  fish.score, not an edit.
- progress (2026-11-30, mandatory audit done, round 1): pinned the 10 audited files by sha256 (audit-e7/r1/SHAS.txt,
  all intact; PREREG-E7 + snapshot both 590f5e28...e94c), wrote audit-e7/r1/THREAT-MODEL.md, ran four fresh-context
  auditors on the canonical axes read verbatim (correctness from audit-convergence + quant-harness axes/ look-ahead,
  stats-validity, blind-replication) and a false-positive evaluator, each barred from the locked holdout and from
  fish.score / score_e7.py. Recorded `audit-ledger record keranos-e7-investment 1 --real 1 --latent 0 --fp 0
  --budget 3` (rounds=1 state=CONTINUE). correctness / stats / look-ahead ZERO, each reproduced the FAIL bit for bit
  (rho 0.0042, p 0.4508; null well-centred mean -0.00206 and variable-n conservative; no leave-one-company/sector
  removal crosses the bar, LOO max rho 0.0192; GAP block-bootstrap 95% CI [-24.17,-1.27] pp fully negative; within
  rho 0.0701 inside the placebo band 0.0863). One REAL finding (blind, MEDIUM, verdict-preserving, FP-confirmed REAL
  and not verdict-affecting): the shared primitive locks the con/ind basis ONCE per company instead of per-filing
  (e7/characterize_events.py:229), misvaluing 3 J9 companies (the top company 00242184 uses stale FY2022-con invest
  0.3215 vs point-in-time-correct FY2023-ind 0.0876) and falsifying the pre-registered '0 individual-basis rows' count
  (should be 9); it INFLATED the edge (spec-correct rho 0.0014, p 0.4713), so fixing it makes the FAIL more robust. Not
  re-run, no frozen file edited (rule 7, LESSON 21), holdout untouched (mtime 2026-11-05 21:42:55). Audit closed at
  round 1 (two clean rounds unreachable for a frozen FAIL; operator's call to extend, C-097). Decision D-116. Folded
  into e7/RESULTS-E7.md + the research/INDEX.md E7 row. Queued T-031 (shared-primitive fix + prior-test re-check).
- next: none. T-025 (E7) is done — FAIL / no survivor / near-zero rank, audit-confirmed round 1, recorded in INDEX.
  The one-thesis slot is free. Next ready agent task: T-031 (shared basis-primitive fix + prior-test re-check, method
  work, not a thesis), then the P-001 idea queue when no scored task is ready. Do NOT start a new P-001 thesis in the
  same run that closes E7.

### T-031 Fix the shared point-in-time basis primitive (per-filing, not per-company) and re-check the prior tests
- status: done (2026-12-01) | owner: agent | holdout: n/a (search-side re-check only; no holdout opened)
- source: E7 audit round 1 finding (D-116, blind-replication axis, FP-confirmed REAL). METHOD work, not a new thesis,
  so it does NOT fill the one-thesis slot (the E8-forward precedent).
- defect: the shared basis selection locks 'consolidated else individual' ONCE per company
  (`basis = "con" if store.get((cnpj,"con")) else "ind"`, then base_ref among that one basis), whereas every
  E-family PREREG pins a PER-FILING choice ('the latest annual DFP delivered on or before E, consolidated else
  individual'). A company whose latest filing is individual-only gets a stale consolidated base or is dropped. In
  production code at x1/build_fundamentals.py:122, e5/characterize_events.py:216, e7/characterize_events.py:229,
  e8/characterize_events.py:254, e10/characterize_events.py:224 (grep-confirmed 2026-11-30; verify E1 and any other
  load_store user too). In E7 it hit 3 J9 companies and INFLATED the apparent edge (rho 0.0042 -> 0.0014 corrected),
  verdict-safe there.
- scope: (1) fix the per-filing basis selection in the shared primitive going FORWARD (a correctness fix, not a result
  re-tune); (2) re-check each prior test's SEARCH side under the corrected basis and report whether it moves any
  verdict. Frozen test files stay the pinned record; the re-check runs in a fresh scratch copy, never edits a frozen
  artifact, never calls fish.score to mint a row, never opens a holdout.
- HARD STOP: E8 is the arc's only search+holdout PASS and its one-shot 2021-2022 holdout is already SPENT (cannot be
  re-run). So the E8 re-check is search-side only; if the corrected basis materially changes E8's search standing, set
  owner: operator with the exact finding and STOP (money-relevant, AGENTS rule 10 hard stop). Do not act on it.
- progress (2026-11-30): wrote the corrected per-filing basis primitive BASE/lib/pit_basis.py
  (`pick_base_filing(store, cnpj, e_iso) -> (basis, base_ref, rows)`) and the unit check BASE/lib/test_pit_basis.py
  (6 checks, all PASS on system python3, stdlib only, no venv/no data). It picks the latest annual DFP reference year
  delivered on or before E across BOTH bases, then consolidated else individual for THAT reference year — the PREREG
  wording. The load-bearing check test_individual_only_latest reproduces the D-116 case (company 00242184): the
  corrected primitive returns the point-in-time-correct FY2023 individual filing, while the asserted-in-test per-company
  lock would have used the stale FY2022 consolidated base. Confirmed first (C-012) that e7/e8/e10 share the identical
  selection block and the `{receb, rows}` slot shape and x1 factors the same lock into basis_of(), so the one pure
  function is a genuine drop-in across all four (the row-tuple shape stays opaque to it: x1 5-tuple, E-family 6-tuple).
  The frozen per-test characterize_events.py / build_fundamentals.py copies were NOT edited (they are the pinned record
  of what each test scored). No fish.score ran, no return joined, no ledger row, no holdout opened. Decision D-117.
- progress (2026-11-30, E8 re-check done): wrote BASE/e8/t031-recheck/recheck_e8_basis.py (scratch) and re-ran the E8
  SEARCH side only under the corrected basis. It feeds pick_base_filing's chosen filing to the FROZEN panel_e8 via a
  one-filing mini-store, so every downstream step (pick, coverage, layout guard, delta) is frozen code; the primary
  stats reproduce fish.score inline (fish.score NEVER called). Three sanity ties hold first (C-012): the LOCK rebuild
  reproduces the frozen events_e8.csv scored set bit for bit (1624 rows, identical keys, max |signal diff| 0.0) and the
  frozen results_e8.json fish_score (rho 0.2446, p_block 0.0005, same True, rho_wo_top 0.2336). The corrected basis
  changes 10 events over 3 companies: 2 events of 43776517 the lock wrongly dropped as "no-dfp" (locked to con while no
  consolidated was delivered <= E, individual was) are recovered as scored, and 7 scored events of 00242184/03847461
  re-point con->ind to the point-in-time-correct later base_ref. Verdict-safe: E8 goes events 1624->1626, rho
  0.2446->0.2453, company-block p 0.0005 (unchanged), same-sign True, rho_wo_top 0.2336->0.2342, PASS->PASS. NOT a
  material change, so the HARD STOP did NOT fire and nothing escalates -- the E8 edge STRENGTHENS slightly, the opposite
  of E7 where the same lock INFLATED a near-zero edge (0.0042->0.0014); the E8 PASS does not rest on the basis defect.
  No fish.score, no ledger row, no return joined for a scored run, no holdout opened (b2/px_acn_holdout.parquet
  untouched), no frozen e8 artifact edited. Decision D-118. Files: e8/t031-recheck/{recheck_e8_basis.py,
  RECHECK-E8-basis.json, RECHECK-E8-basis.md}.
- progress (2026-11-30, X1 re-check done): wrote BASE/x1/t031-recheck/recheck_x1_basis.py (scratch) and re-ran the X1
  SEARCH side under the corrected basis. It rebuilds the WHOLE X1 pipeline (fundamentals -> 7 red flags -> GAP +
  company-block p + item-23 verdict); the corrected basis is picked from a DFP-only VIEW of the store (X1's store holds
  BOTH DFP and ITR, unlike the DFP-only E-family store, so an unfiltered store would pick a quarterly ITR year as the
  annual base), then fed to the frozen build_fundamentals.panel through a one-basis mini-store, so every downstream step
  incl. the basis-sensitive flags F2/F3/F4/F7 is frozen code. fish.score reproduced inline (NEVER called). Three sanity
  ties hold bit for bit first (C-012): LOCK fundamentals == frozen x1/fundamentals.csv (1879 rows, 0 field diffs), LOCK
  flags == frozen x1/flags.csv (0 diffs), LOCK score == frozen results_x1.json (rho 0.1479, p_block 0.0005, GAP
  +4.987pp, min_share 0.3352, INCONCLUSIVE). RESULT verdict-safe: the corrected basis flips 10 events over 3 companies
  con->ind (00242184 the E7 top name, 4 events; 03847461, 3; 43776517, 3 early events the lock dropped as "no DFP
  delivered <= E" while individual was delivered, all recovered -- the E8 recovery class) and 11 events change a
  flag/n_flags (8 of them via the F2/F7 per-date quintile boundary shifting, not a basis change on that event). X1 goes
  rho 0.1479->0.1465, GAP +4.987->+4.896pp, p_block 0.0005 (unchanged), gap_year all still > 0, min_share 0.3352
  (unchanged), INCONCLUSIVE -> INCONCLUSIVE. The correction DEFLATES the edge slightly (the E7 direction, where the lock
  inflated it), and X1's INCONCLUSIVE rests on min_share 0.335 < the 0.50 PASS floor (structural, the F1+F2+F7 per-date
  quintiles), which the correction does not move. X1 is not a search+holdout PASS, so no E8 money hard stop and no
  FAIL/boundary flip, so nothing escalates. No fish.score, no ledger row (X1-primary stays 1), no holdout opened
  (b2/px_acn_holdout.parquet mtime 2026-11-05 unchanged), no frozen x1 artifact edited (mtimes stay 2026-11-15).
  Decision D-119. Files: x1/t031-recheck/{recheck_x1_basis.py, RECHECK-X1-basis.json, RECHECK-X1-basis.md}.
- progress (2026-11-30, E1 re-check done): wrote BASE/e1/t031-recheck/recheck_e1_basis.py (scratch). KEY FACT confirmed
  first (C-012): E1 does NOT run its own load_store / basis lock -- its point-in-time basis is INHERITED from
  x1/fundamentals.csv (build_e1.py:17-18, characterize_events.py:48). So the defect lives one level up in
  x1/build_fundamentals.basis_of, already corrected by the X1 re-check (D-119) into fundamentals_corrected.csv. The E1
  re-check is a clean swap: LOCK rebuilds the accruals scored panel from frozen x1/fundamentals.csv, CORRECTED from
  fundamentals_corrected.csv; build_e1.main is replicated verbatim (can't call it, it writes the frozen events_e1.csv),
  item-14 bar + fish.score math reproduced inline (fish.score NEVER called). Four sanity ties hold bit for bit (C-012):
  (1) LOCK rebuild == frozen events_e1.csv scored set (1633 rows, keys equal, max |signal|/|excess| diff 0.0); (2) LOCK
  rebuild from fundamentals_lock.csv == same set; (3) frozen x1/fundamentals.csv == fundamentals_lock.csv byte-identical
  (bridge, re-verified independently); (4) LOCK stats == frozen results_e1.json fish_score (rho -0.1081, p_block 0.987,
  same_sign False, rho_wo_top -0.0944, top 01599101, companies 215, events 1633). RESULT verdict-safe: the corrected
  basis changes the same 10 events / 3 companies the X1 re-check found (00242184, 03847461, 43776517). E1 goes events
  1633->1637 (4 recovered; one 43776517 recovery lands on the DROP_DATE and stays unscored), rho -0.1081->-0.1067,
  p_block 0.987->0.9855 (still ~1), same_sign False, rho_wo_top -0.0944->-0.093, FAIL->FAIL. E1 FAILS decisively both
  ways (wrong sign + p near 1; both FAIL legs rho<=0.02 and p>=0.05 fire); the correction deflates the edge toward zero
  (the E7/X1 direction, lock inflated it). E1 is not a search+holdout PASS, so no E8 money hard stop, no FAIL/boundary
  flip, nothing escalates. No fish.score, no ledger row (E1 rows stay 1), no holdout opened (b2/px_acn_holdout.parquet
  mtime 2026-11-05 unchanged), no frozen e1 artifact edited (mtimes stay 2026-11-20). Decision D-120. Files:
  e1/t031-recheck/{recheck_e1_basis.py, RECHECK-E1-basis.json, RECHECK-E1-basis.md}.
- progress (2026-11-30, E5 re-check done): wrote BASE/e5/t031-recheck/recheck_e5_basis.py (scratch, the E8
  template) and re-ran the E5 SEARCH side only under the corrected basis. Confirmed first (C-012): E5 runs its OWN
  load_store + per-company lock in characterize_events.panel_e5:216 (unlike E1, which inherits from x1/fundamentals.csv),
  and the E5 store is DFP-only, so pick_base_filing is a direct fit with no DFP-only view step. The build loop
  replicates build_e5.main (signal = -divergence); the item-14 bar + fish.score math are reproduced inline (fish.score
  NEVER called). Three sanity ties hold bit for bit (C-012): the LOCK rebuild reproduces the frozen events_e5.csv scored
  set (1654 rows, identical keys, max |signal diff| 0.0) and the frozen results_e5.json fish_score (rho -0.0302, p_block
  0.8166, same_sign True, rho_wo_top -0.0231, top 12528708). The corrected basis changes the SAME 10 events over 3
  companies the X1 (D-119) and E1 (D-120) re-checks found: 00242184 4 scored events con->ind (base_ref 2022->2023,
  signal 1.0490->0.0590, stale FY2022 consolidated -> point-in-time-correct FY2023 individual), 03847461 3 events
  con->ind that stay non-computable both ways, 43776517 3 early events the lock dropped as "no DFP delivered <= E"
  recovered on the FY2022 individual DFP (2 newly scored, 1 on DROP_DATE 2023-12-08 stays unscored). Verdict-safe: E5
  goes events 1654->1656, rho -0.0302->-0.0267, p_block 0.8166->0.7891, same_sign True, rho_wo_top -0.0231->-0.0196,
  FAIL->FAIL. E5 FAILS decisively both ways (wrong sign + p near 1); the correction deflates the edge toward zero (the
  E7/X1/E1 direction, the lock inflated the apparent magnitude). NOT a material change, NOT a verdict/boundary flip, so
  the HARD STOP did not fire and nothing escalates. E5 is not a search+holdout PASS, no money hard stop. No fish.score,
  no ledger row (E5 rows stay 1), no return joined for a scored run, no holdout opened (b2/px_acn_holdout.parquet mtime
  2026-11-05 unchanged), no frozen e5 artifact edited (mtimes stay 2026-11-21). Decision D-121. Files:
  e5/t031-recheck/{recheck_e5_basis.py, RECHECK-E5-basis.json, RECHECK-E5-basis.md}.
- progress (2026-12-01, E10 re-check done): wrote BASE/e10/t031-recheck/recheck_e10_basis.py (scratch, the E5/E8
  template) and re-ran the E10 SEARCH side only under the corrected basis. Confirmed first (C-012): E10 runs its OWN
  load_store + per-company lock in characterize_events.panel_e10:224 (like E5 and E8), and the E10 store is DFP-only,
  so pick_base_filing is a direct fit with no DFP-only view step. The build loop replicates build_e10.main (R$ 10 mi
  debt floor + the drop precedence, signal = -share); item-15 bar + fish.score math reproduced inline (fish.score NEVER
  called). Three sanity ties hold bit for bit (C-012): the LOCK rebuild reproduces the frozen events_e10.csv scored set
  (1592 rows, identical keys, max |signal diff| 0.0) and the frozen results_e10.json fish_score (rho 0.0848, p_block
  0.0265, same_sign False, rho_wo_top 0.0721, top 38456921, 203 companies). The corrected basis changes the SAME 10
  events over 3 companies the X1 (D-119), E1 (D-120) and E5 (D-121) re-checks found: 00242184 4 scored events con->ind
  (base_ref 2022->2023, share 0.0288->0.1263), 03847461 3 events con->ind that stay non-computable both ways (total
  loans+debentures <= 0), 43776517 3 early events the lock dropped as "no DFP delivered <= E" recovered on the FY2022
  individual DFP (2 newly scored, 1 on DROP_DATE 2023-12-08 stays unscored). Verdict-safe: E10 goes events 1592->1594,
  rho 0.0848->0.0885, p_block 0.0265->0.0215, same_sign False, rho_wo_top 0.0721->0.0759, INCONCLUSIVE->INCONCLUSIVE.
  The correction STRENGTHENS the edge slightly (the E8 direction), but p_block 0.0215 is still above the 0.01 PASS bar
  AND years_same_sign stays False, so E10 cannot become a PASS no matter how far p_block moves; it is also far from the
  FAIL legs. NOT a verdict/boundary flip, so the HARD STOP did not fire and nothing escalates. E10 is not a
  search+holdout PASS, no money hard stop. No fish.score, no ledger row (E10 rows stay 1), no return joined for a scored
  run, no holdout opened (b2/px_acn_holdout.parquet mtime 2026-11-05 unchanged), no frozen e10 artifact edited (mtimes
  stay 2026-11-22/23). Decision D-122. Files: e10/t031-recheck/{recheck_e10_basis.py, RECHECK-E10-basis.json,
  RECHECK-E10-basis.md}.
- next: none. T-031 is DONE. All five basis-lock users re-checked under the corrected per-filing primitive (lib/pit_basis.py,
  D-117): E8 (D-118), X1 (D-119), E1 (D-120), E5 (D-121), E10 (D-122). No prior test's verdict moves under the
  correction, so no operator escalation (AGENTS rule 10). The correction stands for all FUTURE tests via lib/pit_basis.py;
  the frozen per-test characterize_events.py / build_fundamentals.py copies remain the pinned record of what each test
  scored and were never edited. With T-031 closed and no other agent task ready, the next run picks one new idea from
  P-001 (the one-thesis slot is FREE).

### P-001 Ideas in BASE/PLAN-alt-signals.md (groups A, B, C, F and the 2026-11 signal catalog)
- status: the one-thesis slot is FREE (since 2026-12-02 when T-033 M6 was dropped at the rule-11 power gate, D-134).
  On 2026-12-04 the operator approved Option B (D-135, queued as T-034) and the anonymized CVM text-extraction track
  (D-136, rule 12, queued as T-035). Do NOT start a new slow 12-month thesis before T-034 completes the 2015-2020
  search-grid rebuild; after T-034/T-035, top candidates for the thesis slot are T-029 (combined avoidance book) and
  the first rule-12 anonymized CVM text signal (`I1-text`, `I10-text`, or `E11-text`).
  HISTORY: T-033 (M6 fund short book, picked 2026-12-02, D-129) was DROPPED 2026-12-02 at the rule-11 power gate
  (D-134). T-032 (J6 provisions/contingencies change, picked 2026-12-01, D-123; E11 risco sacado was eliminated on data
  first — a notes disclosure, not a reliable structured DFP line) was DROPPED 2026-12-01 at the rule-11 power re-gate
  (D-128). Before that it was FREE after T-025 E7 investment anomaly closed 2026-11-30, D-116: FAIL / no survivor,
  audit-confirmed round 1; T-031 shared-primitive fix is method work, not a thesis. It was last FILLED by T-025 (picked
  2026-11-28, D-107), and before that FREE after
  T-024 B1b within-company insider-buying flow closed 2026-11-28, D-106: FAIL / no survivor, audit-confirmed round 1. The prior slot freed when E2 (T-023, picked 2026-11-27 D-098) was dropped at
  the event-set gate on 2026-11-27 (D-099): E2
  equals E1 (a FAIL) re-measured, so scoring it is rule-7 tuning. When no scored agent task is ready, the next run picks ONE new
  idea from here, adds it as a new T-NNN, VERIFIES its inputs against the nearest prior test's code (the D-099 lesson:
  read the code, not the catalog prose, before claiming distinctness), signs its pre-registration before any data join,
  and searches it through fish.score. Never two new theses in active flight at once; the E8 forward run (a future
  owner-agent step after the COTAHIST download) is not a new thesis, so it does not count against the slot.
  Exhausted so far: A1, A2, B1, B2, J9, X1, X2 (traits, all FAIL/INCONCLUSIVE); F1, F2 (FII); E1, E5, E7, E10 (traits, FAIL/boundary);
  E14, I1, I12, I10, D3, B1b (events/flows, done, FAIL/INCONCLUSIVE); E13, I6, I7, I11, J6, M6 (dropped); E2 (dropped D-099 — the SAME
  cash-flow Hribar-Collins accrual as E1, which already FAILED wrong-sign; do NOT re-pick E2 or any annual-vs-TTM
  re-measurement of an accrual); E8 (T-022, solvency rank — the first search+holdout PASS of the program, audit-confirmed
  REAL, but a non-tradeable between-company rank, LESSON 10; forward frozen, parked on operator).
  In flight: NONE (slot FREE; T-034 and T-035 are method/infra tasks and do not fill the slot).
  CONTAMINATED, do NOT pick as a fresh pre-registration (signal already joined with returns, report-only inside the J9 test
  2026-11-10, so rule 1 / hard constraint 2 forbids a clean prereg): K1 (-new PGFN registrations, 3 files / assets, J9-K1 row
  p_block ~0.046-0.068) and J10 (-new FGTS + social-security registrations / assets, J9-J10 row p_block ~0.15). The whole
  on-disk PGFN family is used up for a clean prereg.
  Deferred on data (D-123) -> now targeted by T-035: E11 (supplier finance / risco sacado, catalog rank 7), plus
  text-resolved versions of `I1` (AGDEB waiver/distress) and `I10` (Fato Relevante polarity). | owner: agent
- next: when no other task is ready AND no new thesis is in flight, pick the idea with the clearest economic mechanism
  and the cheapest clean data, add it here as a new T-NNN task, write and sign its pre-registration before any data
  join, then search it through fish.score(). Never two new theses in flight at once. Log the choice in DECISIONS-LOG.md.

## Done (latest first)

- 2026-11-11 Rate timing (Selic, Focus, market curve -> CDI vs Ibovespa vs S&P): no rule helps new money.
  DR/bench/RESULTS-TIMING.md.
- 2026-11-11 FX predictability (Focus, real exchange rate, carry): forecasts no better than "no change".
  DR/bench/FX-RESULTS.md.
- 2026-11-11 Aporte plan backtests and Monte Carlo: DR/bench/RESULTS-APORTE-SIM.md, DR/bench/MONTECARLO.md.
