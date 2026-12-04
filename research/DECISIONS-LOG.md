# Decisions log

Every decision that the protocol used to leave to the operator is recorded here: who decided, the rule, the reason.
Since 2026-11-11 the operator delegates these decisions to the agents ("sempre siga suas proprias recomendacoes").
The operator can override any entry; an override is a new entry that cites the old one.

## 2026-11-11

- D-000 (operator) Delegation: agents follow their own recommendation on thesis decisions and log them here. Hard
  stops stay with the operator: spending money or buying data, downloading B3 COTAHIST, any public write.
- D-001 (agent, by delegation) T-002 X2 replacement holdout: DROPPED. The corrected search moved the pre-registered
  primary to block p 0.0115, above the 0.01 bar. Running the one-shot holdout on a non-survivor would be tuning
  after a failed search (rule 7). The 2026 forward test (T-005) is the remaining clean evidence.

## 2026-11-12

- D-002 (agent, by delegation) T-003 write-up, LESSONS class: the X2 restatement-date bug (FIXES-r1 finding X-D) is
  recorded as a new lesson (LESSONS 20, keyed to rule 2), not folded into LESSON 17. Reason: LESSON 17 is a
  single-version open-data file where the first delivery date is lost. The CVM ITR index keeps every version, so the
  first delivery date is recoverable, and timing entry by a later restatement is a look-ahead. The inclusion of the
  restated filings moves the verdict (block p 0.0115 kept vs 0.0035 dropped), so the class earns its own entry. This is
  a documentation choice. It touches no frozen PREREG, no frozen SURVIVORS entry, no ledger row, and no holdout.

## 2026-11-13

- D-003 (agent, by delegation) T-004 X2 audit round 2, result and the handling of its one real finding. Round 2 is
  recorded in the audit-ledger (keranos-x2-pead): real 1, latent 0, false positive 6. Four fresh-context axes plus a
  false-positive evaluator ran against the pinned x2/ code (the four shas verified intact first). Correctness ZERO,
  look-ahead ZERO, statistics 4 candidates (all false positive), blind replication 2 candidates (1 real). Files:
  audit-x2/r2/PAIRS.md, audit-x2/r2/{correctness,lookahead,stats,blind}/FINDINGS.md, audit-x2/r2/fp/EVAL.md.
  The one real finding (blind replication F1): the `|surprise| > 0.5` filter (drops 7 in-sample quartile-tail events)
  and the assets-ratio guard (x20; 0 drops in sample) were added during the round-1 correction (FIXES-r1, finding
  X-N), after the search result was seen. Neither is in the frozen DESIGN. RESULTS-X2-search.md calls the 0.0115 run
  "the pre-registered primary", which overstates: the primary rests within the width of a post-freeze filter, and the
  7 dropped events are quartile tails next to a knife-edge 0.0115 (bar 0.01).
  Decision, by the rule "protect the evidence":
  1. Do NOT re-run the search with the filter removed and adopt whichever p reads better. That is tuning after a
     result (rule 7). The DESIGN-literal p stays unquantified on purpose.
  2. Treat the finding as a documentation correction (the next step): fix the "pre-registered primary" wording in
     RESULTS-X2-search.md, state that the X-N filters are post-freeze and absent from DESIGN and that the verdict
     sits within their width, and add a LESSON for the class (a filter added to a search test after its result is a
     spec change after the freeze; rule 1 and rule 7).
  3. The finding reinforces, it does not change, the FAIL / no-survivor / company-trait verdict (X-A stands). It makes
     no survivor, no trade, and no holdout need.
  4. The audit cannot reach two consecutive clean rounds within its budget of 3 (rounds 1 and 2 are both non-clean).
     After the documentation fix the audit's substantive work is done. Recommendation: close the audit at round 2 with
     this residual on record, not spend round 3 re-auditing unchanged code (a clean round 3 still gives a streak of 1,
     not the 2 that CONVERGED needs). A budget extension stays the operator's call (C-097).
  No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. The audit-ledger record is the
  audit-convergence round counter, not a search ledger.

- D-004 (agent, by delegation) T-005 X2 forward spec: wrote and froze `BASE/x2/FORWARD-X2.md` (sha256 f709b372,
  signature `x2/FORWARD-X2.md.signature`, signed before any 2026 benchmark join). Three design choices, by the rule
  "protect the evidence":
  1. What the forward test is. X2 is already FAIL / no survivor / company trait (D-001..D-003). The spec is a forward
     READ of the frozen DESIGN (sha256 e6e8fa64) on out-of-sample 2026 data, not a money gate. It cannot promote X2 to
     a trade (no frozen survivor, holdout dropped). Its only job is to add or remove confidence in the X-A
     company-trait reading (between-company Spearman 0.44, within -0.02). Framed that way in the spec, not as a trade
     signal.
  2. The SMAL11 2026-10-26 corporate action (the named latent issue). The SMAL11 open steps about 0.72x over the
     2026-10-23 to 2026-10-26 weekend (135.00 to 96.25) with no matching small-cap move: a corporate action on the ETF,
     read raw by x2/common.py in the benchmark leg and the SMAL11 portfolio. Left raw it reads a spurious 28% for every
     name held across it. The spec adds one benchmark-only cleaning step: multiply SMAL11 opens before the ex-date by a
     factor f, sourced from the B3/issuer corporate-action record (provisional estimate about 0.72), read from
     `x2/smal11_ca_2026.json` at run time and recorded. This is NOT the LESSON 21 class: that was an event-dropping
     filter added to the SEARCH after its result; this is a benchmark total-return correction (DESIGN rule 4, same
     shape as J9 DECISIONS 17), on the benchmark not the signal, named before the 2026 benchmark join, and mechanically
     determined (the number comes from evidence, not a free parameter). The signal rules are unchanged.
  3. Freeze now. No signal-return join happens in this step and the spec is complete and deterministic, so it is frozen
     (signed) before the join, the stronger position. The single numeric factor lives in a run-time data input, so the
     frozen spec never needs editing.
  Sample in the spec: forward seasons 2025-Q4 (F 2026-04-06), 2026-Q1 (F 2026-05-20), 2026-Q2 (F 2026-08-19, the one
  that spans 2026-10-26), 2026-Q3 (F about 2026-11-18). Prices on disk end 2026-11-04, so only windows 1 and 2 are
  scoreable today and neither crosses the SMAL11 action. The full read needs COTAHIST extended past each F_next
  (operator download), earliest about 2026-11-18 for window 3 and about 2027-04 for window 4.
  No frozen DESIGN, SURVIVORS S3 entry, e6cd882b snapshot, ledger row, or holdout was touched.

- D-005 (agent, by delegation) T-005 X2 forward read, windows 1-2 result and its reading. Built x2/forward_x2.py
  (reuses x2/common.py verbatim, the frozen DESIGN e6e8fa64 and the frozen FORWARD-X2 spec f709b372) and scored the two
  out-of-sample 2026 seasons (2025-Q4 F 2026-04-06, 2026-Q1 F 2026-05-20). One new ledger row X2-fwd-2026-w1w2 (180
  events, 98 companies). Files: x2/forward_x2.py, x2/results_forward_x2.json, x2/FORWARD-X2-RESULTS.md.
  Result: pooled Spearman -0.0861 (block p 0.8626), per window -0.0742 and -0.1140, both negative. The direct X-A test,
  the between-company Spearman, is -0.0006 over 82 companies (the search read 0.44). The top-quartile long leg
  (R$ 76,396 per 100k) finished below the full universe (78,729) and below SMAL11 (84,109).
  Reading, by the rule "protect the evidence":
  1. Record the windows-1-2 read as it ran. Do NOT change the spec, the windows, or the benchmark handling after
     seeing the result (rule 7; the LESSON 21 class). x2/smal11_ca_2026.json stays absent and no factor is applied,
     because both windows end before the 2026-10-26 ex-date and a uniform pre-ex factor cancels in the open/open ratio.
  2. The search between-company Spearman of 0.44 does not reproduce out of sample (forward -0.0006). This lowers
     confidence in X-A. Two seasons is small and the Fama-MacBeth is undefined, so it is not a standalone refutation
     (spec Limit 1), but it is the opposite of the "supports X-A" condition the spec named.
  3. No trade, no survivor, no holdout. X2 stays FAIL / no survivor, unchanged by this read.
  4. Windows 3-4 need the operator: COTAHIST extended past each F_next (B3 download, a hard stop), SMAL11 re-parsed into
     px_etf.parquet over the same extension, and the SMAL11 2026-10-26 corporate-action record for
     x2/smal11_ca_2026.json. T-005 is set owner: operator, blocked, with the exact ask. The agent-doable part
     (windows 1-2) is complete.
  No frozen DESIGN, SURVIVORS S3 entry, e6cd882b snapshot, prior ledger row, or locked holdout was touched. The run
  appended one new ledger row (allowed) and wrote two new files.

- D-006 (agent, by delegation) T-006 POSI3 dossier, and how to treat a price-file discontinuity found while scoring
  it. The POSI3 verdict itself (AVOID, p_beat 43) is a research read recorded in the thesis ledger and the dossier,
  like SYNE3, not a protocol decision. One real design choice came up and is logged here. The 2026-10-26 one-day move
  in px.parquet is market-wide, not a real session: SMAL11 -28,1%, BOVA11 -14,5%, 187 of 342 tickers down more than
  15% the same day. B3 circuit breakers make a -28% small-cap index day impossible, so this is a discontinuity or
  adjustment break in px.parquet and px_etf.parquet around 2026-10-26 (the same date SYNE3 flagged on its own price).
  Decision, by the rule "protect the evidence":
  1. Do NOT adjust the source prices to "fix" the break. Editing the price file to smooth an unexplained step is
     tuning the data; the cause is not evidenced. Report the returns as the file holds them and flag the break.
  2. The levels after the break match the COTAHIST close the operator built the universe from (POSI3 3,17 on
     2026-11-04 in both the universe and px.parquet), so the post-break prices are the real current prices. The break
     is in the path, not the endpoint. A 12-month read that both the stock and SMAL11 cross cancels most of the common
     shock, so the relative verdict (POSI3 -21,9% vs SMAL11 -13,6%) stands.
  3. Record the break once in NOTES.md as a cross-dossier methodology note, so every later dossier and the eventual
     12-month scoring (plan step 6) account for it: a window that starts or ends inside 2026-10-23..10-28 is
     contaminated and needs the raw COTAHIST re-read before it is scored.
  No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. The thesis ledger got one new appended
  row (POSI3, allowed); NOTES.md got two new bullets.

- D-007 (agent, by delegation) T-006 ALPK3 dossier (3 of 8), and the two reading choices it raised. The ALPK3
  verdict (AVOID, p_beat 45, ref R$ 3,61) is a research read recorded in the thesis ledger and the dossier, like
  SYNE3 and POSI3, not a protocol decision. The 2026-10-26 price break is already handled by D-006 (applied, not
  re-decided). Two reading choices came up, both by the rule "protect the evidence":
  1. The CFO/EV screen signal (rank 2, the main reason ALPK shortlisted) rests on an operating CFO that is gross of
     interest: Estapar classifies interest paid in financing activities, so the R$ 573,5 mi CFO TTM is before
     ~R$ 271 mi/yr of interest. I report the screen number as it stands (573,5, which matches the screen once filing
     versions are deduped) and flag in the dossier and NOTES that it overstates cash to equity. I do NOT recompute a
     "CFO after interest" number as the headline, because the structured open-data DFC for 2024-2026 is the direct
     method and carries only the five top lines (the interest split lives in the notes, not on disk). The reliable
     interest figure comes from the income statement (financial result -232,8 TTM, gross financial expense -271,0),
     which I use. Interest coverage ~1,2x.
  2. The SYNE3 minority-interest check (instructed for the SPE/real-estate names ALPK3, TRIS3, HBRE3, MTRE3) was run
     and CLEARED for ALPK: minority equity is 2,4% (2.03.09 = R$ 9,5 mi of 391,6). ALPK is not the SYNE3
     consolidation mirage; it is the POSI3 leverage class. Recorded as a cross-dossier note in NOTES.
  The read is AVOID (no durable edge; the return is a levered bet on the Selic path, which the failed rate-timing
  study says I cannot forecast), held at the top of the 41-45% no-edge band because the operating turnaround is real
  (net income -224 in 2021 to +33 TTM, revenue +14%/yr, all-BRL debt) and ALPK beat SMAL11 over 12m. No frozen
  PREREG, SURVIVORS entry, search ledger row, or holdout was touched. The thesis ledger got one new appended row
  (ALPK3, allowed); NOTES.md got one new bullet.

- D-008 (agent, by delegation) T-006 COCE5 dossier (4 of 8), and the reading choices it raised. The COCE5 verdict
  (AVOID, p_beat 45, ref R$ 27,85) is a research read recorded in the thesis ledger (DR/LEDGER.csv) and the dossier
  (DR/dossiers/COCE5.md, sha256 a77d9bfb), like SYNE3/POSI3/ALPK3, not a protocol decision. The 2026-10-26 price break
  is handled by D-006 (applied, not re-decided; endpoints outside the 10-23..10-28 band, 12m read usable). Four reading
  choices came up, all by the rule "protect the evidence":
  1. Basis. Coelce publishes INDIVIDUAL statements only (the con query returned empty; no consolidated member exists in
     the CVM open data), which is why the screen used basis=ind. I use the individual statements. This also means the
     SYNE3 minority-mirage check (instructed for the SPE/real-estate names) is N/A for COCE by construction: there is no
     2.03.09 line and no group, so there is no minority gross-up. Recorded as such, not left ambiguous.
  2. The CFO/EV screen signal and the IAS 7 check (the ALPK3 lesson). Interest paid is in OPERATING for every year
     (financing 0.0), so the CFO TTM 1,721.7 is already net of interest (~487 mi) and income tax. COCE PASSES the check
     that ALPK failed. I report the CFO as the screen does and add the real caveat one level down: capex TTM 2,234.5 >
     CFO, so free cash flow is negative (-512.8), funded by rising debt. The "cheap CFO/EV" is not cash to equity. I do
     NOT recompute a headline "CFO after capex" multiple, I state FCF = CFO - capex and let the reader see the sign flip.
  3. Dilution vs the screen flag. The share count was flat at 77.855 mi for 2021-2024 and rose to 86.302 mi (+10.8%) in
     2025 via a cash capital increase (FRE capital_social; IPE cancel 2025-04-28, re-approve 2025-07-17). The screen's
     x_dilution=False is wrong for COCE. I report the FRE-evidenced dilution over the screen field, with the mechanism
     (an Enel-sub capital increase is the minority-dilution lever), because the primary source (FRE share count) beats a
     derived flag (LESSON 18 spirit: a screen field is a claim to check, not a fact).
  4. The p_beat number. I hold it at 45, the top of the 41-45% no-edge band, tied with ALPK. For the top: a regulated
     monopoly (lower business risk than ALPK's parking), a deep book discount (0.41x vs ALPK 2.1x, a real downside
     cushion), the IAS 7 pass, better interest coverage (1.4-1.7x), and the best 12m relative return of the cluster
     (-4.4% vs SMAL11 -13.6%). Held there and not above because I have no durable edge: the return is a levered bet on
     the Selic path (the failed rate-timing study) plus an unforecastable Enel OPA outcome, and the stock is too illiquid
     for the operator to trade (R$ 0,25 mi/day). AVOID not WATCH: no dated near-term event decides the thesis.
  No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. The thesis ledger got one new appended
  row (COCE5, allowed); NOTES.md got one new bullet.

- D-009 (agent, by delegation) T-006 TRIS3 dossier (5 of 8), and the reading choices it raised. The TRIS3 verdict
  (AVOID, p_beat 48, ref R$ 4,23) is a research read recorded in the thesis ledger (DR/LEDGER.csv) and the dossier
  (DR/dossiers/TRIS3.md, sha256 d66a740e), like SYNE3/POSI3/ALPK3/COCE5, not a protocol decision. The 2026-10-26 price
  break is handled by D-006 (applied, not re-decided; the 12m endpoints 2025-11-04 and 2026-11-04 fall outside the
  10-23..10-28 band, so the 12m read is usable). Three reading choices came up, all by the rule "protect the evidence":
  1. The 12m return is adjusted for a 30% bonus issue. Trisul did a bonificacao in Dec-2025 (FRE capital_social: shares
     186,617,538 -> 242,609,641 = x1.300; capital social 866 -> 1,342 mi by capitalizing reserves, no cash). px.parquet
     keeps fatcot = 1 (no bonus or provento adjustment), so the raw -43,8% 12m price return double-counts the bonus as a
     loss and the -23,4% one-day drop on 2025-12-15 is the ex-bonus date. I report the bonus-adjusted price return
     (-27,0%, 100 shares at 7,53 become 130 at 4,23) and add the Q4-2025 cash distribution from the equity bridge (~R$ 203
     mi; R$ 100 mi "Dividendo Minimo Obrigatorio a Pagar" at YE2025 in BPP 2.01.05.02.02, paid by jun/26), giving a total
     return of roughly -13%, in line with SMAL11 (-13,6%). This is NOT the LESSON 21 class (a filter added to a search
     after the result): it is a corporate-action total-return correction on a research read, the number comes from the
     FRE share count (evidence, not a free parameter), and it mirrors the SYNE3/BLAU3 bonus/provento handling in NOTES.
     No frozen spec exists for the dossier path, so there is nothing to tune.
  2. The SYNE3 minority-interest check (instructed for the SPE/real-estate names) CLEARED for TRIS despite 93 group
     roots: minority equity (2.03.09) is R$ 6,1 mi = 0,4% of R$ 1.530,3 mi, income to minorities 4,4% of 2025 NI. A
     high group-root count does not mean the SYNE3 mirage; Trisul consolidates mostly wholly-owned SPEs, so P/VPA 0,65x
     is real. TRIS is also not the POSI3/ALPK3 leverage class (positive financial result, interest covered) nor the
     COCE5 capex trap (homebuilder, capex immaterial, FCF positive). Recorded as the first non-trap name of the wave.
  3. The p_beat number. I hold it at 48, just above the 41-45% no-edge band and the top of the wave (SYNE3 40, POSI3 43,
     ALPK3 45, COCE5 45). For above the band: the only genuinely profitable (ROE 12,4%), growing homebuilder of the wave,
     at a real 0,65x book and 5,2x earnings, with a clean balance sheet, positive FCF, shareholder returns, and a 12m
     total return in line with SMAL11 once the bonus artifact is removed. For below 50 (no durable edge): the return is a
     Selic/credit-cycle bet I cannot forecast (the rate-timing study failed), the 1S26 showed margin compression (EBIT
     79,9 vs 90,0 on revenue +26%), the current profit leans on Selic-high financial income, and the valuation is mid its
     own cyclical range (0,56x-1,01x book), not an extreme. AVOID not WATCH: no single near-term filing decides the
     thesis (the 3T26 ITR informs it, does not decide it).
  No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. The thesis ledger got one new appended
  row (TRIS3, allowed); NOTES.md got one new bullet.

## 2026-11-14 (cont.)

- D-010 (agent, by delegation) T-006 ETER3 dossier (6 of 8), and the reading choices it raised. The ETER3 verdict
  (AVOID, p_beat 41, ref R$ 2,90) is a research read recorded in the thesis ledger (DR/LEDGER.csv) and the dossier
  (DR/dossiers/ETER3.md, sha256 afd3f068), like SYNE3/POSI3/ALPK3/COCE5/TRIS3, not a protocol decision. The 2026-10-26
  price break is handled by D-006 (applied, not re-decided; 12m endpoints 2025-11-04 and 2026-11-04 outside the
  10-23..10-28 band, so the 12m read is usable). Four reading choices came up, all by the rule "protect the evidence":
  1. The CFO/EV screen signal (rank 6, why ETER shortlisted) fails BOTH inherited checks. ALPK3 (interest): the CFO TTM
     R$ 76,0 mi shows only ~R$ 1,9 mi "juros pagos" in operating (6.01.02.13) while the financial expense is R$ 23,8 mi
     (3.06.02); the rest is capitalized or in the gross financing rollover, and the accrued charge is added back
     (6.01.01.08), so CFO is gross of most interest. COCE5 (capex): after capex R$ 75,9 mi (6.02), FCF is ~R$ 0,1 mi, so
     FCF/EV is ~0%. I report CFO/EV as the screen does and state the two caveats one level down (gross of interest; FCF
     ~0 after capex), I do NOT recompute a headline "CFO after interest and capex" multiple.
  2. The EBIT-TTM restatement. The screen's EBIT 12m (38,3) uses the 2026 ITR's RESTATED H1'25 comparative (32,9); the
     originally reported H1'25 (2025 ITR) was 19,5, giving 51,7. A R$ 13,4 mi intra-year reclassification (LESSON 20
     cousin). I report BOTH ends with the source and do not pick the one that reads better; the thesis (EBIT 345,6 ->
     38-52) is unchanged either way. No frozen spec exists for the dossier path, so there is nothing to tune.
  3. The screen's x_recovery_or_liquidation=False is a miss, reported as such. Eternit mines/sells chrysotile asbestos
     (SAMA, Minacu-GO; STF ban 2017, Goias export-only), filed recuperacao judicial in 2018, and still ran Assembleias
     Gerais de Credores (labor class) in Apr/May 2024 (IPE). The cad shows FASE OPERACIONAL, so the screen's status/
     keyword flag missed the RJ overhang. I report the primary source (IPE creditor assemblies) over the derived flag
     (LESSON 18 spirit). The one CEIS "hit" on subsidiary root 02014622 is a CPF/CNPJ collision (a person's CPF
     02014622736), verified a false positive.
  4. The p_beat number. I hold it at 41, the floor of the 41-45 no-edge band, one notch above SYNE3 (40) and below
     POSI3 (43), ALPK3/COCE5 (45), TRIS3 (48). For not falling below the band: the 0,21x book discount is the deepest
     and most real of the wave (minority ~0, not the SYNE3 mirage), the balance sheet is debt-light (59% equity), it
     pays a dividend, and a value investor (Luiz Barsi ~5%) holds it — mean-reversion optionality. For the floor: it
     stacks every screen trap of the wave (CFO gross of interest + FCF ~0 + 60% USD debt + collapsing EBIT), it is the
     worst 12m relative of the wave (-31,3% price vs SMAL11 -13,6%, no bonus artifact), it is illiquid (R$ 0,41 mi/day),
     and it carries an asbestos / recuperacao-judicial tail I cannot price or forecast. AVOID not WATCH: no dated
     near-term event decides the thesis (the 3T26 ITR informs it; the asbestos/RJ overhang is of indefinite horizon).
  No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. The thesis ledger got one new appended
  row (ETER3, allowed); NOTES.md got one new bullet.

- D-011 (agent, by delegation) T-006 HBRE3 dossier (7 of 8), and the reading choices it raised. The HBRE3 verdict
  (AVOID, p_beat 38, ref R$ 1,79) is a research read recorded in the thesis ledger (DR/LEDGER.csv) and the dossier
  (DR/dossiers/HBRE3.md, sha256 316538bd), like SYNE3/POSI3/ALPK3/COCE5/TRIS3/ETER3, not a protocol decision. The
  2026-10-26 price break is handled by D-006 (applied, not re-decided; 12m endpoints 2025-11-04 and 2026-11-04 outside
  the 10-23..10-28 band). Four reading choices came up, all by the rule "protect the evidence":
  1. The dominant finding: a transformative M&A event the screen missed. Between the last filing (2026-09-30 ITR) and
     the reference date (2026-11-04), HBR Realty won the OPA de permuta of Helbor (HBOR3): on 2026-10-28 it acquired
     83.16% of Helbor paying in its own shares, issuing 90,776,347 new shares (settled 2026-11-09, source: public fato
     relevante + news). This nearly doubles HBR's share count (103.2mi -> ~194.0mi) and makes HBR consolidate a
     leveraged homebuilder, so every per-share and EV number the screen computed from the 2026-09-30 ITR is stale. I
     report the pre-OPA screen numbers clearly labelled stale, and I do NOT fabricate a post-merger multiple on a
     consolidated balance sheet that does not exist yet in the open data (same discipline as D-006: report what the
     file holds, flag the break). This is a cousin of LESSON 20 (restatement) and LESSON 17 (stale open-data) but more
     severe — not a restated number, a changed entity. Logged as a new NOTES bullet and proposed as a lesson class.
  2. The EV/EBIT 4.9x is false twice. (a) Half the EBIT TTM (R$ 185.7 of 378.0 mi) is the non-cash fair-value change
     of investment property [DRE 3.04.02.04]; EBIT ex-fair-value is R$ 192.3 mi and EV/EBIT on that is 9.7x. (b) The EV
     grosses up 100% of debt and properties but the controller owns ~67% of the economics — the SYNE3 mirage, confirmed
     (minority 2.03.09 = 33% of equity, 3.11.02 = 67% of consolidated NI TTM). I report the screen multiple and state
     both corrections one level down; I do NOT recompute a single headline owner-and-cash EV/EBIT, because the owner
     split of EV requires post-OPA data that does not exist. Unlike TRIS3/ALPK3 (minority 0.4%/2.4%, cleared), HBR does
     NOT clear this check — it is the SYNE3 class.
  3. The CFO/EV and interest. HBR classifies interest paid in FINANCING (6.03.10 loans + 6.03.11 debentures, R$ 180.6 mi
     TTM), not operating — the accrued charges are added back in operating [6.01.01.05/08]. So the CFO TTM (R$ 197.9 mi,
     statement-consistent; screen 210.6) is gross of interest; after cash interest it is R$ 17.3 mi, before capex. The
     ALPK3 lesson, applied. And the recurring EBIT (ex-fair-value, R$ 192.3 mi) does NOT cover the gross financial
     expense (R$ 222.0 mi): coverage 0.87x, below 1.
  4. The p_beat number. I hold it at 38, BELOW the 41-45 no-edge band and below the prior wave floor (SYNE3 40, ETER3
     41). HBRE3 is the weakest name of the wave on hard fundamentals: the recurring operation does not cover interest,
     the controller loses money without the revaluation (9M26 controller -81.2), the leverage is the highest of the wave
     (EV 90% debt), it just diluted ~88% via the OPA, and it has the worst 12m relative (-60.5% vs SMAL11 -13.6%). I do
     NOT go much below the floor (not 30 or lower) because the discount is the deepest of the wave (0.105x controller
     book pre-OPA), all debt is BRL (a Selic fall helps a lot), and the Helbor merger creates a combined RE platform
     whose post-synergy value I cannot measure from today's data — a two-sided option, and I have no edge to forecast an
     M&A integration outcome. So 38 reads as "more likely than the base rate to lag SMAL11, from the fundamental
     deterioration", not a strong-underperform bet. AVOID not WATCH: the document that decides the thesis (the first
     post-merger consolidated statement) only comes with the 4T26/DFP, and the integration is longer-horizon.
  One public-source read was used (the OPA terms and result), allowed: it is public, read-only research, not a download
  behind a login/captcha/terms page. No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. The
  thesis ledger got one new appended row (HBRE3, allowed); NOTES.md got one new bullet.

- D-012 (agent, by delegation) T-006 MTRE3 dossier (8 of 8, LAST of the wave), and the reading choices it raised. The
  MTRE3 verdict (AVOID, p_beat 45, ref R$ 3,01) is a research read recorded in the thesis ledger (DR/LEDGER.csv) and the
  dossier (DR/dossiers/MTRE3.md, sha256 d91f0851), like the other seven, not a protocol decision. The 2026-10-26 price
  break is handled by D-006 (applied, not re-decided; 12m endpoints 2025-11-04 = R$ 3,62 and 2026-11-04 = R$ 3,01 are
  outside the 10-23..10-28 band, so the 12m read is usable). Three reading choices came up, all by the rule "protect the
  evidence":
  1. The minority check (instructed for the SPE/real-estate names) gives a SPLIT result and I report both legs instead
     of a single verdict. On BPP 2.03.09 the minority is only 4.5% of equity (R$ 48,6 of 1.073,8 mi), so the book
     discount is REAL (controller owns 95,5%; P/VPA controllers 0,31x). On DRE 3.11.02 the minority is 34% of
     consolidated NI TTM (R$ 33,4 of 99,0 mi; 31% in 2025), real cash (DFC 6.03 dividends to non-controllers R$ 27,5 mi
     in 2025, R$ 14,1 mi in 1S26). So the EV/EBIT and consolidated P/L overstate what the common holder captures, while
     the book discount is genuine. I report P/VPA, P/L and ROE on CONTROLLER figures (0,31x, 4,85x, 6,4%), not the
     consolidated ones, because that is what the common holder owns — the SYNE3 discipline, applied to a name where the
     two legs diverge. This is the new NOTES bullet (minority check on both equity and income).
  2. The headline multiples. I do NOT recompute a single "owner-adjusted EBIT" number, because the minority share of
     EBIT is not reported line-by-line (only the minority share of net income is, DRE 3.11.02). I report the consolidated
     EV/EBIT (7,4x) as the screen does and state one level down that ~34% of the profit is minority, with the
     controller-earnings P/L (4,85x) and ROE (6,4%) as the figures that matter. Same discipline as the ALPK3/COCE5/HBRE3
     dossiers (report the screen number, caveat below it, no fabricated headline).
  3. The p_beat number. I hold it at 45, the top of the 41-45 no-edge band, tied with ALPK3 and COCE5 and below TRIS3
     (48). For the top of the band: MTRE is a real homebuilder with no balance-sheet trap (passes IAS 7 with interest in
     operating, no capex trap, no fair-value trap, all-BRL debt, no dilution, no M&A staleness after the HBRE3 IPE
     check, clean PGFN/sanctions, EY unchanged, Sem Ressalva), it has the deepest REAL book discount of the non-trap
     names (0,31x controller book, cheaper than TRIS 0,65x) and is cheap on controller earnings too (P/L 4,85x,
     earnings yield 20,6%), and its 12m total return is roughly in line with SMAL11 (price -16,9% plus a modest common
     dividend). Below TRIS3 and below 50 (no durable edge): the ROE is low (6,4%, half of TRIS), a third of the profit
     leaks to SPE minority partners, the leverage is the highest of the shortlist (net debt/EBIT 4,5x), and the return
     is a Selic/credit-cycle bet I cannot forecast (the rate-timing study failed). AVOID not WATCH: no dated near-term
     event decides the thesis (the 3T26 ITR informs it, does not decide it).
  This CLOSES the T-006 wave: 8 dossiers (SYNE3, POSI3, ALPK3, COCE5, TRIS3, ETER3, HBRE3, MTRE3), all AVOID, none
  promoted to a thesis or a data join. No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. The
  thesis ledger got one new appended row (MTRE3, allowed); NOTES.md got one new bullet. T-006 is set status: done.

- D-013 (agent, by delegation) T-007 Q3 updates: data not yet available, and the route choice. I checked the CVM
  open-data ITR accumulator for all 7 first-wave names (CSUD3, DEXP3, TECN3, VITT3, EUCA4, BLAU3, RSUL4). The
  structured file does not yet hold the 3T26 season. Facts: a fresh download of itr_cia_aberta_2026.zip has server
  last-modified 2026-11-08 and newest DT_RECEB 2026-11-07, and every one of the 7 shows only DT_REFER 2026-03-31 and
  2026-06-30 (positive control passed: DEXP3 is present, the grep works; the global count of 2026-09-30 rows is 0). All
  7 filed their 3T26 ITR on RAD on 2026-11-10 or later, after the 11-08 open-data batch.
  Decision, by the rule "protect the evidence": do NOT parse the RAD/ENET 3T26 document to front-run the structured
  file. Reasons: (1) rule 8 and LESSON 11 say use the structured open-data file. The document route cost a day and
  bought nothing before, and the structured 3T26 arrives in days. (2) Comparability. Every baseline dossier number came
  from the open-data CSV schema. A 3T26 delta parsed from a different source would not be apples to apples with the
  1S26 and DFP baseline, and a decision flip read off a methodology seam would be spurious. No evidence is lost by
  waiting, because the filings are permanent.
  T-007 is set blocked until 2026-11-17 with a mechanical re-check (re-download the accumulator, confirm the server
  last-modified moved past 11-08 and the CNPJ shows DT_REFER 2026-09-30). The first run after that date re-checks and
  either proceeds or re-blocks +3 days. New reusable fact added to NOTES.md: the CVM open-data ITR accumulator lags the
  RAD filing date by days, so it cannot be read as of the filing date. No frozen PREREG, SURVIVORS entry, search ledger
  row, or holdout was touched. Two public open-data zips (ITR 2026, IPE 2026) were downloaded for the check, allowed,
  and kept in deep-research/dossiers/scratch-DEXP3/q3 with a README noting they are the stale 11-08 batch.

- D-014 (agent, by delegation) T-010 PREREG-X1 red-flag exclusion: SIGNED. Signed before any join of the X1 flags with
  returns (no X1 ledger row and no x1/ dir existed). sha256 315753ed0c1e8037815413e11cca3b927995585ffbd805b8afff01b2bda5e78e,
  bytes snapshotted to prereg_snapshots/315753ed...md (LESSON 19, store not hash), signature file
  PREREG-X1-red-flag-exclusion.signature, signed_at_utc 2026-11-15T02:16:34Z, 6 h agent-work cap starts at the
  signature.
  Decision, by the rule "protect the evidence": sign. The spec is complete, deterministic and pre-join, and it already
  encodes the relevant lessons. Dates come from the delivery date (LESSON 2 and 20). FRE-version flags are excluded to
  avoid later-version leakage (LESSON 17). The null is the company-block p for a cross-sectional selection claim
  (LESSON 3, 12, 15). FM-NW is dropped as invalid on 10 overlapping dates (the J9 audit). Returns are total vs BOVA11,
  reused from the validated J9 pipeline (rule 4). The holdout is the locked J9 2021-2022 events, run once only after a
  search PASS (rule 5 and LESSON 7). Signing before the join is the strongest evidentiary position (rule 1).
  Residual concerns, carried to the search code and the mandatory fresh-context audit (rule 6), not blockers to the
  freeze: (a) the flags were induced from the first 7 dossiers (2026) and applied to 2023-2025, a mild snooping risk,
  mitigated by economic motivation, a strict conjunctive PASS bar, and the untouched holdout. (b) F7's PGFN group-root
  join must carry the LESSON 18 sentinel-root guard. (c) the eventual holdout step must first confirm the 2021-2022 J9
  holdout is genuinely unseen (J9 is INCONCLUSIVE, so no PASS ran, so it should be untouched).
  This puts exactly one new thesis in flight (no other new thesis is), so the one-thesis rule holds. Alternative
  weighed and rejected: DROP, on the ground the test is likely INCONCLUSIVE (about 3 independent periods, F1 not fresh).
  Rejected because the owner asked the question (2026-11-10), the report-only breakdowns have standalone value, and an
  honest INCONCLUSIVE with an intact holdout protects the evidence better than discarding the test. Next: a new task
  T-011, the X1 search run through fish.score. No frozen artifact was edited (PREREG-X1 is now frozen and unchanged).

## 2026-11-15

- D-015 (agent, by delegation) T-011 X1 build decisions: wrote and dated `BASE/x1/BUILD-X1.md` before any code and
  before any join of a flag with a return. The frozen PREREG-X1 fixes the question, the flags and the verdict, but
  leaves the construction open (the quintile cut and tie-break, the delivery-date join, the TTM formula, the IPE and
  audit text patterns, the F7 group-root sentinel guard, the missing-input counters). This is the role `j9/DECISIONS.md`
  plays for J9: items fixed before the first return.
  Decision, by the rule "protect the evidence": freeze the construction choices now, in a separate dated file, not in
  the frozen PREREG. A choice made after the result is a spec change after the freeze (LESSON 21). Writing them down
  and dating them before the join keeps the result from reaching back into the spec. The file names the exact source
  file, column and rule for each of F1..F7, grounded in the data confirmed on disk this run (DFP 2021-2026, ITR
  2020-2026, IPE 2022-2025, the ITR and DFP parecer members, the PGFN `b2/extract/<dump>/` snapshots with "Benefício
  Fiscal" present, and `b2/group_map.csv`). Key construction choices fixed: F1 reuses the `j9` column worst quintile
  per date (`j9 = -debt_ec/a1`, most negative is most debt), ties by root; the fundamentals panel picks filings by
  delivery date `DT_RECEB <= E` (the point-in-time change from `shortlist.py`, which picks by `DT_REFER`), so a filing
  restated after E drops and the prior filing stands (LESSON 17 and 20, no look-ahead); F5 matches the IPE `Tipo`
  "Aumento de capital por subscrição privada deliberado em RCA" or a grupamento/inplit text match with `Data_Entrega`
  in (E-365, E]; F6 reads the auditor report in the parecer file, joined to `DT_RECEB` through the index, and the final
  substring match list and per-substring counts go into RESULTS so the audit sees the rule that ran (the NL-text-match
  class, LESSON 9 and the C-068 guard); F7 sums PGFN "Benefício Fiscal" PRINCIPAL over group members divided by assets,
  worst quintile, with the LESSON 18 sentinel-root guard and a dropped-root counter. The scorer runs once
  (`fish.score(name="X1-primary", family="X1", returns="total")`, PREREG bar `p_block < 0.05`, FM-NW ignored). The
  2021-2022 holdout is untouched (AGENTS hard constraint 1).
  Verified this run (C-012): `events_j9.csv` has 1,879 events over 10 dates, every (`lr`, `e`) key is unique (no
  LESSON 13 collision, `fish.block_p` will not raise), all 1,879 carry a total return and a BOVA11 return, basis is
  1,867 con and 12 ind. No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. No `fish.score`
  call ran and no flag joined a return. Next: `x1/build_fundamentals.py` (the point-in-time TTM and stock panel), then
  the flag build and the single scored run.

- D-016 (agent, by delegation) T-011 X1 flag build, F6 audit construction and the per-date quintile denominator.
  Wrote `BASE/x1/build_flags.py` (BUILD-X1 items 13-20) and dated these two construction refinements before any join
  of a flag with a return (no `fish.score` call ran, no ledger row, the 2021-2022 holdout untouched). Both are decided
  now, pre-result, so neither is a spec change after the freeze (LESSON 21).
  1. F6 reads the STRUCTURED opinion-type field, not free text (C-068 / LESSON 9). BUILD-X1 item 18 wrote F6 as a
     substring match on `TXT_PARECER_DECL`. Inspecting the real parecer members this run, the data carries a structured
     opinion-type column (ITR `TP_RELAT_ESP`, DFP `TP_RELAT_AUD`) with values `Sem Ressalva`, `Com Ressalva`,
     `Negativa de Opinião`, `Adverso`. A cross-tab of that column against the item-18 substrings proved the free-text
     rule invalid: bare `ressalva` fires on 462 clean `Sem Ressalva` ITR filings, `adverso` fires on 6 clean and 0 real
     `Adverso`, `continuidade operacional` fires on 231 clean. The PREREG-X1 F6 itself names opinion TYPES
     ("is 'Com Ressalva', 'Negativa de Opinião' or 'Adverso'"), so the structured field is the faithful reading of the
     frozen intent, and it is the C-068 remedy (filter on the structured field, never free text where the word
     co-occurs with boilerplate). So the modified-opinion leg of F6 uses the structured type in {Com Ressalva, Negativa
     de Opinião, Adverso}. The going-concern leg stays a text match on the emphasis heading
     `incerteza relevante relacionada (com )?a continuidade operacional`: inspection showed this is a real
     emphasis-of-matter paragraph (it appears on clean opinions as "ênfase - ...") and the auditor-responsibility
     boilerplate variant ("...relacionada com eventos ou condições...") does not contain it (0 of 2081 clean ITR). F6
     fires on a modified opinion OR the going-concern heading, point-in-time latest report delivered <= E (LESSON 17/20).
     The structured-and-text counts and the exact match patterns are written to `x1/flags_audit.json` and will be folded
     into `x1/RESULTS-X1.md` at the scoring step (item 18 record requirement). BUILD-X1.md item 18 (frozen, D-015) is
     left unedited; this decision is the dated record of the refinement.
  2. Per-date quintile denominator (F1, F2, F7). A quintile flag ranks only the events of the date that HAVE the signal
     and flags `ceil(0.2 * n_present)`, because a missing input is absent, not a zero (PREREG, BUILD item 20). F1 is
     unaffected (every event carries a `j9`, so `n_present` = the date's events, matching item 13's `ceil(0.2*n_date)`).
  Verified each flag against named events (C-012, BUILD item H.2): F1 the quintile boundary is exact and monotone on
  2024-05-16 (n=190, k=38, first 38 fired, none after); F5 AMER3 and GFSA3 fire on real RCA private capital increases
  in the trailing year, ELET3 is clean; F6 AMER3 fires on the structured `Negativa de Opinião` of its FY2022 DFP
  (delivered 2023-11-16), SEQL3 fires on the going-concern heading of a clean opinion, ELET3 is clean; F7 SEQL3
  benefit_load recomputed independently from the dump (0.006026) matches the stored value bit for bit; F2 (ARML3),
  F3 (TCSA3), F4 (FIQE3) arithmetic reproduce. Counts: F1 381, F2 372, F3 78, F4 126, F5 397, F6 84 (28 modified + 56
  going-concern), F7 379; kept (n_flags==0) 669 of 1,879. The LESSON 18 sentinel-root guard dropped 0 roots (J9 already
  resolves group roots, so no sentinel reached F7). No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was
  touched. Next: `x1/score_x1.py` (one `fish.score` call) then the mandatory fresh-context audit (rule 6).

- D-017 (agent, by delegation) T-011 X1 scored search run, its verdict and three choices. Ran `fish.score` once
  (X1-primary) and wrote `x1/RESULTS-X1.md`. One new ledger row (1,879 events, 217 companies, 10 dates). The 2021-2022
  holdout was not read. Verdict INCONCLUSIVE by PREREG item 23, pending the mandatory fresh-context audit (rule 6, the
  next step). The statistics are strong (GAP +4.99 pp vs the +1.5 bar, company-block p 0.0005 vs the <0.05 bar,
  stratified p 0.0015, rho +0.1479, GAP by year all above 0: 2023 +1.58, 2024 +9.43, 2025 +2.24), but the PASS
  condition "KEPT holds >= 50% of the events on every date" fails: the seven flags together exclude ~64% of names, so
  the min kept share is 0.335. It is not a FAIL either (GAP is far above +0.5 pp and no two years are <= 0).
  INCONCLUSIVE is the mechanical verdict.
  Choices, all by the rule "protect the evidence":
  1. Record the run as it ran and do not tune after it. `fish.score` ran once. The result is strong on the statistics
     but blocked by the frozen kept-share floor. The tempting move — relax the floor, or switch the primary to the
     2-flag threshold (report-only GAP +4.98 pp while keeping far more names) — is a spec change after the result
     (LESSON 21, rule 7) and is refused. A less-aggressive exclusion is a NEW pre-registered test, not a re-read of
     this one.
  2. Item 28 (the report-only J9-residual rank test) is deferred. `events_j9.csv` carries the raw controls (size, lev,
     mom, dd_raw, sector) but no pre-computed residual columns, and BUILD-X1 item 28 says "reusing the J9 residual
     columns ... where present". None are present. A fresh residualization is a modeling choice not frozen in
     PREREG/BUILD, so running it in the same step that sees the primary would be an unfrozen post-hoc choice. Left for a
     future frozen spec and noted in RESULTS-X1.md. The other report-only breakdowns (items 25, 26, 27, 29) are computed.
  3. Item 27 (the rough 0.5% per-rebalance cost) uses a disclosed turnover formula (the symmetric difference of the
     KEPT roots across consecutive dates over their union, the first date charged in full), in `score_x1.py`
     `gap_net_cost`, labelled descriptive and not part of the verdict (GAP net of cost +4.79 pp).
  No holdout was opened (the verdict is not a PASS; PREREG and hard constraint 1). No frozen PREREG, BUILD, SURVIVORS
  entry, or prior ledger row was edited; one new row was appended (rule 3/5). Next: the mandatory fresh-context audit
  before any claim of the X1 result and before any entry in `research/INDEX.md`.

- D-018 (agent, by delegation) T-011 X1 mandatory fresh-context audit (AGENTS rule 6), round 1, result and disposition.
  Pinned the audited files by sha256 first (`audit-x1/r1/SHAS.txt`: score_x1.py, build_flags.py, build_fundamentals.py,
  flags.csv, fundamentals.csv, results_x1.json), verified all six intact, then ran four fresh-context auditors on the
  canonical axes read verbatim (correctness from the audit-convergence skill, plus `quant-harness/axes/` look-ahead,
  stats-validity, blind-replication) and a false-positive evaluator. Each auditor was barred from the locked 2021-2022
  holdout and from writing outside its scratch dir. Recorded `audit-ledger record keranos-x1-redflag 1 --real 4
  --latent 0 --fp 4` (rounds=1 budget=3 clean_streak=0 state=CONTINUE). Files: `audit-x1/r1/{correctness,lookahead,
  stats,blind}/` and `audit-x1/r1/fp/EVAL.md`.
  Correctness ZERO and blind ZERO: both independently reproduced every verdict-driving number bit for bit (n_flags, the
  F1/F2/F7 per-date quintiles with no off-by-one, GAP 0.049865, p_block 0.0005, the item-23 verdict logic matching the
  PREREG verbatim). The false-positive evaluator verified each finding by its own recompute: REAL 4, LATENT 0, false
  positive 4. None of the four REAL findings changes the mechanical INCONCLUSIVE verdict (the binding kept-share leg
  0.335 < 0.50 is structural):
  1. F7 look-ahead (look-ahead axis, MEDIUM). `build_flags.py` `group_at(lr, e)` returns the earliest FRE version when
     no FRE is delivered on or before E, a future group composition for 681 events. It violates BUILD-X1 item 19 and
     LESSON 17: the J9 point-in-time group guard was silently dropped in the X1 copy. Correcting it (empty group when no
     FRE <= E) moves GAP +4.99 to +5.26 pp and leaves min kept share 0.335 and the INCONCLUSIVE verdict unchanged. The
     leak deflates the headline, it does not inflate it.
  2. AMBP3 dominance (stats, MEDIUM). The mean GAP rests on one microcap: AMBP3 returned +1398% over the 12 months from
     2024-05-16 and that one stock-date is 45% of the GAP sum. The rank test is robust (leave-2024-05-16-out +3.02 pp,
     leave-top-company +4.49 and +3.58 pp). The report item-29 "without AMBP3 +4.84 pp" is coincidentally stable (the
     2024 spike cancels its 2025 reversals), not breadth. The honest robustness read is a winsorized or median GAP.
  3. Multiplicity (stats, LOW). p 0.0005 does not carry the 144 prior logged tries (a naive Bonferroni is about 0.073).
  4. F5 drives the headline (look-ahead residual, LOW). F5 alone is +5.52 pp and F4 alone is -1.86 pp. A snooping
     sensitivity to the dossier-chosen F5 string, the risk named in D-014.
  Four false positives: the between-company "company trait" reading (by design, the company-block null is the correct
  null for a cross-sectional exclusion, which is what X1 claims), the F7 PGFN snapshot publication date (unconfirmed and
  point-in-time conservative), and a harmless documentation imprecision on the version count in `build_fundamentals.py`.
  Decision, by the rule "protect the evidence":
  1. Do NOT fix the F7 code and re-run and adopt the corrected +5.26 pp. That is tuning after a result (rule 7, LESSON
     21), and the corrected number reads stronger. The DESIGN-literal result stays as run. The F7 leak is recorded as a
     dated post-freeze finding. The F7 `group_at` must be fixed (reuse the J9 point-in-time guard) before F7 is ever used
     on a PASS, holdout or re-spec path. That is a new frozen spec, not a patch to this run.
  2. The three reading caveats (AMBP3 dominance, multiplicity, F5 drives the headline) are folded into
     `x1/RESULTS-X1.md` as a dated audit section. They bound how the +4.99 pp and the p 0.0005 read, not the verdict.
  3. The verdict stays INCONCLUSIVE, now audit-confirmed robust. Record it in `research/INDEX.md`. No holdout opens
     (hard constraint 1): the verdict is not a PASS and the binding kept-share leg is structural.
  4. Close the audit at round 1. Two consecutive clean rounds (CONVERGED) are unreachable for this frozen run: the one
     code defect cannot be fixed without re-running (LESSON 21), so a round 2 on the unchanged artifacts re-finds it. X1
     is already INCONCLUSIVE with no trade. A budget extension (rounds 2-3) stays the operator's call (C-097). This
     mirrors D-003 (X2 closed with a residual on record for the same "two clean rounds unreachable" reason).
  No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. The audit-ledger record is the audit
  round counter, not a search ledger.

- D-019 (agent, by delegation) P-001 next thesis pick: E14, the financial-statement re-presentation event. The idea
  queue (P-001) asks for the idea with the clearest economic mechanism and the cheapest clean data. I pick E14 from the
  2026-11 signal catalog (family E, catalog rank 9). A re-presentation is an ITR or DFP index row with VERSAO of 2 or
  more. The event date is that version's own DT_RECEB. The test asks whether the event predicts the stock's forward
  total return against BOVA11 over a short horizon, for small and mid caps.
  Decision, by the rule "protect the evidence" and the two P-001 criteria:
  1. Mechanism. A re-presentation is a discrete negative information event. It is the one catalog row whose return
     literature is a verified event study (Palmrose, Richardson, Scholz 2004, JAE: restatements about -9.2% over two
     days). The tradeable form in this thinly covered universe is post-event drift, the same shape as F1, B1, B2 and X2.
  2. Cheapest clean data. The date is point-in-time by construction. The ITR and DFP index keeps every version, and each
     VERSAO >= 2 row carries its own DT_RECEB. This is the rare catalog row with LOW look-ahead risk. The raw files are
     already on disk from the X1 build (cvm-cache/itr/itr_cia_aberta_2020..2026.csv, header
     CNPJ_CIA;DT_REFER;VERSAO;DENOM_CIA;CD_CVM;CATEG_DOC;ID_DOC;DT_RECEB;LINK_DOC). The 2024 ITR index alone has 238 docs
     at version 2, 38 at 3, 8 at 4, 2 at 5 and 1 at 6. The search prices 2023-2025 are already on disk. No operator
     download and no mirror build are needed for the search.
  3. It avoids the failure mode that sank every prior slow test. B1, B2, J9 and X1 all collapsed to a cross-sectional
     company trait, not a timing effect (LESSONS 12 and 15). E14 is a timing event with a real publication date, so it
     is tested as an event, not a persistent level.
  4. Why not the catalog top 5. J9 is already INCONCLUSIVE. K1 is the B2 class, a known company trait. J10 shares their
     one source and failure mode, and the catalog itself counts J9, K1 and J10 as one test family. M6 (fund short book)
     and FRE-11 (re-presentation count) have long or in-place-rewritten point-in-time histories, a look-ahead trap, and
     need a mirror build. E14 beats all of them on the two P-001 criteria at once.
  Confounds to pin in the pre-registration, not decided now: many re-presentations are clerical and quick (Energisa
  filed versions 1 to 3 inside two days), so the event needs a lag filter or a value-change filter against the archived
  version-1 values. The reason for the restatement lives only in the ENET document and is not parsed (rule 8). The null
  is the company-block permutation for the event claim (LESSONS 3, 13, 14).
  This puts exactly one new thesis in flight, the new task T-012. No other new thesis is open, so the one-thesis rule
  holds. No data was joined with returns this step. No fish.score call ran. No frozen PREREG, SURVIVORS entry, search
  ledger row, or holdout was touched. Only the index structure and the per-version row counts were read. Next: T-012
  writes and signs PREREG-E14 before any join.

- D-020 (agent, by delegation) T-012 E14 event-set verification, the data source and the two scope choices it fixed.
  Wrote `BASE/e14/characterize_events.py` and `BASE/e14/EVENT-SET.md` (output `e14/event_set.json`). This reads the
  signal side only. No return was joined, no `fish.score` ran, no pre-registration was signed, no frozen artifact or
  holdout was touched. The job was to set the numbers the prereg must pin.
  Facts (from the 7 ITR index years on disk, 15,697 rows, event = a filing version >= 2 dated at its own DT_RECEB,
  filtered by DT_RECEB in the 2023-2025 price window): full set 771 events over 340 companies (v2 630, v3 99, v4 28,
  v5 10, v6 4); listed subset (the 217 J9 roots) 243 events over 119 companies and 139 dates. The listed median lag
  from the original filing is 2 days, so about half the listed events are a re-filing within 2 days (a clerical
  correction, no new information). 17 companies restated more than one quarter on one day (43 events, LESSON 13
  collision).
  Decision, by the rule "protect the evidence":
  1. Source. The E14 search is pinned to the ITR index alone. `cvm-cache/dfp/` does not exist on disk; the DFP plain
     index would need a fresh open-data fetch. A fetch is allowed (public open data, the D-013 precedent), but adding
     DFP introduces a second source and a methodology seam for a marginal event count, against the whole reason E14 was
     picked (D-019: low look-ahead, cheap clean data already on disk, single methodology). Annual (DFP) restatements
     are a possible later, separately frozen test, not part of this search.
  2. Universe. The prereg reuses the 217 J9 listed roots. No broad tradeable universe beyond J9 is on disk
     (`universe.csv` 10 disclosure names, deep-research `universe_2026-11-10.csv` 38 screen names). The J9 roots are the
     harness's established small/mid-cap listed universe, with prices, CVM fundamentals and total returns against
     BOVA11 already attached and point-in-time, and X1 already reused them. An optional size cut for "small and mid"
     and the company registry `j9/20261109_cad_cia_aberta.csv` (CNPJ to CD_CVM) stay available if a broader universe is
     ever wanted.
  Two prereg-content choices are NOT decided here, to keep this step descriptive and leave the pins for the signed
  prereg (before any join, so neither is a post-result spec change, LESSON 21): the clerical-filter threshold N (7 to
  14 days, pinned on the mechanism) and the event dedup to one (root, event_date). The event-set verification is
  complete. Next: write and sign `PREREG-E14-restatement-event.md`.

## 2026-11-16

- D-021 (agent, by delegation) T-012 PREREG-E14 restatement-event: SIGNED. Signed before any join of the E14 event
  with returns (no E14 ledger row; only the signal-side index and the on-disk data were read). sha256
  0e4f8a1697cbee907fe2ac89e0816276ee29db482172743b3580eda3a73361d6, bytes snapshotted to
  prereg_snapshots/0e4f8a16...d6.md (LESSON 19, store not hash), signature PREREG-E14-restatement-event.signature,
  signed_at_utc 2026-11-16T03:19:49Z, the 6 h agent-work cap starts at the signature.
  Two on-disk facts were verified first this run (C-012), and they drove the design:
  1. The faithful severity is unavailable. The CVM ITR account files keep only the latest version per
     (CNPJ, DT_REFER): TECN3 (root 09295063) restated its 2024-09-30 quarter and the DRE_con_2024 member of
     j9/itr-zips/itr_cia_aberta_2024.zip shows VERSAO 2 only, VERSAO 1 overwritten (LESSON 17). So the value change
     between the original and the re-presented version is not recoverable from the cheap on-disk open data. Building it
     would need a per-version document mirror, which undercuts the whole reason E14 was picked (D-019: low look-ahead,
     cheap clean data already on disk) and reintroduces a LESSON 17 look-ahead. The ITR INDEX does keep every version
     (VERSAO, DT_RECEB per row), so the index-derived signals (version count, lag) are point-in-time clean.
  2. The price and return infrastructure exists for arbitrary event dates: b1/px_acn.parquet (COTAHIST 2023-2025,
     fatcot split/bonus adjust) with BOVA11 and a window_return helper (b2 reuses it), and the locked
     b2/px_acn_holdout.parquet (2020-2022) for the holdout.
  Decision, by the rule "protect the evidence": sign, with this design.
  - Signal. The scored severity is the version count (a higher version count predicts a lower 21-day abnormal return,
     signal = -severity, one-sided positive rho). Version count is chosen over lag for the one-sided primary because
     its direction is monotone and unambiguous (more re-presentations = a more contested filing), while the lag
     direction is genuinely two-sided (a long lag can mean a bigger shock or a minor late fix), so lag is a two-sided
     report-only gradient. The value-change severity is ruled out by fact 1 above.
  - The event. An ITR filing VERSAO >= 2, dated at its own DT_RECEB, deduped to one (root, event_date). The clerical
     filter drops a re-presentation delivered <= 14 calendar days after its original, pinned on the mechanism (14 days
     is the conservative floor for "the original was already absorbed by a thin market"), with N = 0 and N = 7 as
     report-only sensitivities. Not pinned on a result (LESSON 21).
  - The universe. The 217 J9 listed roots, no extra size cut, large-cap drop report-only (as X1 did).
  - The return. Entry at the open after E, exit at the close of trading day 21 (primary; 63 report-only), abnormal vs
     BOVA11, price-only in the search (fatcot-adjusted, marked, LESSON 6), dividend-adjusted total return in the
     holdout (protocol rule 4).
  - The null. The company-block permutation through fish.score (fish.block_p, stratified reported). The permutation
     period bucketing and the dedup are fixed in BUILD-E14 before any join, so the sparse panel still gives the null
     shared-period structure (LESSONS 3, 13, 14). FM-NW is dropped as a gate (sparse monthly cross-sections, undefined
     or off-centre; the J9/X1 precedent).
  - The bar. Only E14-primary is survivor-eligible (one new survivor-eligible statistic; minimal multiplicity).
     PASS = company-block p < 0.01, rho > 0, same sign 2023/2024/2025, holds without the top company, >= 50 kept
     events. FAIL = >= 50 events and (rho <= 0.02 or p >= 0.05). INCONCLUSIVE otherwise. The 2021-2022 holdout opens
     only after a search PASS, once.
  Honest limits recorded in the prereg: fish.score tests a cross-sectional severity gradient, not the binary "events
  drift down" claim, so a null primary does not refute the drift thesis (the mean-CAR and date-placebo diagnostics,
  report-only, speak to the binary claim); the panel is sparse (~85-95 kept events), so the null is low-powered and
  INCONCLUSIVE is a likely, acceptable outcome (the X1/J9 precedent); the scored severity is a weak index proxy.
  Alternative weighed and rejected: build the value-change severity from a per-version document mirror. Rejected
  because it is not cheap clean data on disk, it reintroduces a LESSON 17 look-ahead, and it breaks comparability with
  the index-only, single-source design that made E14 the pick (D-019/D-020). That stronger test is a separate, later
  frozen pre-registration if the owner ever wants it.
  This keeps exactly one new thesis in flight (T-012), so the one-thesis rule holds. No signal joined a return. No
  fish.score call ran. No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched (ledger E14 rows
  = 0, verified). PREREG-E14 is now frozen and unchanged. Next: write and date BUILD-E14.md (the construction-decisions
  doc), then the single scored run.

- D-022 (agent, by delegation) T-012 E14 build decisions: wrote and dated `BASE/e14/BUILD-E14.md` before any code and
  before any join of the event with a return. It is the `j9/DECISIONS.md` and `x1/BUILD-X1.md` analog. The frozen
  PREREG-E14 (sha256 0e4f8a16...61d6) fixes the question, the signal, the clerical threshold (N = 14), the universe,
  the 21-day window, the null (`block_p`) and the bar. This file fills the construction below them. No `fish.score`
  ran, no ledger row, no frozen artifact, the 2021-2022 holdout untouched. BUILD docs are dated construction records,
  not signed PREREGs (the D-015 precedent for X1).
  Decision, by the rule "protect the evidence": freeze the construction now, dated, in a separate file, so no choice is
  made after the result (LESSON 21). The choices this file owns:
  1. The null period bucket is the calendar MONTH `"%Y-%m"` of the event date, and multi-event company-months fold to
     one row per `(root, month)` keeping the LATEST `DT_RECEB`. This is the B1 precedent verbatim (`b1/score_b1.py`
     passes `(cnpj, entrega.strftime("%Y-%m"), sig, ar)` to `fish.score` and folds to one event per company-month).
     The month is a native `fish` period, its first four characters give the year for the same-sign check, and a month
     before `"2023-01"` trips the scorer's locked-holdout guard. Alternative weighed and rejected: a QUARTER bucket.
     It would give the sparse panel more companies per period and a less off-centre non-stratified `block_p`
     (LESSON 14), but it departs from the month precedent, it is not a native `fish` period format, and it would
     optimise the null's power after the PREREG already committed to accepting low power and a likely INCONCLUSIVE
     outcome. Reuse the precedent, add no knob, report the stratified null (PREREG). Protects the evidence better.
  2. The event build order is fixed: compute the lag per `VERSAO >= 2` row, drop the clerical rows (lag `<= 14`), group
     survivors by `(root, DT_RECEB)` with severity = the max `VERSAO` of the day, then fold `(root, month)` (choice 1).
     A re-presentation whose version-1 delivery date is missing is dropped and counted (conservative; 0 expected in
     window).
  3. The reuse map and one audit-relevant divergence. E14 imports `b1/score_b1.py` `Prices`, `window_return`,
     `load_fca`, `adv`, `in_universe`, `start_idx` (the PREREG price source `b1/px_acn.parquet`, BOVA11 benchmark,
     price-only search). The PREREG liquidity parameters (21 trading days, 80 percent of days, R$ 200k mean volume) are
     exactly the B1 constants; `x2/common.py` uses a different window (63 sessions) and an upper cap. E14 follows the
     frozen PREREG numbers, that is the B1 rule, not the x2 variant. Recorded so the audit sees the chosen rule.
  4. The 15 percent spike guard is kept as the b1 default (`window_return(spike=True)` for the stock, `spike=False` for
     BOVA11), the corporate-action guard against a fatcot-missed split or bonus (the J9 DECISIONS item 17 and LESSON 6
     class). It is the reused helper's default, set before any join, not a filter added after a result (contrast
     LESSON 21). Spike drops are counted.
  5. A material on-disk fact verified this run (C-012) and pinned as a counted drop: `b1/px_acn.parquet` and
     `fii/f1/cal.parquet` end on 2025-12-30 (749 trading days, BOVA11 749 rows). An event whose entry plus 21 trading
     days runs past 2025-12-30 has no complete window and drops ("window runs past the last calendar day"). This is the
     honest consequence of the frozen PREREG price source (named `b1/px_acn.parquet`, COTAHIST 2023-2025), not a change
     made here. It lowers the kept count toward the 50-event floor, which the verdict already handles (fewer than 50
     kept events is INCONCLUSIVE). The listed severity range is 2 to 4 (`v2 212, v3 27, v4 4`), a three-level ordinal,
     so the scored signal has many ties and low resolution (a disclosed PREREG Limit).
  Also verified this run (C-012): 217 distinct `lr` roots (the universe), FCA 2023-2025 present, BOVA11 present in
  `b1/px_acn.parquet`, SMAL11 absent (not needed; E14 benchmarks on BOVA11), the holdout prices locked and not read.
  This keeps one new thesis in flight (T-012). No signal joined a return. No `fish.score` ran. No frozen PREREG,
  SURVIVORS entry, search ledger row, or holdout was touched. Next: write `e14/build_e14.py` (the event panel and the
  returns), verify it (C-012), then the single scored run and the mandatory audit (rule 6).

- D-023 (agent, by delegation) T-012 E14 panel built and verified; scoring deferred to a fresh step. Wrote
  `BASE/e14/build_e14.py` (BUILD-E14 sections B, C, D) and ran it. It joins the event with the 21-day return but makes
  NO `fish.score` call and reads NO holdout (AGENTS hard constraint 1, rule 5). Output: `e14/events_e14.csv` (68
  post-fold events, drop_reason set on the 10 non-scoreable) and `e14/build_e14_counts.json`.
  The build follows BUILD-E14 verbatim, so it introduced no new construction choice. It only executes the frozen
  order (clerical filter lag > 14, then `(root, event_date)` dedup with severity = max VERSAO, then the `(root, month)`
  fold keeping the latest DT_RECEB), the b1 ticker/liquidity rule (21 days, 80%, R$ 200k) and the 15% spike guard.
  Verified mechanically this run (C-012):
  1. Reconciliation against the independently-run `event_set.json` is all-pass: 243 listed VERSAO >= 2 in-window
     (v2 212, v3 27, v4 4), clerical keep at lag > 14 = 87. All-company in-window = 771 (matches EVENT-SET.md).
  2. Every `(root, month)` key is unique across all 68 post-fold events and across the 58 scoreable rows (so
     `fish.block_p` will not raise, LESSON 13). Asserted in code.
  3. Hand-check root 24230275 on 2023-08-01: 4 reps (quarters 2022-Q1/Q2/Q3 at v2, 2023-Q1 at v3; lags 446/355/264/82,
     all > 14, all survive the clerical filter), event severity = max VERSAO = 3. Matches EVENT-SET.md ("restated 4
     quarters on 2023-08-01").
  4. Hand-check the most liquid kept event end to end: ELET3 (root 00001180), event 2024-08-22, entry open 2024-08-23,
     ADV R$ 304.9 mi, stock 21-day price return -2.82%, BOVA11 -3.32%, abnormal +0.49%. ELET3 is a large cap, present
     in J9 as the PREREG notes; the large-cap drop stays a report-only sensitivity.
  Counters: clerical dropped 156 / kept 87; 69 events after `(root, date)` dedup; 1 same-month fold; 68 panel keys.
  Return drops: 7 liquidity filter, 1 no FCA listing for the root (year-keyed FCA gap), 1 >15% spike, 1 window past the
  last calendar day (2025-12-30). Panel: 58 scoreable events over 49 companies and 21 months, severity hist v2 43 /
  v3 14 / v4 1. The 58 kept events clear the PREREG 50-event floor (a factual count, not a result; no correlation was
  computed).
  Decision, by the rule "protect the evidence": do NOT run `fish.score` in the same step that built the panel. The
  scored run appends a row to `fishing/ledger.csv` that can never be edited (a one-shot, irreversible write), and the
  harness discipline is that fresh-context verification beats same-context self-check (LESSON 8, rule 6, C-011).
  Scoring the panel in the same breath as building it is the same-context confirmation bias the method warns against.
  The one-step unattended-worker cadence and BUILD-E14 section I both separate the build-and-verify step from the
  single scored run. So this step stops here, verified, and the next step scores. No tuning is possible (the result is
  not yet seen). No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched.
  Next: write `e14/score_e14.py`, call `fish.score(name="E14-primary", family="E14", returns="price-only")` ONCE over
  the 58 scoreable rows `[(root, month, -severity, abnormal)]`, write `e14/RESULTS-E14.md` (verdict read from the
  returned dict per BUILD-E14 item 19, not the `survivor` field), then the mandatory fresh-context audit (rule 6)
  before any claim or INDEX entry.

## 2026-11-16 (cont.)

- D-024 (agent, by delegation) T-012 E14 scored run: verdict FAIL, no ledger row, no `fish.py` change, holdout locked.
  Wrote `BASE/e14/score_e14.py` and ran it. Output `e14/results_e14.json` and `e14/RESULTS-E14.md`. The scored panel is
  the 58 verified scoreable rows of the frozen `e14/events_e14.csv` (D-023), signal `-severity`.
  Two facts drove the decision, both discovered at the scoring step (the build never ran `fish.block_p`):
  1. The observed primary Spearman is rho -0.1819 (by year 2023 -0.1464, 2024 -0.2623, 2025 -0.1749, leave-top-out
     -0.1034). The sign is the OPPOSITE of the one-sided hypothesis (a positive rho would mean more versions link to a
     lower return). The high-version subset confirms it (v>=3 mean abnormal -0.013 vs v==2 -0.041).
  2. The PREREG-pinned primary null (non-stratified `fish.block_p`, calendar-month bucket) is DEGENERATE on this panel.
     Measured, signal-free (depends only on the (company, month) incidence): a permuted company-to-donor draw matches a
     median of 5 pairs (max 15) against the 58 observed, and 7 of 2000 draws (0.3%) share no month at all, on which
     `fish.spearman` divides by zero and `fish.block_p` raises. This is LESSON 14 at its limit (41 of 49 companies have
     one event). The stratified null `fish.block_p_stratified` does compute (p 0.8686) but has little permutation
     freedom (14 of 49 companies alone in their stratum), so it is report-only.
  Decision, by the rule "protect the evidence":
  1. Verdict FAIL, by BUILD-E14 item 19 read over the computable rho: at least 50 events (58) and rho at or below 0.02
     (-0.1819). The FAIL rests on the observed rho, a well-defined number, NOT on the degenerate null. PASS is out on
     the sign alone (it needs rho above 0). No survivor. The 2021-2022 holdout stays locked (hard constraint 1).
  2. Do NOT edit `fish.py` to force a primary p. A number pulled from a degenerate null could mechanically trip an
     item-19 branch and the change would perturb every other test, one step after it failed on this data (rule 7). The
     `fish.spearman` empty-input NaN guard (it already returns NaN on zero variance) is a harness robustness fix for a
     future sparse panel, to make in a separate, non-result-driven change, not inside a scored run. Recorded as a
     follow-up.
  3. Write no E14 search-ledger row. `fish.score` cannot compute a valid statistic on this panel, and a FAIL mints no
     survivor and opens no holdout, so the ledger rule's purpose (protect the holdout, log survivors through
     `fish.score`) holds. The FAIL and rho are logged in `RESULTS-E14.md` and `results_e14.json`. Verified after the
     run: 0 E14 rows in `fishing/ledger.csv`, `b2/px_acn_holdout.parquet` untouched.
  4. The verdict is not final until the mandatory fresh-context audit (rule 6, BUILD-E14 section I step 3). No
     `research/INDEX.md` entry is written yet. The report-only breakdowns (section F) are in `RESULTS-E14.md`: the mean
     21-day abnormal is -0.0339 (sign test p 0.087) and event-localized (120-day placebo mean -0.0057, p 1.0), a hint
     of the binary restatement-is-bad-news effect at the mean, which is NOT the severity gradient the primary tested.
  5. Candidate new lesson (beside LESSON 14, pending the audit): a company-block permutation needs permuted draws the
     same size as the observed sample; on a panel this sparse the non-stratified null collapses and only the stratified
     null computes. Read the panel shape before pinning the non-stratified `block_p` as the primary.
  No frozen PREREG, SURVIVORS entry, search-ledger row, or holdout was touched. One thesis (T-012) stays in flight.

- D-025 (agent, by delegation) T-012 E14 mandatory fresh-context audit (AGENTS rule 6), round 1, result and
  disposition. Pinned the audited files by sha256 first (`audit-e14/r1/SHAS.txt`, 9 files: score_e14.py, build_e14.py,
  characterize_events.py, events_e14.csv, build_e14_counts.json, results_e14.json, BUILD-E14.md, PREREG-E14, fish.py),
  verified all intact, then ran four fresh-context auditors on the canonical axes read verbatim (correctness from the
  audit-convergence skill, plus `quant-harness/axes/` look-ahead, stats-validity, blind-replication) and a
  false-positive evaluator. Each auditor was barred from the locked 2021-2022 holdout and from writing outside its
  scratch dir. Recorded `audit-ledger record keranos-e14-restatement 1 --real 2 --latent 0 --fp 2 --repo .../e14
  --budget 3` (rounds=1 budget=3 clean_streak=0 state=CONTINUE). The scope is the `e14/` subdir because the
  `keranos-x1-redflag` scope (BASE repo) is still open within 7 days and the ledger refuses a second open scope on the
  same repo (the X2 precedent scoped to `x2/`). Files: `audit-e14/r1/{correctness,lookahead,stats,blind}/FINDINGS.md`,
  `audit-e14/r1/fp/EVAL.md`.
  Stats ZERO. Correctness and blind reproduced the FAIL bit for bit: blind rebuilt the panel from PREREG + BUILD text
  and the raw data alone (243 listed VERSAO>=2 -> 87 clerical-kept -> 69 -> 68 -> 58 scoreable, rho -0.1819, by-year
  -0.146 / -0.262 / -0.175, event-level max |abnormal diff| 0.0). Stats verified every leave-one-company-out (49) and
  leave-one-month-out (21) stays far below the +0.02 PASS region (none flips positive), and that the degeneracy claim
  is true (`fish.spearman([],[])` raises ZeroDivisionError; a guarded re-run of the non-stratified null gives p 0.5868,
  so the FAIL is insensitive to how the degeneracy is handled) and the stratified null (p 0.8686) has almost no power.
  False-positive evaluator: REAL 2, LATENT 0, false positive 2; no finding changes the FAIL.
  The two REAL findings are both LOW and verdict-neutral:
  1. F-A (documentation). The `score_e14.py` module docstring said INCONCLUSIVE while the code, `item19_verdict` and
     `results_e14.json` all record FAIL (a leftover from an earlier INCONCLUSIVE draft).
  2. F-B (point-in-time nuance). The 15% spike guard (`build_e14.py`, the reused b1 default, disclosed in BUILD-E14
     item 16) decides panel membership with in-window prices. Restoring the one dropped event gives 59 events and rho
     -0.1937, i.e. MORE negative: it suppresses, never inflates, never nears +0.02.
  The two false positives: the ELET3 two-event 5-day window overlap (absorbed by the company-block null, same block,
  not look-ahead) and a drop-reason label boundary on one non-scoreable event (unpinned in BUILD-E14 item 14, the event
  is non-scoreable on either label).
  Decision, by the rule "protect the evidence":
  1. Apply the F-A fix. It is a documentation-only edit to the module docstring, no executable line changed, no number
     changed (the D-003 class). Audited sha 61d6c03b.. -> new sha 3bfc0a46.., both recorded in `audit-e14/r1/SHAS.txt`.
     The FAIL was re-confirmed by the audit's bit-for-bit recompute; nothing is re-run.
  2. Do NOT change F-B. The spike guard is a pre-registered corporate-action guard (BUILD-E14 item 16, LESSON 6 class),
     not a result-driven filter, and it suppresses rather than inflates the (already wrong-signed) rho. Changing it
     after the result is tuning (rule 7, LESSON 21). Recorded as a dated residual, not a re-run.
  3. The verdict stays FAIL / no survivor / wrong-sign gradient, now audit-confirmed robust. Recorded in
     `research/INDEX.md`. No holdout opens (hard constraint 1): the verdict is not a PASS.
  4. Close the audit at round 1. Two consecutive clean rounds (CONVERGED) are unreachable for this frozen FAIL run: F-A
     is a documentation fix (not a re-run) and F-B is a disclosed mechanism that cannot be changed without tuning, so a
     round 2 on the otherwise-unchanged artifacts would re-find F-B and never be clean. A budget extension (rounds 2-3)
     stays the operator's call (C-097). This mirrors D-003 and D-018 (closed at round 1 for the same "two clean rounds
     unreachable" reason).
  No frozen PREREG, SURVIVORS entry, search-ledger row, or holdout was touched. The audit-ledger record is the audit
  round counter, not a search ledger. T-012 (E14) is now complete: FAIL, audit-closed, recorded in INDEX. The candidate
  sparse-null lesson (D-024 item 5, beside LESSON 14) is left for a batched LESSONS append in a future run; the E14
  verdict does not depend on it.

- D-026 (agent, by delegation) P-001 next thesis pick: I1, the debenture-holder meeting call as a covenant-distress
  event. T-012 (E14) has closed, so the one-thesis slot is free and no scored agent task is ready (T-007 is blocked
  until 2026-11-17). The P-001 rule is "pick the idea with the clearest economic mechanism and the cheapest clean data".
  I pick I1 from the 2026-11 signal catalog (top-15 rank 10). The event is the filing of a debenture-holder meeting
  call (IPE Tipo AGDEB, Especie "Edital de Convocação"), dated at its Data_Entrega. The test asks whether the event
  predicts the stock's forward abnormal return against BOVA11 over a short horizon, one-sided negative, small and mid
  caps. This opens the new task T-013.
  Decision, by the rule "protect the evidence" and the two P-001 criteria:
  1. Mechanism. A convening of debenture holders is one of the clearest "the market learns the stress later" events: it
     signals a covenant breach, a waiver request or a reprofiling (Beneish and Press 1995, technical default lowers the
     price; Nini, Smith, Sufi 2012, creditors take control after a violation). It is a distinct channel from every prior
     thesis: not the tax-debt/insider family of B1/B2/J9/X1/K, and not the restatement event of E14.
  2. Cheapest clean data. The full event specification lives in the STRUCTURED IPE index fields (Categoria, Tipo,
     Especie), with a point-in-time clean date (Data_Entrega). It needs no PDF parse and no free-text match, so it
     respects rule 8 / LESSON 11 and avoids the C-068 keyword-match trap. The files are already on disk
     (cvm-cache/ipe/ipe_cia_aberta_2022..2026.csv), and the return + BOVA11 infrastructure (b1/px_acn.parquet, the 217
     J9 listed roots, the locked 2021-2022 holdout) is the validated E14/B1 pipeline. No operator download is needed for
     the search.
  3. Right shape, and now verified dense. It is a dated timing event, not a persistent cross-sectional level, so it is
     tested as an event (LESSONS 12, 15). Verified on disk this step (C-012, signal-side only, no return joined): AGDEB
     rows per year are 486/529/785/825/1000 (2022-2026), far denser than E14's 58 scoreable events. Density does not
     prevent a company-trait reading, but it does give the company-block null real power, which E14 lacked (D-024 item 5,
     the fresh sparse-null lesson). An honest, powered null is still evidence; E14's was not powered.
  Alternatives weighed and rejected, all on the two P-001 criteria:
  - I12 (art. 12 blockholder sell-down, catalog rank 6): denser still, but the catalog look-ahead note says the holder,
     size and direction are only in the PDF, so reading the sign of the crossing is a document parse (against rule 8 /
     LESSON 11), and the mechanism (informed selling) is the exact class B1 already FAILED as a company trait. Rejected:
     dirtier data, redundant mechanism.
  - I7 (first distress fato relevante, debt renegotiation or RJ/RE): the clearest distress mechanism, but the
     debt-renegotiation leg needs free-text classification of the FR (C-068, a document parse), and the RJ/RE leg is both
     rare and already headline news when filed, so the market does not learn it later (it fails the drift premise).
     Rejected: dirtier data and a weaker drift premise.
  - J9 / K1 / J10 (catalog ranks 1-3): J9 is already INCONCLUSIVE/done; K1 and J10 are the B2 company-trait class over a
     12-24 month horizon (LESSONS 12, 15), already set aside in D-019. Rejected: the known failure mode.
  - FRE-11 / M6 (ranks 4-5): both need a dated point-in-time mirror build (the FRE item tables and the CDA short book
     are rewritten in place, catalog summary item 3). Rejected on the "cheapest clean data" criterion.
  - The E-group accrual signals (E1-E11): the statement CSVs keep only the latest version, so a point-in-time build needs
     archived version-1 values (LESSON 17), not cheap on-disk data, and they are slow cross-sectional levels (the
     company-trait risk). Rejected on data cleanness and on shape.
  Confounds to pin in the pre-registration, not decided now: a debenture meeting can end in relief (a waiver), so the
  outcome sign is not one-sided even though the call itself leans negative (the prereg pins a one-sided negative
  hypothesis and discloses the ambiguity, as E14 did with lag); the Especie must separate the forward-looking Edital de
  Convocação from the ata/minutes; Data_Referencia is the meeting date about 21 days after the filing, so the event must
  be dated at Data_Entrega (a LESSON 2 look-ahead); events keyed and deduped by (root, event_date) (LESSON 13); the b1
  liquidity rule and the 15% spike guard reused from b1/score_b1.py (the E14 precedent).
  This puts exactly one new thesis in flight (T-013), so the one-thesis rule holds. No data was joined with returns this
  step. No fish.score call ran. No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched (only the
  signal-side IPE index and the catalog were read). Next: T-013 writes and signs PREREG-I1 before any join.

- D-027 (agent, by delegation) T-013 I1 event-set verification, the data facts and the scope choices it fixed. Wrote
  `i1/characterize_events.py` and `i1/EVENT-SET.md` (output `i1/event_set.json`). Signal side only. No return was
  joined, no `fish.score` ran, no pre-registration was signed, no frozen artifact or holdout was touched. The job was to
  set the numbers the prereg must pin (the E14 D-020 precedent: the event-set verification is its own step, separate
  from the signed prereg).
  Facts (from the 5 IPE index years on disk, 236,805 rows; event = `Categoria = Assembleia`, `Tipo = AGDEB`,
  `Especie = Edital de Convocação`, dated at the first-delivery `Data_Entrega`, in the 2023-2025 price window): full set
  493 events over 119 companies (per year 107/170/216); listed subset (the 217 J9 roots) 147 protocol-events over 35
  companies and 79 dates, which dedup to 88 `(root, event_date)` company-day events. Denser than E14's 58, so the
  company-block null will have real power. Versions are trivial (1 of 147 multi-version). The `Especie` map was read
  first (C-012): `Edital de Convocação` is the forward-looking call (170 rows in 2024), while `Ata` (418) and
  `Sumário das Decisões` (24) are post-meeting; the event is the call only. `Categoria = Aviso aos Debenturistas` is a
  separate channel, out of scope.
  Decision, by the rule "protect the evidence":
  1. Source. The I1 search is pinned to the structured IPE index alone. The event is fully specified by the structured
     fields (`Categoria`, `Tipo`, `Especie`, `Data_Entrega`), so it needs no PDF parse and no free-text match (rule 8 /
     LESSON 11; it avoids the C-068 keyword-match trap). This is the whole reason I1 was picked (D-026).
  2. Universe. The prereg reuses the 217 J9 listed roots (only 35 carry a debenture-meeting call, as expected — only
     companies with listed debentures convene holders). No broader tradeable universe is on disk; the J9 roots already
     carry prices, fundamentals and total returns against BOVA11, point-in-time, and X1/E14 reused them.
  Three findings the prereg must carry, verified this step (C-012):
  (a) Dating. `Data_Referencia` on an edital is the MEETING date, median 21 days AFTER `Data_Entrega` (144 of 147 lags
      positive). Dating at `Data_Referencia` would read the market three weeks into the future (a LESSON 2 look-ahead).
      The event is dated at `Data_Entrega`. Confirmed, not assumed.
  (b) LESSON 13 collisions. 35 `(root, event_date)` pairs carry more than one protocol (one company convening several
      debenture series on one day; max CSMG3 7, SEQL3 6). One company on one day is one tradeable event. The event is
      keyed `(root, event_date)` and deduped (147 -> 88).
  (c) Signal-shape confound (the material finding). The 35 companies mix distressed names where a call signals stress
      (BHIA3 em recuperação, MBLY3 em RJ, SEQL3, AZUL4, CVCB3, KRSA3) with heavy-debenture issuers where a call is
      routine administration (SBSP3 Sabesp 9 days, ELET3 6, TAEE4, EQTL3, NEOE3, RDOR3). The reason for a call lives
      only in the PDF edital (rule 8 keeps it out), so the structured test cannot separate routine from distress. This
      weakens the binary mean-drift premise and must be a disclosed prereg limit, with the waiver-outcome ambiguity and
      the moderate concentration (top-1 SEQL3 14.8%, top-5 42%). The routine-call noise biases toward the null (no
      drift), not toward a false positive, so it does not sink the test; it bounds how a null reads.
  Two prereg-content choices are NOT decided here, left for the signed prereg so neither is a post-result spec change
  (LESSON 21): the exact forward horizon and the verdict bar. The prereg will reuse the b1 liquidity rule and 15% spike
  guard from `b1/score_b1.py` (the E14 precedent, not the x2 63-session variant). The event-set verification is
  complete. I did NOT sign the prereg in this step; signing it in its own fresh step, with the numbers settled, is the
  evidence-protecting cadence (the E14 D-020/D-021 split; a signed prereg cannot be edited, hard constraint 2).
  This keeps one new thesis in flight (T-013). No signal joined a return. No `fish.score` ran. No frozen PREREG,
  SURVIVORS entry, search ledger row, or holdout was touched. Next: write and sign
  `PREREG-I1-debenture-meeting-event.md` before any join.

## 2026-11-17

- D-028 (agent, by delegation) T-007 task selection and unblock, plus the name pick. Today is the T-007 unblock
  date (`blocked until 2026-11-17`). I picked T-007 as the task for this run. Reason: it is the first `owner: agent`
  task in file order whose gate is now open, and its own re-check (D-013) was scheduled for "the first run on or
  after 2026-11-17". It is a paper-only data-availability re-check, not a new thesis, so it does not conflict with
  T-013 (I1) being the one new thesis in flight (hard constraint 4 holds). T-013 stays ready for its own run.
  Data check (C-012): the CVM open-data ITR accumulator now has server last-modified 2026-11-15 (past the stale
  2026-11-08 batch) and all seven first-wave names (CSUD3, DEXP3, TECN3, VITT3, EUCA4, BLAU3, RSUL4) show
  DT_REFER 2026-09-30, with 593 rows globally carrying 3T26 and the DEXP3 positive control present. So the gate is
  open and T-007 flips to ready.
  Name pick, by the rule "protect the evidence" and highest decision value: RSUL4. I checked all seven dossiers
  first. TECN3 already pulled its 3T26 from the company RI PDF on 2026-11-10 (21 mentions), so its update would be a
  low-value PDF-vs-structured reconciliation. The other six carry only incidental 3T26 mentions, so their 3T26
  financials are genuinely new. Among those, RSUL4 is the WATCH closest to the act fence (p_beat 47) and the only
  one whose dossier names the 3T26 ITR as the explicit BUY/AVOID decision gate (RSUL4 line 11 and the falsifiable
  claim 1), so its Q3 update carries the most decision value. I explored before the one-way ledger write, so the
  pick is not anchored to an earlier guess. No frozen artifact, search ledger or holdout was touched by the check.
  Two public open-data zips (ITR 2026, IPE 2026, batch 2026-11-15) were downloaded, allowed (open data, the D-013
  precedent), kept in `deep-research/dossiers/scratch-DEXP3/q3/` with the dated filenames.

- D-029 (agent, by delegation) T-007 RSUL4 Q3 2026 update: WATCH -> BUY, p_beat 47 -> 55. A research read recorded
  in the thesis ledger (`DR/LEDGER.csv`, one new appended row) and the dossier (`dossiers/RSUL4.md`, dated section
  11, new sha256 2a7839fd), the D-007..D-012 precedent, not a protocol decision. I read the 3T26 from the structured
  CVM ITR (authoritative, rule 8 / LESSON 11), not the RI PDF. Cross-check (C-012): the structured 3T25 (EBIT 29.6,
  receita 119.0) matches the dossier line 93 exactly, and 9M26 receita 328.6 minus the dossier 1S26 208.6 gives the
  3T26 quarter 120.0 ~ 119.9.
  Facts: 3T26 receita R$ 119.9 mi (3T25 119.0, +0.8%), EBIT R$ 25.8 mi (3T25 29.6, -12.8%), lucro 19.1 (20.2,
  -5.4%); 9M26 receita 328.6 (flat), EBIT 70.8 (74.2), lucro 46.0 (50.4, -8.7%); EBIT margin 3T26 21.5% (3T25
  24.9%). Net cash (screen rule) at 30/09/2026 = R$ 50.0 mi (up from 39.9 at Jun/26). CFO 9M26 weak at R$ 13.4 mi
  (9M25 35.4), capex 26.8, FCF -13.4, financing +17.7 (drew debt). Fresh IPE (batch 2026-11-15, covers to
  2026-11-14): no RSUL4 filing since 2026-10-20; Trigono last 14.95% (2026-09-04); no controller buy. PGFN only
  trimestre_03 on disk (healthy, em cobranca 0); no trimestre_04.
  Decision, by the rule "protect the evidence":
  1. The dossier's pre-registered BUY trigger (line 11: 3T26 receita >= 115 AND EBIT >= 25) is MET on clean numbers
     (119.9 and 25.8; the quarter's 3.04.05 was a net expense -4.4, no one-off gain inflating EBIT), and the AVOID
     floor (EBIT < 20) did not fire. Honoring a pre-set trigger that the result cleared is the evidence-protecting
     move: reverting to WATCH because the print "only" landed just above the bar, or because EBIT fell YoY, would be
     moving the goalpost after seeing the number (rule 7 / LESSON 21). The author set the R$ 25 mi bar knowing 3T25
     was 29.6, so the YoY softness was already priced into the trigger. So the decision is BUY.
  2. p_beat is my own calibration, set at 55 (just above the fence), not higher. For the upgrade: the pre-set trigger
     met, extreme cheapness (2.3x clean EBIT), net cash up to 50.0, revenue held and margin stayed at 21.5% (above
     the 18% thesis floor) — a deep-value read confirmed (no collapse). Against a higher number: EBIT -12.8% YoY,
     margin -3.4 p.p., 9M profit -8.7%, weak CFO / negative FCF funded by new debt, the Trigono seller still at
     14.95%, illiquidity (R$ 0.31 mi/day), and a cycle/Selic dependence I cannot forecast (the failed rate-timing
     study). It is value confirmed, not growth resumed.
  3. Falsifiable claims re-tested: claim 1 (clean operating margin >= 18%) TRUE (9M26 21.5%); claim 2 (net cash
     positive) TRUE at the 30/09 checkpoint (+50.0), final test 31/12/2026; claim 3 (2026 dividend >= R$ 12 mi)
     pending (AGE dez/2026, AGO abr/2027).
  4. Price basis stays R$ 40.19 (2026-11-04, last COTAHIST close on disk). A newer price needs a COTAHIST download,
     an operator hard stop, which I did not do. The 12-month range (30-60) is unchanged.
  The original 2026-11-10 WATCH read in the dossier is preserved intact; the change is a dated banner in section 0
  and the new section 11. No frozen PREREG, SURVIVORS entry, search ledger (fishing/ledger.csv) row, or holdout was
  touched. The thesis ledger (DR/LEDGER.csv) got one new appended row (allowed); no existing row was edited.
  Scripts and numbers in `dossiers/scratch-RSUL4/q3/`. Six first-wave Q3 updates remain for later T-007 runs.

- D-030 (agent, by delegation) T-007 DEXP3 Q3 2026 update: WATCH held, p_beat 45 -> 48. A research read recorded
  in the thesis ledger (DR/LEDGER.csv) and the dossier, not a protocol decision. Read the 3T26 from the structured
  CVM ITR accumulator (itr_cia_aberta_2026, server batch 2026-11-15; HEAD-checked 2026-11-17, no newer batch), the
  authoritative source (rule 8 / LESSON 11). Three cross-checks pass exactly: 1S26 (= 9M26 - 3T26) gives receita
  847,2 and EBIT 116,5 (dossier line 45); 1S25 gives 1.200,5 and 144,2; Dec/25 net debt structured -102,4 (dossier
  line 40). Structured 3T26: receita 506,6 (-1,9% YoY, after 1S26 -29,4%), EBIT 51,4 (+17,8% YoY in the quarter),
  gross margin 16,2% (3T25 14,4%), 9M26 net income 135,0 (+11,6%), net cash grew to 141,5 (from -78,8 at Jun/26),
  9M26 CFO 111,2. Fresh IPE (batch 2026-11-15, to ~2026-11-14): only routine 3T26 filings for Dexxos since
  2026-11-04, no new Fato Relevante on the investigation/ANP.
  Decision, by the rule "protect the evidence":
  1. Hold WATCH, nudge p_beat 45 -> 48. The structured Q3 confirms the operational premise of the WATCH->BUY path
     (metanol resale/volume recovering -> revenue decline arrested, EBIT up YoY, margin expansion, cash rebuilt),
     which lowers the pessimistic-scenario weight and gives the R$ 89,7 mi litigation more cushion against the
     screen net cash. The +3 is justified by that confirmed recovery only.
  2. Do NOT flip to BUY. Both decision gates are footnote/news-gated and NOT resolvable from the structured ITR:
     the "Incentivo Fiscal" per-quarter number (the literal BUY trigger, falsifiable claim 1) is DFP nota 2.1(d),
     not a structured account; the criminal investigation / Lei 14.789 litigation (the AVOID trigger) lives in
     Fato Relevante and news. The Q3 revenue stabilization + margin expansion are a PROXY for the resale recovering
     (ANP kept the authorization 2026-10-14), not the footnote number. Promoting to BUY on a proxy would read the
     gate looser than the dossier pinned it (rule 7 / LESSON 21).
  3. Scope. This step reads the structured four statements + the IPE index, as the T-007 "next" instructions pin.
     Resolving the Incentivo Fiscal footnote needs the 3T26 ITR note 2.1(d), a document read, which is outside the
     structured scope and against the D-013 discipline (do not front-run / break comparability with a document
     parse). Recorded as the reason the gate stays open, not resolved.
  4. C-050: the IPE batch covers filings only to ~2026-11-14, and whether a GPC administrator is among the 16
     MP-SP indicted (August 2026) lives in news, not IPE/structured. That tail stays unresolved, as in the baseline.
  5. Price basis stays R$ 7,25 (2026-11-04 close on disk). A newer price needs a COTAHIST download, an operator
     hard stop, not done. The 12-month range (5,50-8,80) is unchanged.
  The original 2026-11-10 WATCH read in the dossier is preserved intact; the change is a dated banner in section 0
  and a new section 11. No frozen PREREG, SURVIVORS entry, search ledger (fishing/ledger.csv) row, or holdout was
  touched. The thesis ledger (DR/LEDGER.csv) got one new appended row (allowed); no existing row was edited.
  Scripts and numbers in `dossiers/scratch-DEXP3/q3/dexp3work/`. Five first-wave Q3 updates remain for later runs.

- D-031 (agent, by delegation) T-007 VITT3 Q3 2026 update: WATCH (bias AVOID) -> AVOID, p_beat 42 -> 40. A research
  read recorded in the thesis ledger (DR/LEDGER.csv) and the dossier (dossiers/VITT3.md, new sha256 1a857d44), the
  third of the seven first-wave Q3 updates and the first one to flip the decision. Read the 3T26 from the STRUCTURED
  CVM ITR (rule 8 / LESSON 11; batch 2026-11-15, HEAD-checked 2026-11-17 no newer batch), con, max VERSAO, ESCALA
  MIL. Three cross-checks pass exact against the dossier baseline: 9M25 receita 561,8 and bruto 160,9 (margem 28,6%,
  the afirmação-1 threshold); 3T25 receita 325,0 (section 7).
  Key numbers (R$ mi): 3T26 receita 281,7 (-13,3% YoY), resultado bruto 93,2 (margem 33,1% vs 3T25 32,2%), EBIT
  reportado 44,3 (-9,9%), EBIT ex-impairment 49,4, lucro 34,0. 9M26 receita 517,7 (-7,9%), margem bruta 28,2%, EBIT
  6,2, CFO 60,2 (9M25 106,1, -43%). Dívida líquida (screen) 30/09 157,5 vs dez/25 151,6 (the ITR comparative folds
  leasing into 2.02.01, so 151,6 is the dossier's WITH-leasing figure; on that basis net debt crept up ~6 over 9M).
  Decision, by the rule "protect the evidence":
  1. Flip to AVOID. The dossier's section-0 decision gate IS readable from the structured ITR (unlike DEXP3, whose
     gate was footnote-only). The pre-registered AVOID trigger ("3T26 EBIT < R$50 mi") fires on the two cleanest
     readings: reported EBIT 44,3 and EBIT ex-the-one-clearly-non-recurring-impairment-line (3.04.03, +5,1) 49,4,
     both below 50. Only a further add-back of the small ambiguous net "outras receitas operacionais" line (+2,4)
     reaches 51,8, and that add-back needs the footnote (outside structured scope, D-030/D-013), so it is not used
     to rescue the decision. The BUY arm (clean EBIT >= 60 AND margin >= 31%) is unreachable on every reading (margin
     33,1% clears 31%, but clean EBIT is far below 60). The gross-margin AVOID leg (<29%) is NOT met, so AVOID fires
     solely on the EBIT floor. Honoring the pre-committed gate as written is the evidence-protective call; not
     flipping would require the single most generous footnote-dependent reading. Rule 7 / LESSON 21: the floor is not
     moved after the result.
  2. The miss is VOLUME, not margin. Revenue fell 13,3% YoY, so absolute EBIT dropped even though gross margin
     (33,1% vs 32,2%) and EBIT margin (15,7% vs 15,1%) rose at the quarter level. Reported honestly in section 11,
     not spun either way.
  3. Falsifiable claims. Claim 1 (9M26 gross margin >= 28,6%) is FALSIFIED, narrowly (28,2%); the 3T quarter margin
     rose but the seasonal 1S26 weakness drags the 9M cumulative just under the line. Claim 2 (net debt with leasing
     <= R$152 mi at Dec/26) is UNDER PRESSURE (Sep/26 already 157,5 and CFO down 43%) but not yet resolved (4T is the
     cash quarter; check = DFP 2026). Claim 3 (producer-credit provision/overdue) is FOOTNOTE-gated, UNRESOLVED from
     structured data (D-030 discipline: do not flip on a proxy for a footnote number).
  4. p_beat 42 -> 40, down 2. Down for the AVOID gate firing, claim 1 falsified, CFO/FCF roughly halved, and net debt
     up. Floored at 40 (not lower) by the genuine cheapness cushion (P/VPA 0,72x, the lowest of the series; EV/EBIT
     ~8-9x; JCP yield ~8,5%), an undistressed balance sheet, and the quarter's own margin improvement -- a weak
     biggest-quarter by volume, not a fundamental collapse. Band floor of the wave (SYNE3 40), above HBRE3 (38).
  5. IPE since 2026-11-04 (batch 2026-11-15, covers to ~2026-11-14): only the routine 3T26 package (press-release
     PT+EN and board minutes 2026-11-11, art.11 holdings 2026-11-10). No new Fato Relevante, JCP declaration, debt
     RCA or governance departure. C-050: IPE does not cover filings after ~2026-11-14.
  6. Price basis stays R$ 2,77 (2026-11-04 close on disk, fatcot 1). A newer price needs a COTAHIST download, an
     operator hard stop, not done. The 12-month range (R$ 1,80-4,20) is unchanged.
  The original 2026-11-10 WATCH read in the dossier is preserved intact; the change is a dated banner in section 0
  and a new section 11. No frozen PREREG, SURVIVORS entry, search ledger (fishing/ledger.csv) row, or holdout was
  touched. The thesis ledger (DR/LEDGER.csv) got one new appended row (allowed); no existing row was edited. Scripts
  and numbers in `dossiers/scratch-VITT3/q3/vitt3work/`. Four first-wave Q3 updates remain for later runs.

- D-032 (agent, by delegation) T-007 EUCA4 Q3 2026 update: WATCH -> AVOID, p_beat 42 -> 40. A research read
  recorded in the thesis ledger (DR/LEDGER.csv, one new appended row) and the dossier (dossiers/EUCA4.md, dated
  banner in section 0 + new section 11, new sha256 99e75729), the fourth of the seven first-wave Q3 updates and the
  second decision flip to AVOID. Read the 3T26 from the STRUCTURED CVM ITR (rule 8 / LESSON 11; con, max VERSAO,
  DT_REFER 2026-09-30, batch 2026-11-15, HEAD-checked 2026-11-17 no newer batch: last-modified 2026-11-15, content
  length 28783604). EUCA4 is an agribusiness name, so the decision metric subtracts the biological fair-value line
  (3.02.01) from EBIT (3.05). Three cross-checks pass EXACT against the dossier baseline: 3T25 EBIT ex-bio
  140,1 - 28,4 = 111,7 (= claim 1 baseline); JCP/Div payable 2.01.05.02.01 at 30/09/2026 = 93,0 (= 30/06/2026);
  9M25 receita 2.327,1 < 2025 full-year 3.104.
  Facts (R$ mi): 3T26 EBIT ex-bio = 93,9 - 21,3 = 72,6 (3T25 111,7 ; 2T26 79,2 per dossier). Revenue GREW +3,3% YoY
  in the quarter (824,4 vs 798,3); gross margin fell to 31,7% (3T25 36,9%) and EBIT margin to 11,4% (17,5%). 9M26
  EBIT ex-bio 342,2 (9M25 324,2). Net debt (loans - cash - applications) 469,9 vs Dec/25 577,8 (down R$108). Leasing
  liability 418,8 (from 387,1). Equity 3.094,0. FX debt 147,0. CFO 9M26 407,3, capex imob 188,9 + bio 136,0, leasing
  paid 71,0.
  Decision, by the rule "protect the evidence":
  1. Flip to AVOID. Section 0 lists three things that would move WATCH->BUY: 3T26 EBIT ex-bio >= 85, a BTG block
     sale, or positive free cash after leasing. (a) The one readable trigger (claim 1, EBIT ex-bio >= 85) FAILED on
     the cleanest reading: 72,6, below the 85 floor, below 2T26 (79,2) and far below 3T25 (111,7); the dossier's own
     "prova contrária" (less than 85 in the 3T26 ITR) materialized. The author pinned the gate to the tariff quarter
     on purpose; honoring it as written is the evidence-protective call (the RSUL4/VITT3 precedent), not moving the
     trave after the print (rule 7 / LESSON 21). (b) No BTG block sale: fresh IPE (batch 2026-11-15, to ~2026-11-14)
     shows only the routine 3T26 ITR package since 2026-11-04, no Fato Relevante, no art.12 crossing. (c) The 2S26
     free-cash arm is only half-readable (Q3 of the half); the full test needs the DFP 2026. So no BUY path cleared,
     and the readable one failed in the feared direction (tariff compressing margin). AVOID not WATCH: the one
     scheduled near-term decider (the 3T26 margin print) has resolved negatively; a BTG block is unscheduled and
     two-sided (a block removes the overhang, a dribble pressures the price), so holding WATCH on it indefinitely is
     not warranted. If a block is later announced, that is a new dated event for a future run.
  2. The miss is MARGIN, not volume (revenue +3,3% YoY, gross margin -5,2 p.p.), reported honestly in section 11.
     Honest counter-point kept on the record: the 9M cumulative EBIT ex-bio is slightly UP YoY (342,2 vs 324,2), so
     the year-to-date operation is not collapsing; it is the tariff quarter that softened, which is the lens the
     dossier chose.
  3. Falsifiable claims re-tested. Claim 1 (3T26 EBIT ex-bio >= 85) FALSIFIED (72,6). Claim 2 (JCP of 2025 paid with
     no new block) PENDING, no adverse event (2.01.05.02.01 unchanged at 93,0; deadline 31/12/2026, decided on the
     DFP 2026). Claim 3 (2S26 free cash) NOT YET RESOLVABLE (needs DFP 2026; the 9M proxy, +11,4 gross of the ~R$70
     energy advance the dossier flagged, is thin to negative).
  4. p_beat 42 -> 40, down 2. Down for the AVOID gate firing (claim 1 falsified) and the margin compression. Floored
     at 40 (not lower) by the genuine positives: net debt down R$108 over 9M, revenue resilience (+3,3% YoY), equity
     growth, and a real book/earnings discount. Band floor of the wave (SYNE3 40, VITT3 40), above HBRE3 (38) which
     had the merger-dilution collapse EUCA4 does not. No durable edge: a levered cyclical/tariff/FX bet I cannot
     forecast (the failed rate-timing study).
  5. Scope / C-050. This step reads the structured four statements + the IPE index, per the T-007 "next" pin. The
     energy-advance strip and the farm one-offs live in the 3T26 ITR notes (outside structured scope, the D-030/D-013
     discipline: do not front-run with a document parse). The IPE batch covers filings only to ~2026-11-14, and a BTG
     market sale below the art.12 threshold would not file there; that tail stays unresolved, as in the baseline.
  6. Price basis stays R$ 18,53 (2026-11-04 close on disk, px.parquet). A newer price needs a COTAHIST download, an
     operator hard stop, not done. The 12-month range (R$ 12-29) is unchanged.
  The original 2026-11-10 WATCH read in the dossier is preserved intact; the change is a dated banner in section 0
  and a new section 11. No frozen PREREG, SURVIVORS entry, search ledger (fishing/ledger.csv) row, or holdout was
  touched (verified: 0 EUCA4 rows in fishing/ledger.csv; no holdout file read). The thesis ledger (DR/LEDGER.csv) got
  one new appended row (allowed); no existing row was edited. Scripts and numbers in
  `dossiers/scratch-EUCA4/q3/euca4work/`. Three first-wave Q3 updates remain for later runs (CSUD3, BLAU3, TECN3).

- D-033 (agent, by delegation) T-007 CSUD3 Q3 2026 update: AVOID held, p_beat 38 -> 37. A research read recorded
  in the thesis ledger (DR/LEDGER.csv) and the dossier (dossiers/CSUD3.md, new sha256 8fe870ce), like the prior
  Q3 updates, not a protocol decision. Read the 3T26 from the STRUCTURED CVM ITR (rule 8 / LESSON 11): consolidated
  from the shared batch 2026-11-15 (scratch-DEXP3/q3/rsul4work/), individual DRE extracted from the same-batch zip
  (itr_2026_1117.zip), HEAD-checked 2026-11-17 (no newer batch). Five cross-checks pass (C-012): 3T25 EBIT con 30,5
  (dossier 30,4), 3T25 lucro con 23,8 (exact), 1S26 equity-method ind -21,7 (dossier CSU Intl -22,5), net debt
  30/06/26 67,9 and 31/12/25 47,9 (both exact). Choices, all by the rule "protect the evidence":
  1. Claim 1 (US loss >= R$ 8 mi/qtr) is read through a PROXY and NOT flipped on it (D-030 discipline). The exact
     CSU International equity-method figure is note 7, absent from the structured statements. The consolidated DRE
     zeroes the equity-method line (the US sub is fully consolidated). The INDIVIDUAL DRE 3.04.06 carries the total
     equity-method result over all investees: 3T26 -10,1, 9M26 -31,8 vs 9M25 -15,9 (the US drag ~doubled YoY). The
     1S26 reconciliation (-21,7 total vs -22,5 US-specific) shows the other investees net to ~+0,8, so -10,1 is a
     tight proxy. I report it as a proxy, state the exact split is note-gated, and rest the decision on the readable
     financials, which independently confirm the bear thesis. Claim 1 holds; it reinforces AVOID, it cannot flip it.
  2. Claim 2 (free cash after leases < R$ 30 mi in 2026) is on track to hold, read from the 9M trajectory. CFO 9M26
     87,9 (vs 129,5 in 9M25, -32% YoY), capex 66,7 (imobilizado 6,7 + intangível 60,0; ~90% capitalized software),
     lease paid 27,7. Free cash after leases 9M26 = -6,6 (negative; +1,0 at 1S26). To falsify (>= 30 full-year) Q4
     would need +36,6, off the run-rate. The full-year test closes at the DFP 2026 (2027-03). I report the trajectory
     and do not pre-decide the full-year gate.
  3. Claim 3 (remuneration does not fall) is pending: it decides at the 2027 AGO proposal (March/April), not readable
     from Q3.
  4. The p_beat move. I lower it one point, 38 -> 37. The 3T26 confirms the thesis across the board (US drag doubled
     YoY, free cash negative at 9M, CFO -32%, EBIT -3,3% in the quarter and -7,8% in 9M despite revenue +13,4%,
     because G&A rose 32,6% YoY; net debt still rising to 74,5). No flip-to-better gate fired (US shutdown, free cash
     > 40, remuneration proposal < 25 — the last two are only readable at the DFP 2026 and the 2027 AGO). The one
     point, not more, respects that the bear confirmation was expected, the defects have been priced for years
     (EV/EBIT in its 2023-25 range), and 3T26 is explicitly a checkpoint not a decision gate (dossier section 0).
     Floored at 37 (not lower) by the real top-line strength (revenue +13%, gross margin up from 40,2% to 42,5%) and
     the cheap already-priced multiple (C-018 anti-sycophancy, both directions).
  Price basis stays R$ 13,97 (2026-11-04 close on disk, px.parquet). A newer price needs a COTAHIST download, an
  operator hard stop, not done. The 12-month range (R$ 9-19) is unchanged. Fresh IPE (batch 2026-11-15, to ~11-14)
  shows only the 3T26 ITR package: no new fato relevante, no US shutdown, no 2027 remuneration proposal (C-050: the
  IPE does not cover filings after ~11-14). The original 2026-11-10 AVOID read in the dossier is preserved intact;
  the change is a dated banner in section 0 and a new section 11. No frozen PREREG, SURVIVORS entry, search ledger
  (fishing/ledger.csv) row, or holdout was touched (verified: 0 CSUD3 rows in fishing/ledger.csv; no holdout file
  read). The thesis ledger (DR/LEDGER.csv) got one new appended row (allowed); no existing row was edited. Scripts
  and numbers in `dossiers/scratch-CSUD3/q3/csud3work/`. Two first-wave Q3 updates remain for later runs (BLAU3, TECN3).

- D-034 (agent, by delegation) T-007 BLAU3 Q3 2026 update: AVOID held, p_beat 42 -> 44. A research read recorded in
  the thesis ledger (DR/LEDGER.csv) and the dossier (DR/dossiers/BLAU3.md, new sha256 6ce61525), not a protocol
  decision. Read the 3T26 from the STRUCTURED CVM ITR (rule 8 / LESSON 11; shared con accumulator batch 2026-11-15,
  HEAD-checked 2026-11-17 no newer batch: last-modified 15 Nov 2026 10:48:31 GMT, content-length 28783604). BLAU3
  reports consolidated, max VERSAO = 1 (no restatement). Four cross-checks pass EXACT (C-012): 3T25 receita 475,2,
  EBIT 91,6, lucro 105,5; net debt 30/06/26 -31,8.
  Readable 3T26: an operational recovery -- receita +6,6% YoY, gross margin +2,6 p.p. (43,2% vs 40,6%), EBIT +17,7%
  YoY (107,8 vs 91,6), EBIT margin +2,0 p.p.; net cash grew R$ 35,8 mi in the quarter (-31,8 -> -67,6). This is the
  first clean YoY EBIT-growth quarter against the dossier's EBIT-decline thesis. But the quarterly profit FELL YoY
  (69,0 vs 105,5) because the Prothya one-off left the financial result (3.06 +46,7 -> -20,4), and the 9M26 EBIT is
  still below 9M25 (the 1S26 was weak, 168,6 vs 214,3).
  Decision, by the rule "protect the evidence": AVOID held, +2 on p_beat, by the D-030 discipline (do not flip a
  decision on a proxy when the gate number is footnote-gated). Neither BUY trigger is readable from the structured
  3T26: (1) the "CFO 2026 ex-cessao > capex" arm (claim 1) needs the DFP 2026 + the year-end open-cessao footnote --
  the 9M26 free cash +162,8 passes the 150 bar on the surface, but the 3rd R$ 50 mi receivables cessao was approved
  to 30/09 (Ata 2026-09-29) and does not come out of the structured data, so the strong 3T26 CFO (~186,8) is not
  provably organic (it is exactly flag 2 of the dossier); (2) the "EBITDA recorrente 2S26 > R$ 240 mi" arm (claim 2)
  needs the 4T26 (reported 3T26 EBITDA ~128,2; run-rate reaches ~256 only if a historically weak 4T holds, and the
  "recorrente" adjustment is release/footnote-based). Claim 3 (P&D -> revenue) holds: fresh IPE (batch covers to
  ~2026-11-10) shows only the routine 3T26 package since 2026-11-04 (ITR + Release 11-10, monthly share positions
  11-06), no new Fato Relevante, no Anvisa pembrolizumabe registration. The +2 (not +3 like DEXP3) reflects that the
  CFO strength is the cessao line the dossier distrusts, the quarterly profit fell YoY, and the structural overhangs
  (free float below the minimum, R$ 100 mi dividend payable 82,5% to the controller, dividend-tax Lei 15.270/2025,
  capitalized P&D) are unchanged. AVOID not WATCH: the document that decides both BUY triggers is the DFP 2026,
  ~4 months out. Price basis held at the last COTAHIST close on disk, R$ 8,63 (2026-11-04); a newer price is an
  operator download.
  The original 2026-11-10 AVOID read in the dossier is preserved intact; the change is a dated banner in section 0
  and a new section 11. No frozen PREREG, SURVIVORS entry, search ledger (fishing/ledger.csv) row, or holdout was
  touched (verified: 0 BLAU3 rows in fishing/ledger.csv; no holdout file read). The thesis ledger (DR/LEDGER.csv) got
  one new appended row (allowed); no existing row was edited. Scripts and numbers in
  `dossiers/scratch-BLAU3/q3/blau3work/`. One first-wave Q3 update remains for a later run: TECN3 (a PDF-vs-structured
  reconciliation, since TECN3 already carries 3T26 from the RI PDF).

- D-035 (agent, by delegation) T-007 TECN3 Q3 update (7 of 7, LAST of the wave), and its one reading choice. TECN3
  is the one first-wave name whose 3T26 was already in the dossier, read from the RI PDF on 2026-11-10. So this is a
  PDF-vs-structured RECONCILIATION, not a first read. I read the 3T26 from the structured CVM ITR (rule 8 / LESSON 11,
  shared con batch 2026-11-15; HEAD-checked 2026-11-17: Last-Modified 15 Nov 2026 10:48:31 GMT, content-length
  28783604, no newer batch). TECN3 reports consolidated, max VERSAO 1 (no restatement). Every PDF-sourced number
  reconciles to the structured filing bit for bit (C-012): receita a/a 3T26 +12,1% (dossier +12,1%), gross margin
  3T26 +2,9 p.p. (dossier +2,9 p.p.), TTM receita 503,1 / EBIT 110,8 / lucro 128,4 (dossier 503,1 / 110,9 / 128,4),
  net debt 30/09/2026 -0,5 and 31/12/2025 8,7 (dossier -0,5 and 8,7), inventory 194,5, CFO 9M26 66,3, buybacks 9M26
  27,7 (all = dossier).
  Result: TECN3 WATCH held, p_beat 50 -> 50 (no change). The reading choice, by the rule "protect the evidence":
  hold the p_beat at 50, do not bump it. TECN3 is unlike the other six names, where the structured 3T26 was NEW data
  (they only had 1S26/DFP baselines). TECN3's 3T26 was already in the dossier and already priced into the 50 (the
  dossier calibration note credits "o 3T26 forte, publicado depois do preco de referencia"). A reconciliation that
  matches confirms the basis of the estimate, it does not add information, so it does not move the probability.
  Bumping it would double-count the 3T26 quarter. The structured read does add source-verification (the PDF was
  management's presentation; the structured file is the audited regulatory filing, max VERSAO 1, so the 3T26 read is
  now confirmed with no restatement risk), a small de-risk that does not warrant a point.
  D-030 discipline on the decision gate: the decisive WATCH->BUY gate is a SEFAZ-AM decree renewing the "relogio de
  pulso" additional ICMS credit of Decreto AM 48.569/2023 by 31/12/2026. That is a state act, not a CVM/structured
  line, and it is unresolved. The WATCH->AVOID gate (no decree by year-end, or a 1T27 release without the additional
  benefit) is not decidable now (both future). So the decision holds WATCH, no proxy flip. The readable financials
  support the direction of claims 2 and 3 (3T26 is a clean recurring quarter -- the big R$ 32,4 mi reversal sits in
  2T26, 3.04.05 is -5,5 in 3T26; EBIT 18,6 +17,5% YoY; CFO 9M26 66,3 already near the >= R$ 70 mi bar; net cash -0,5
  with the strongest Natal quarter ahead), but neither claim is decidable before the DFP 2026 (~Mar 2027). Fresh IPE
  (batch 2026-11-15, to ~2026-11-14) since the 2026-11-04 reference date shows only the routine 3T26 package plus a
  2026-11-09 Fato Relevante on treasury-share cancellation + a new buyback program (already in the dossier free-float
  analysis, section 4 item 7). No dividend, no decree, no litigation event. Price basis held at the last COTAHIST
  close on disk, R$ 7,65 (2026-11-04); a newer price is an operator download.
  The original 2026-11-10 WATCH read in the dossier is preserved intact; the change is a dated banner after the date
  line and a new section 11. No frozen PREREG, SURVIVORS entry, search ledger (fishing/ledger.csv) row, or holdout
  was touched (the T-012 E14 / T-011 X1 / T-013 I1 artifacts are all untouched; this is a deep-research dossier read,
  not a pre-registered search). The thesis ledger (DR/LEDGER.csv) got one new appended row (allowed, prior
  TECN3.md sha256 027f6659 -> 8467f0b7); no existing row was edited. Scripts and numbers in
  `dossiers/scratch-TECN3/q3/tecn3work/` (q3_update.py, q3_numbers.md). This CLOSES the T-007 wave: all 7 first-wave
  Q3 updates are done (RSUL4 BUY, DEXP3 WATCH, VITT3 AVOID, EUCA4 AVOID, CSUD3 AVOID, BLAU3 AVOID, TECN3 WATCH).

## 2026-11-18

- D-036 (agent, by delegation) T-013 I1 pre-registration: SIGNED. Wrote and froze
  `BASE/PREREG-I1-debenture-meeting-event.md` (sha256
  aff8b29a4c981f4b694c9caddedb7de1ea3438b439fd7db9d5d1ef83ced81d78, bytes snapshotted to
  `prereg_snapshots/aff8b29a...d78.md` per LESSON 19, signature `PREREG-I1-debenture-meeting-event.signature` with
  signed_at_utc 2026-11-18T03:15:01Z). Signed before any join of the I1 event with a return (verified first, C-012:
  0 I1 rows in fishing/ledger.csv, the 2021-2022 holdout mtime unchanged 2026-11-05, and no fish.score call ran). The
  event set was fixed first in i1/EVENT-SET.md / i1/event_set.json (D-027). This puts exactly one new thesis in flight
  (T-013), so the one-thesis rule holds.
  Decision, by the rule "protect the evidence": sign. The spec is complete, deterministic and pre-join, and it encodes
  the relevant lessons. The date is the delivery date Data_Entrega, never the future meeting date Data_Referencia
  (LESSON 2). Same-day multi-series collisions fold to one (root, month) key so fish.block_p does not raise (LESSON 13).
  The null is the company-block permutation for an event-timing claim (LESSONS 3, 12, 15). FM-NW is dropped as invalid
  on sparse monthly cross-sections (the J9/X1/E14 precedent). Returns are price-only in the search, dividend-adjusted
  total in the holdout (rule 4, LESSON 6). The holdout is the locked 2021-2022 events, run once only after a search PASS
  (rule 5, LESSON 7). Signing before the join is the strongest evidentiary position (rule 1).
  The one load-bearing design choice, fixed in the signed spec and owned here. The I1 signal is binary presence (a call
  fired or not), so a Spearman over call events alone is degenerate (every call row carries the same signal). The search
  statistic must run through fish.score, which computes a Spearman of (signal, return) with a company-block null (hard
  constraint 3). So the primary is a treatment-and-control company-MONTH panel over the 35 effective-universe roots: a
  call-month carries signal -1, a non-call month of the SAME root carries signal 0 (the sign negated so the one-sided
  hypothesis gives a positive Spearman, the E14 -severity trick). The control is the same company's own non-call months,
  never the 182 roots that never call. Reason: a calling-versus-non-calling cross-section would rank companies by
  whether they carry listed debentures, a company trait, the exact failure mode that sank B1/B2/J9/X1 (LESSONS 12, 15).
  A within-company panel demeans each root by its own level, so the statistic reads the TIMING of a call against the
  root's other months, not its distress level. The call-month entry is after Data_Entrega (point-in-time, no look-ahead,
  the A2c failure); the control-month entry is the month's first trading day (no event to peek at); the abnormal return
  is demeaned by BOVA11, so the different within-month entry day does not bias the mean.
  Alternatives weighed and rejected: (a) events-only severity gradient, as E14 ran. Rejected: the version count is
  trivial (146 of 147 at version 1), so there is no severity to rank, and an events-only binary panel is degenerate.
  (b) A classic mean-CAR of the call events against zero. Rejected as the survivor-eligible primary: it is not expressible
  as a fish.score Spearman (hard constraint 3), and controls that never call reintroduce the company trait. The mean-CAR
  stays report-only (the direct read of the binary drift claim, the E14 precedent), with a 120-day date-placebo. (c) DROP
  the thesis as likely INCONCLUSIVE. Rejected: the panel is denser than E14 (88 company-day calls over 35 roots vs E14's
  58), so the company-block null has real power, and an honest scored read with an intact holdout protects the evidence
  better than discarding the owner-queued idea.
  Residual concerns carried to BUILD-I1 and the mandatory fresh-context audit (rule 6), not blockers to the freeze: the
  routine-versus-distress confound (the reason for a call lives only in the PDF edital, rule 8 keeps it out; the noise
  biases toward the null), the waiver-outcome ambiguity (a call can end in relief), the concentration in serial
  conveners (SEQL3 ~15%, top-5 ~42%; addressed by the company-block null and leave-one-company-out), and the thin 2023
  (14 call events). No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched (PREREG-I1 is now frozen
  and unchanged). Next: write and date i1/BUILD-I1.md (the construction doc) before any code and before any join, then
  build the panel, then the single scored fish.score run, then the mandatory audit.

- D-037 (agent, by delegation) T-013 I1 build decisions: wrote and dated `BASE/i1/BUILD-I1.md` before any code and
  before any join of a signal with a return (verified C-012: 0 I1 ledger rows, holdout mtime unchanged 2026-11-05, no
  `fish.score` ran). The frozen PREREG-I1 (sha256 aff8b29a...d78) fixes the question, the panel shape, the signal, the
  null, the bar and the verdict. BUILD-I1 fills the construction below them, in a separate dated file, not in the frozen
  PREREG. A choice made after the result is a spec change after the freeze (LESSON 21). This is the `e14/BUILD-E14.md`,
  `x1/BUILD-X1.md` and `j9/DECISIONS.md` role.
  The one genuinely new construction, with no E14 precedent (E14 scored event rows only), is the treatment-and-control
  monthly panel (BUILD-I1 section C), which this file owns. Decisions, all by the rule "protect the evidence":
  1. The cell grid. One candidate cell per effective-universe root per calendar month `2023-01 .. 2025-12` (up to
     35 x 36 = 1,260). A `(root, month)` is a CALL-MONTH if the root filed a call whose first-delivery `Data_Entrega`
     falls in that month, else a CONTROL-MONTH. One row per `(root, month)`, so the key is unique by construction and
     `fish.block_p` never raises (LESSON 13). Signal -1 for a call-month, 0 for a control-month, so rho > 0 means a
     call predicts a lower abnormal return (the E14 `-severity` trick on a binary treatment).
  2. The entry lookup, which the PREREG leaves open for a control month that carries no event date. Call-month entry =
     `start_idx(earliest Data_Entrega of the month)` (the D+1 open after the call, the b1 rule). Control-month entry =
     the first trading day of the month (`bisect_left(cal, date(y, m, 1))`). Both exit at the close of trading day 21.
     The abnormal return is demeaned by BOVA11 over the same window, so the different within-month entry day does not
     bias the mean (PREREG).
  3. The same-month fold. All calls of a root in one month fold to one call-month, entering at the earliest
     `Data_Entrega` (the 35 same-day multi-series collisions in event_set.json, max CSMG3 7 and SEQL3 6, each fold to
     one call-month). The stock reacts to the company, not to each debenture series.
  4. The filter order and the counters, pinned verbatim from the b1 rule the PREREG names (`SPIKE 0.15`,
     `MIN_PRESENCE 0.80`, `MIN_VOL 200_000`, `LOOKBACK 21`): entry index, then FCA ticker candidates of the entry year,
     then the liquidity filter, then the explicit end-of-calendar truncation check (`i0 + 20 >= len(cal)`, prices end
     2025-12-30), then the 15% spike or missing-price drop. The 50-floor of the verdict counts KEPT CALL-MONTHS only
     (the control rows are the null's comparison set, not the event count; PREREG). The `in_universe` lookback drops the
     first 21 trading days of 2023 uniformly across treated and control cells, so it thins the count without biasing the
     contrast.
  5. The root-to-CNPJ map comes from the 35 roots' own call rows (each root is a caller with one known full CNPJ), not
     a generic scan, because `load_fca` keys by the full CNPJ.
  The verdict is read from the returned `fish.score` dict per the PREREG rule, not from the internal `survivor` flag
  (which requires `fm_p < 0.05`, and the PREREG drops Fama-MacBeth as a gate), the E14 and X1 precedent. On-disk facts
  confirmed this run (C-012, BUILD-I1 section G): 217 J9 roots, IPE 2022-2026 (236,805 rows, 147 listed call events,
  35 roots, 88 company-day events), `b1/px_acn.parquet` 749 days 2023-01-02..2025-12-30 with BOVA11 present, FCA
  2023-2025 present. No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. No `fish.score` ran
  and no signal joined a return. The 6-hour agent-work cap started at the PREREG signature (2026-11-18T03:15:01Z). Next:
  `i1/build_i1.py` (build and verify the panel, no `fish.score`), then the single scored run, then the mandatory audit.

- D-038 (agent, by delegation) T-013 I1 panel built and verified; scoring deferred to the next step. Wrote
  `BASE/i1/build_i1.py` (BUILD-I1 sections B, C, D) and ran it. It builds the treatment-and-control monthly panel and
  the 21-day abnormal returns, calls NO `fish.score`, and reads NO holdout. Output `i1/events_i1.csv` (1,260 cells,
  `drop_reason` set on the non-scoreable) and `i1/build_i1_counts.json`. The build follows the frozen PREREG-I1
  (aff8b29a) and the dated BUILD-I1.md verbatim; it is not a protocol decision. Three points are logged for the record,
  all by the rule "protect the evidence":
  1. The one construction risk, verified before trusting it (C-012). BUILD-I1 items 7 and 13 key `load_fca` by the
     IPE call-row CNPJ, which assumes the IPE `CNPJ_Companhia` string format matches the FCA `CNPJ_Companhia` format.
     A mismatch would make every ticker join fail silently (all cells drop "no FCA listing"). Checked on disk: all 35
     effective roots carry exactly one full CNPJ, and each IPE CNPJ string is present verbatim as an FCA key (35 hits,
     0 miss, e.g. SBSP3 `43.776.517/0001-80` in both). So item 7/13 joins correctly and needs no deviation. The FCA
     year uses the entry trading day `cal[i0].year` and the start filter uses `cal[i0]`, as BUILD-I1 item 13 pins (the
     one place I1 differs from the E14 build, which used the event date). Faithful to the frozen construction.
  2. One diagnostic-only correction, made pre-result. The first run's hand-check field conflated protocols with
     distinct call-days (it listed one entry per protocol and labelled the count `n_days`). Relabelled to
     `distinct_call_days` + `n_protocols_in_month` and re-ran. This touches only the verification JSON, never the panel,
     the counters, the reconciliation or the CSV (every headline number is bit-for-bit identical across the two runs).
     No `fish.score` had run, so no result could steer the change. It is not a LESSON 21 spec change.
  3. The build results (a count, not a verdict; the verdict is the scored run). Reconciliation against the independently
     run `event_set.json` is all-pass (147 listed call protocol-events -> 88 distinct company-days -> 68 distinct
     (root, month) call-months; 59 same-day protocols folded, 20 same-month call-days folded). The 1,260-cell grid
     (35 roots x 36 months) splits into 68 call-month cells and 1,192 control-month cells. After the fixed filter order
     991 cells are scoreable (52 kept call-months, 939 kept control-months); drops: liquidity 68, no-FCA-listing 72,
     no-candidate-share 6, end-of-calendar 32, spike-or-missing-price 91, no-trading-day 0, BOVA11-missing 0. The 50
     kept-call-month floor is met (52; by year 2023 8 / 2024 20 / 2025 24, so `years_same_sign` is testable). Every
     (root, month) key is unique across the panel and the scoreable rows (the assertions pass; `fish.block_p` will not
     raise, LESSON 13). Hand-checked end to end: SEQL3 2025-04 (six protocols on 2025-04-16 fold to one call-month,
     entry 2025-04-17 D+1 after the call), SEQL3 2025-12 and CSMG3 2025-12 (fold then drop on the end-of-calendar
     truncation), SBSP3 2024-03 (two distinct call-days 03-20/03-21 from three protocols, entry 2024-03-21 D+1), and a
     SEQL3 control month 2023-04 (entry the first trading day 2023-04-03).
  Decision: do NOT call `fish.score` in the same step that built the panel. The single scored run is the next step
  (`i1/score_i1.py`). Reasons, the D-023 (E14) precedent and BUILD-I1 item I.1: the ledger write is one-shot and
  irreversible (rule 5), scoring in the build's own context invites confirmation bias, and the one-step cadence keeps
  build and score separate. Verified: 0 rows touching `I1` in `fishing/ledger.csv` (145 rows total, unchanged), and
  `b2/px_acn_holdout.parquet` mtime is 2026-11-05 (untouched). No frozen PREREG, SURVIVORS entry, search ledger row, or
  holdout was touched.

## 2026-11-18 (cont.)

- D-039 (agent, by delegation) T-013 I1 scored search run, its verdict and disposition. Wrote `i1/score_i1.py` and
  called `fish.score(name="I1-primary", family="I1", returns="price-only")` once. One new ledger row (991 kept cells:
  52 call-months, 939 control-months; 35 companies, 34 months). The 2021-2022 holdout was not read. Files:
  `i1/score_i1.py`, `i1/results_i1.json`, `i1/RESULTS-I1.md`.
  VERDICT FAIL by BUILD-I1 item 19, pending the mandatory fresh-context audit (rule 6, the next step). The run has 52
  kept call-months (>= 50) and p_block 0.1984, and a FAIL needs at least 50 call-months and p_block >= 0.05. PASS is
  out on three of five conditions: p_block 0.1984 is not below 0.01, the rho sign is not the same in all three years
  (2023 +0.0948, 2024 -0.0687, 2025 +0.0708, so `years_same_sign` False), and the near-zero rho (0.0255) does not hold
  away from the top company (leave-top-out 0.0064, top company SEQL3). The stratified null p_block_strat 0.5012 agrees
  with the primary: both are far from significance, the LESSON 14 balance the control-month design gives.
  Decision, by the rule "protect the evidence":
  1. Record the run as it ran and do not tune after it (rule 7, LESSON 21). The report-only reads (section F) describe
     the FAIL. They never re-pick a primary.
  2. No holdout opens (hard constraint 1). The verdict is not a PASS, a FAIL mints no survivor, and no trade or holdout
     follows. `b2/px_acn_holdout.parquet` mtime unchanged (2026-11-05).
  3. The honest read of the report-only breakdowns. The mean 21-day call-month abnormal is negative (-0.0415, sign test
     33 of 52 negative, p 0.0704), the direction the mechanism predicts. But it is NOT a clean event effect: the
     120-day date placebo is also negative (-0.0251, LESSONS 4 and 15), so the call-months sit in names that already
     drift down, and the drift concentrates in the distressed subset (8 call-months mean -0.1647 vs 44 rest -0.0191),
     the routine-versus-distress confound the PREREG disclosed. So a broad "any debenture-holder meeting call" signal
     across the effective universe is not a tradeable timing signal. A narrower distress-only or routine-excluded test
     is a NEW pre-registered test, not a re-read of this one.
  4. The next step is the mandatory fresh-context audit (rule 6) over the pinned `i1/` files, before the
     `research/INDEX.md` entry (BUILD-I1 item I.3). `RESULTS-I1.md` is updated with the audit result at that step (the
     E14 and X1 precedent).
  No frozen PREREG, SURVIVORS entry, prior ledger row, or holdout was touched. One new ledger row was appended through
  `fish.score` (allowed, rule 3 and 5). `fish.py` was not changed.

- D-040 (agent, by delegation) T-013 I1 mandatory fresh-context audit (AGENTS rule 6), round 1, result and disposition.
  Pinned the six audited `i1/` files by sha256 (`audit-i1/r1/SHAS.txt`: score_i1.py, build_i1.py, events_i1.csv,
  results_i1.json, BUILD-I1.md, build_i1_counts.json), verified all intact before and after, then ran four fresh-context
  auditors on the canonical axes read verbatim (correctness from the audit-convergence skill, plus `quant-harness/axes/`
  look-ahead, stats-validity, blind-replication) and a false-positive evaluator. Each was barred from the locked
  2021-2022 holdout and from writing outside its scratch dir. Recorded
  `audit-ledger record keranos-i1-debenture 1 --real 2 --latent 1 --fp 1 --repo .../i1 --budget 3` (rounds=1 budget=3
  clean_streak=0 latent_total=1 state=CONTINUE; scoped to `i1/` because the BASE scope is held by the prior
  keranos-x1/keranos-e14 audits, the X2 precedent). Files: `audit-i1/r1/{correctness,lookahead,stats,blind}/FINDINGS.md`,
  `audit-i1/r1/fp/EVAL.md`, `audit-i1/r1/SHAS.txt`, and the recompute scripts beside each FINDINGS.md.
  Correctness ZERO and blind ZERO: both independently reproduced every verdict-driving number bit for bit (rho 0.0255,
  p_block 0.1984, p_block_strat 0.5012, the by-year signs, leave-top-out 0.0064, 52 kept call-months), and the item-19
  FAIL branch re-derives (52 >= 50 AND p_block 0.1984 >= 0.05). The false-positive evaluator ruled REAL 2 / LATENT 1 /
  FALSE-POSITIVE 1. No finding changes the FAIL verdict.
  - FALSE-POSITIVE: the blind ticker-source ambiguity (j9 root-to-ticker map vs the CVM FCA valor-mobiliario file). The
    code uses FCA, the b1 rule the PREREG pins; the verdict is invariant (FAIL both ways, 51 vs 52 call-months).
  - REAL, LOW, verdict-neutral (look-ahead F1): 33 of 52 kept call-months share calendar days with a same-root
    control-month window under the opposite signal label. It pulls rho toward zero; the pre-registered company-block
    null prices the dependence. It suppresses, it does not inflate.
  - REAL, MEDIUM, verdict-neutral (look-ahead F2): the reused b1 15% spike guard drops a cell on a move above 15% inside
    the 21-day window (a keep/drop not available at entry), 2.22x more often on call-months than control-months (11/63
    vs 80/1019). Restoring the dropped cells (spike=False) moves rho 0.0255 to 0.0417 and p_block 0.1984 to 0.1009,
    n_call 52 to 62, still FAIL; and the re-added cells carry genuine uncorrected corporate-action returns (mean about
    +133%), which the guard legitimately removes, so the look-ahead is exonerating here and would matter only had the
    test passed.
  - LATENT, LOW, FAIL-strengthening (stats S-1): the pre-registered primary null `fish.block_p` is off-centre on this
    unbalanced panel (every one of 2000 permutation draws is smaller than the observed 991 rows, null mean -0.0037, the
    LESSON 14 trap), while the same-size null `fish.block_p_stratified` has null mean +0.0253, about equal to the
    observed rho 0.0255, so the statistic sits at the 50th percentile (p 0.5012). This contradicts the
    "near-balanced / nulls almost agree / off-centre risk removed by construction" text in the frozen `BUILD-I1.md`, the
    frozen PREREG and the `score_i1.py` docstring. For I1 the off-centre bias only flatters the result, so the honest
    null makes the no-effect call MORE decisive and the FAIL more robust. It is a LATENT harness risk, not an I1-result
    issue: pre-committing to the off-centre `block_p` as the primary on a future bar-crossing run could flatter it toward
    a false PASS.
  Decision, by the rule "protect the evidence":
  1. Do NOT fix the null, re-run, and adopt a different p. That is tuning after a result (rule 7, LESSON 21), and here
     the honest null (p 0.5012) is even further from significance. The DESIGN-literal result stays as run. The S-1
     off-centre finding and the two look-ahead findings are recorded as dated post-freeze findings in `i1/RESULTS-I1.md`.
  2. Do NOT edit the frozen PREREG or BUILD-I1 to correct the "near-balanced" justification. A frozen artifact stays
     frozen; the empirical contradiction is recorded in RESULTS, not written back (the LESSON 21 and D-002/D-018
     discipline). The stratified null is already reported and agrees, so the verdict is robust either way.
  3. S-1 is carried as a FUTURE harness fix (a new, non-result-driven change, not a patch to this run): read a near-bar
     verdict off `p_block_strat`, or make a same-size stratified null the default primary, with a candidate lesson beside
     LESSON 14 (the off-centre-null trap recurs on any unbalanced panel, not only the E14 sparse one). C-031 class:
     framework finding, destination named.
  4. The verdict stays FAIL / no survivor / holdout locked, now audit-confirmed robust. Recorded in `research/INDEX.md`.
     No holdout opens (hard constraint 1).
  5. Close the audit at round 1. Two consecutive clean rounds (CONVERGED) are unreachable for this frozen FAIL run: the
     two REAL findings are behaviors of the frozen, reused b1 window helper that cannot change without re-running, so a
     round 2 on the unchanged artifacts re-finds them, and I1 is already FAIL with no trade. A budget extension
     (rounds 2-3) stays the operator's call (C-097). This mirrors D-003 (X2) and D-018 (X1).
  No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. The audit-ledger record is the audit
  round counter, not a search ledger. Verified this run (C-012): still exactly one I1 ledger row, holdout mtime
  unchanged 2026-11-05, all six audited shas OK.

- D-041 (agent, by delegation) P-001 next thesis pick: I6, a late annual financial-statement (DFP) delivery as a
  distress-timing event. This opens the new task T-014. First, the delegated status flip: T-013 (I1) closed in the
  prior run (2026-11-18b, D-040), so the one-thesis slot is free and no scored agent task is ready (T-008 and T-009 are
  blocked until 2027-01-15, T-005 is owner: operator). P-001 was "holding" only because I1 was in flight. That gate has
  cleared, and this is the first run AFTER the run that closed I1, so the "do not start P-001 in the same run that closes
  I1" guard (T-013 and P-001 "next") is satisfied. P-001 is now ready. The P-001 rule is "pick the idea with the clearest
  economic mechanism and the cheapest clean data". I pick I6 from the 2026-11 signal catalog.
  The event is a late delivery of the annual financial statements (CATEG_DOC "DFP", VERSAO 1), observed as of the
  regulatory delivery deadline. The test asks whether the event predicts the stock's forward abnormal return against
  BOVA11 over a short horizon, one-sided negative, small and mid caps.
  Decision, by the rule "protect the evidence" and the two P-001 criteria:
  1. Mechanism. A late annual financial statement is a clean, directional "the market learns the stress later" event: it
     signals financial distress, an auditor dispute, or an internal-control problem (the late-filer underperformance
     literature, for example Alford, Jones and Zmijewski 1994; Bartov and Konchitchki on reporting delay). The sign is
     clean (late is bad), unlike I10 (a burst of fato relevante, direction ambiguous) or I11 (dilution, two-sided). It is
     a distinct channel from every prior thesis: not the tax-debt or insider family (B1, B2, J9, X1, K), not the
     debenture-meeting call (I1), and not the restatement-severity event (E14).
  2. Cheapest clean data. The full event specification lives in the STRUCTURED DFP index fields
     (CNPJ_CIA, DT_REFER, VERSAO, CATEG_DOC, DT_RECEB). Lateness is computable with zero text: the delivery date DT_RECEB
     against the regulatory deadline. It needs no PDF parse and no free-text match, so it respects rule 8 and LESSON 11
     and avoids the C-068 keyword-match trap. Confirmed on disk this run (C-012, signal-side only, no return joined): the
     DFP index CSV is inside each annual zip at deep-research/raw/dfp/dfp_cia_aberta_YYYY.zip for 2021-2026 (and 2019-2020
     in x2/holdout-raw), header CNPJ_CIA;DT_REFER;VERSAO;DENOM_CIA;CD_CVM;CATEG_DOC;ID_DOC;DT_RECEB;LINK_DOC. This is the
     reachable form of the DFP index that E14 D-020 recorded as absent as a standalone file. The return and BOVA11
     infrastructure (b1/px_acn.parquet, the 217 J9 listed roots, the locked 2021-2022 holdout) is the validated
     E14/I1/B1 pipeline. No operator download is needed for the search.
  3. Right shape, and the density is workable. It is a dated timing event, not a persistent cross-sectional level, so it
     is tested as an event (LESSONS 12, 15). Late-filing propensity is partly a chronic company trait, so the test must
     be a within-company timing read (a firm's on-time years as control), the I1 treatment-and-control design, to dodge
     the trait trap. Verified on disk this run (C-012, signal-side only, no return joined): across all CVM companies,
     December fiscal year, VERSAO 1, the count delivered after a rough FY-end+3-month deadline is 45 (FY2022), 86 (FY2023)
     and 49 (FY2024). These three cohorts are the ones whose late delivery lands in the 2023-2025 price window. After the
     217-listed-root restriction and the b1 liquidity filter the kept count will be smaller (an estimate to resolve at the
     event-set step, not a verified figure), but the all-company base is denser than E14's 58 scoreable events and
     comparable to I1's 88, so the company-block null should have real power and not repeat E14's degenerate sparse null.
  Alternatives weighed and rejected, all on the two P-001 criteria:
  - I5 (a fato relevante announcing a delayed filing): the same mechanism, but identifying the announcement needs a
     free-text classification of the FR subject or body (C-068, a document parse). I6 is the structured proxy for the
     same phenomenon and is strictly cleaner data. Rejected on the "cheapest clean data" criterion.
  - I9 (rating downgrade) and I3 (auditor change excluding rotation): clean mechanisms, but both need the content of the
     filed report or the substitution justification (PDF or free text, C-068). Rejected: dirtier data.
  - I10 (burst of fato relevante filings): dense and purely structured (a count from IPE Categoria), but the direction is
     ambiguous and the mechanism is vague (activity, not a specific distress channel). Rejected on "clearest mechanism".
  - I11 (dilution, private capital increase by RCA): structured (the IPE Tipo already used as X1 F5) and dated, but the
     sign is genuinely two-sided (growth capital, controller backstop, or distress dilution). Rejected on "clearest
     mechanism".
  - I2 (AGD calls whose subject lists a waiver or covenant change): the distressed subset of I1, which I1 already found
     to be the only part with drift but concentrated (SEQL3). It needs the Assunto free text (C-068) and repeats I1's
     failed mechanism. Rejected: dirtier data and a redundant, already-failed channel.
  - I12, I7, J9/K1/J10, FRE-11/M6 and the E-group: already weighed and rejected in D-019 and D-026 (PDF-gated sign,
     weak drift premise, the known B2 company-trait failure mode, a point-in-time mirror build, or an archived-version
     dependency). Unchanged here.
  Confounds and the one load-bearing design question, to pin in the event-set and the pre-registration (not decided now):
  (a) The event date. The regulatory deadline (when lateness becomes observable from the structured index, point-in-time
      clean) isolates the lateness signal, while the actual late delivery date DT_RECEB confounds with the earnings
      content released that day. The event-set step decides this with evidence and names it in the PREREG.
  (b) The exact deadline rule (RCVM 80 art. 28, the earlier of FY-end plus three months and the AGO-convocation date),
      and the non-December fiscal-year handling. The 3-month proxy used for the density probe is not the frozen rule.
  (c) A possible extension to late quarterly ITR delivery (deadline 45 days after quarter end, the ITR index already on
      disk at cvm-cache/itr) for density, decided at the event-set step, not assumed.
  (d) The sign is one-sided negative (late is bad), with the disclosed ambiguity that some delays are benign (an AGO
      rescheduling), the same honest framing E14 used for its sign and I1 for its routine-vs-distress confound.
  This puts exactly one new thesis in flight (T-014), so the one-thesis rule holds. No data was joined with returns this
  step. No fish.score call ran. No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched (only the
  signal-side DFP index and the catalog were read; holdout mtime unchanged 2026-11-05). Next: T-014 verifies the event
  set on disk (signal-side only, no join), then writes and signs PREREG-I6 before any join.

- D-042 (agent, by delegation) T-014 I6 event-set gate: DROP. Wrote and ran `BASE/i6/characterize_events.py` and
  `BASE/i6/EVENT-SET.md` (signal side only, no return joined, no fish.score, no prereg signed, holdout mtime unchanged
  2026-11-05). The event-set step resolved the D-041 design choices with the on-disk evidence and reached the verdict
  that the thesis is untestable with power at the available priced universe.
  Evidence (DFP index inside deep-research/raw/dfp/dfp_cia_aberta_YYYY.zip, cohorts FY2022/FY2023/FY2024):
  all CVM December-FY late cells = 178 (per cohort 45/85/48, reconciles with the D-041 density probe). Restricted to
  the 217 J9 priced roots (the only small/mid universe with returns on disk, the E14/I1 constraint), the late treatment
  set is only 21 cells over 3 cohorts (5/9/7), from 14 distinct firms, concentrated (top-5 share 57%). The within-company
  read, the one estimator that defends against the company-trait trap (LESSONS 12, 15), rests on 11 firms with both a
  late and an on-time cohort, 12 late cells. The deadline-dated design puts the 21 cells on 3 dates; the DT_RECEB-dated
  design spreads them over 14 months.
  Resolved design choices, by the rule "protect the evidence":
  (a) Event date = the regulatory deadline (DT_REFER + 3 months), not DT_RECEB. The deadline isolates lateness from the
      earnings content and is point-in-time clean. DT_RECEB confounds lateness with the financial results of the day.
      Report-only alternative.
  (b) Deadline = RCVM 80 art. 28 outer bound (DT_REFER + 3 months). The AGO-earlier clause is not in structured data and
      can only tighten the deadline, so "past the 3-month bound" is unambiguously late, and a firm on-time vs the bound
      but late vs an earlier AGO falls into the control (conservative, biases toward the null). Restrict to December
      fiscal year: it loses zero late listed cells (all 21 are December-FY) and gives a clean fixed-seasonal reference.
  (c) Do NOT extend to the late quarterly ITR for density. A late quarterly ITR (45-day deadline) is a weaker, clerical,
      materially different event. Mixing two deadlines and two events to reach a count floor is a construct-validity
      hazard (the count would drive the construct, the LESSON 9 / C-068 spirit). A late-quarterly signal, if worth
      testing, is its own pre-registered thesis.
  (d) Universe = the 217 J9 roots, December fiscal year. The (root, event_date) key is naturally unique (0 LESSON 13
      collisions on the 21 late cells). The restriction is forced by the priced data on disk, not chosen.
  (e) One-sided negative sign, benign-delay ambiguity disclosed (an auditor-scheduling or clerical delay is not
      distress, and the reason lives only in the PDF, which rule 8 keeps out).
  Verdict DROP, reasons: (1) 21 treatment cells (12 with a within-company contrast) sit far below the class-standard
  50-event floor (I1/E14/X1), so a scored run is pre-determined INCONCLUSIVE-by-floor and cannot open the holdout; (2)
  the trusted within-company estimator is unpowered (12 cells) and the only powered estimator is the company-trait trap
  the harness keeps hitting; (3) no honest rescue at the available data (the universe cannot be widened without new
  price data or the locked holdout, and the ITR extension tests a different thesis). Dropping here protects the evidence
  and the effort and avoids minting a 21-cell artifact whose strong-looking statistics would invite later misreading.
  Alternative weighed and rejected: run it anyway and record INCONCLUSIVE (the X1/E14 run-and-record norm). Rejected for
  I6 because, unlike X1, the owner did not ask this question (D-014's tipping factor is absent), the standalone value is
  already captured by EVENT-SET.md + event_set.json, and the within-company defense is too thin to resolve the trap.
  The one-thesis slot is now free. Do NOT pick a new P-001 thesis in this run (the one-step cadence, the T-012/T-013
  precedent). No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched.

## 2026-11-19

- D-043 (agent, by delegation) P-001 next thesis pick: I12, a blockholder relevant-participation crossing (CVM art.
  12) as a short-horizon post-event drift signal. The idea queue asks for the idea with the clearest economic
  mechanism and the cheapest clean data. I pick I12 from the 2026-11 signal catalog (family I, catalog top-15 rank 6).
  The event is a CVM IPE row with Tipo "Aquisição/Alienação de Participação Acionária (art. 12 da Instr. CVM nº 358)",
  dated at its Data_Entrega. The test asks whether the event predicts the stock's forward abnormal return against
  BOVA11 over a short horizon (post-event drift), small and mid caps.
  Decision, by the rule "protect the evidence" and the two P-001 criteria:
  1. Mechanism. An art. 12 declaration is filed when a holder crosses a 5% band up (acquisition) or down (sell-down).
     A blockholder reducing a relevant stake is informed selling and an acquisition is informed buying. This is the
     classic blockholder / 13D informed-trading class (Brav, Jiang, Partnoy, Thomas 2008 on activist stakes; the
     general informed-blockholder literature). The event is discrete and dated, so the tradeable form in this thinly
     covered universe is post-event drift, the same shape as F1, B1, B2, X2, E14, I1. It is a signed signal, which is
     a strength over I1 (I1's call had no direction and mixed routine and distress).
  2. Cheapest clean data, and the direction is STRUCTURED. Verified on disk this run (C-012, signal-side only, no
     return joined, no fish.score): the IPE index (cvm-cache/ipe/ipe_cia_aberta_2022..2026.csv) carries 1,595 art. 12
     rows at the 217 J9 listed roots over the 2023-2025 price window. The direction lives in the structured Especie
     enum, not free text and not the PDF: 855 "Declaração de Aquisição de Participação Acionária Relevante - Art.12"
     and 740 "Declaração de Alienação de Participação Acionária Relevante - Art.12, §4º". So the buy/sell split is a
     controlled vocabulary, which is the C-068 / LESSON 9 remedy (read the structured field, never a free-text word
     match) and satisfies rule 8 natively (no document parse). 1,595 is far denser than E14's 58 and I1's 88, so the
     company-block null will be powered. The price + BOVA11 infrastructure is on disk. No operator download is needed
     for the search.
  3. It is a timing event, not a persistent level, so it is not the B1/B2/J9/X1 company-trait failure mode (LESSONS
     12, 15). The prereg will still carry the I1 defense: key by (root, event_date), dedup same-day filings (LESSON
     13), use a within-company treatment-and-control read as the primary with a company-block null, and a
     leave-one-company-out plus a date placebo (LESSONS 4, 15). This is not a re-run of B1: B1 used the art. 11
     monthly insider/controller forms (VLMO); art. 12 captures any external blockholder (funds, activist stakes)
     crossing a 5% band, a different form and a different population.
  4. Why not the alternatives. I7/D6 (first RJ/RE disclosure) has the strongest distress mechanism and a dedicated
     structured Categoria, but it is unpowered: 514 RJ/RE rows at the listed roots come from only 16 distinct firms,
     so a first-event test is about 16 events, the I6 sparsity problem. I11 (dilution, private capital increase or
     reverse split) has a strong independent mechanism (the new-issues puzzle) and is on disk (284 private
     capital-increase rows), but its core flag is X1's F5, which the X1 audit flagged as driving that result, so
     picking it now carries a snooping hazard that I12 does not. I1 (debenture-meeting call) is already done (FAIL).
     I2 (the covenant-waiver AGDEB subset) needs the meeting subject, which I1 confirmed lives only in the PDF (rule
     8 blocks it) and would be sparse. K1, J10 are the B2 company-trait family. M6, FRE-11 carry the look-ahead trap
     named in D-019.
  5. Direction choice, deferred to the prereg, named here. The sell-down (alienação) leg is the distress-relevant
     negative-drift hypothesis. Whether the primary is the sell-down leg alone, or a signed buy-minus-sell signal,
     is a prereg design choice, to be fixed before any return join. The 740-vs-855 split means both legs clear a
     reasonable floor on their own.
  This puts exactly one new thesis in flight (no other new thesis is: T-013/I1 done, T-014/I6 dropped), so the
  one-thesis rule holds. Next: a new task T-015, the I12 thesis. The next step is the signal-side event-set
  characterization (characterize_events.py + EVENT-SET.md), before any prereg and before any join of the signal with
  a return. No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched (holdout mtime unchanged
  2026-11-05, 0 I12 ledger rows, 147 ledger rows total, no fish.score ran).

## 2026-11-19

- D-044 (agent, by delegation) T-015 I12 event-set gate: PROCEED. Wrote and ran `BASE/i12/characterize_events.py` and
  `BASE/i12/EVENT-SET.md` (output `i12/event_set.json`). Signal side only: no return was joined, no `fish.score` ran, no
  prereg was signed. Verified (C-012/C-050): 0 I12 rows in `fishing/ledger.csv` (grep against the real 147-row file, the
  success-path is confirmed), holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05.
  Read all 5 IPE years (236,805 rows). The art. 12 event = `Categoria = Comunicado ao Mercado`, `Tipo = Aquisição/
  Alienação de Participação Acionária (art. 12 da Instr. CVM nº 358)`, dated at the first-delivery `Data_Entrega`
  (LESSON 20), direction from the structured `Especie` enum. All 3,304 art. 12 rows classified cleanly (0 unclassified,
  0 missing date, 0 missing protocol). Window 2023-2025, listed subset (217 J9 roots): 1,594 protocol-events -> 1,535
  deduped signed `(root, event_date, direction)` company-days (817 aquisição, 718 alienação), 181 companies, years
  balanced (517 / 540 / 537). This reconciles with the D-043 probe (1,595 rows; one 2-version aquisição protocol folds
  to one event).
  Decision, by the rule "protect the evidence": PROCEED to the pre-registration. The event set is abundant and clean
  on every axis a prior slow test failed on: density 1,535 (far above E14's 58 and I1's 88, so the company-block null is
  well powered), a clean publication date (the `Data_Referencia`-to-`Data_Entrega` lag is p50 0, the opposite of I1's
  +21-day future meeting date, so there is no LESSON 2 future-date hazard), low concentration (top-1 root 3.8%, top-5
  16.1%, against I1's top-5 42%, so the B1/B2/J9/X1 company-trait risk is the smallest of any slow test, LESSONS 12/15),
  and rich within-company coverage (135 of 181 roots carry both an aquisição and an alienação, so the trap-defense
  within-company read is well powered). Unlike I6 (dropped at this gate for 21 cells), here the powered estimator and the
  trap-defense estimator coincide, so there is no sparsity reason to drop.
  Four findings are recorded in EVENT-SET.md to shape the prereg, decided at the prereg step, not here (the one-step
  cadence separates characterization from the frozen spec):
  1. Date at `Data_Entrega` (LESSON 2), confirmed by the p50-0 lag. The tail outliers (max +3652, min -244 days) are
     `Data_Referencia` data-entry quirks and are immaterial because the event is dated at `Data_Entrega`.
  2. Two LESSON 13 collision shapes. 57 same-`(root, date, direction)` multi-protocol keys dedup to one. 42
     opposite-direction same-days (a company with both a buy and a sell declared the same day) are a signed-event
     ambiguity (the net reaction is undefined); the 1,535 signed minus 1,493 direction-agnostic company-days equals
     exactly these 42. The prereg keys `(root, event_date, direction)` and pins the 42-day rule (recommended: drop).
  3. The routine-vs-informed confound. The serial band-crossers (one root 59 crossings over three years) are passive or
     index funds rebalancing, not informed blockholders. The filer identity and reason live only in the PDF (rule 8 /
     LESSON 11 keep them out), so the structured test cannot filter routine from informed. Disclose as a limit; it
     biases toward the null (no drift), not toward a false positive. A crossing-frequency split is report-only.
  4. Concentration is low, so the company-block null stays the correct null and the prereg still requires the
     leave-one-company-out and the within-company read as robustness (X1 / B2 / I1 precedent).
  The signed estimator choice (two one-sided arms vs one pooled +1/-1 signed test) is named here and deferred to the
  prereg, to be fixed before any return join. No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was
  touched. `i12/` holds only the three new signal-side files (characterize_events.py, EVENT-SET.md, event_set.json).

- D-045 (agent, by delegation) T-015 I12 PREREG: SIGNED, and the signed-estimator design choice. Wrote and froze
  `BASE/PREREG-I12-art12-crossing-event.md` (sha256 94ebfbcbef89f0860c6298bd64eeca70f35453c85684c783eb54f347a6efa9a8,
  bytes snapshotted to `prereg_snapshots/94ebfbcb...a8.md` per LESSON 19, signature
  `PREREG-I12-art12-crossing-event.signature`, `signed_at_utc 2026-11-19T05:12:30Z`), signed before any join of the
  event with a return. Verified first (C-012/C-050): 0 I12 rows in `fishing/ledger.csv` (146 data rows, grep
  success-path confirmed), holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05, no `fish.score` ran, `i12/`
  holds only the three signal-side files. The 6 h agent-work cap starts at the signature.
  The one load-bearing design choice, deferred from D-044 and decided here before the join, is the signed estimator.
  I pin TWO ONE-SIDED ARMS, not one pooled +1/-1 signed test, each an I1-style within-company treatment-and-control
  one-sided test run once through `fish.score` (`I12-aq-primary`, treatment +1, positive drift; `I12-al-primary`,
  treatment -1 negated, negative drift). Both arms survivor-eligible. The pooled +1/-1 signed Spearman stays report-only.
  Reason, by the rule "protect the evidence":
  1. The two mechanisms are economically asymmetric. Informed selling is the cleaner negative-drift signal; a
     band-crossing acquisition is noisier because it includes routine fund accumulation. A pooled +1/-1 Spearman assumes
     the two drifts are equal and opposite and averages them, so a real effect in one arm can be masked by a null or an
     opposite effect in the other. That is a construct-validity hazard the signed field was picked to avoid.
  2. Each arm reuses a validated design (I1's within-company treatment-and-control one-sided test with a company-block
     null), not a new pooled signed estimator carrying an unchecked symmetry assumption (reuse discipline).
  3. The cost is explicit and bounded: two survivor-eligible primaries, so the program multiplicity grows by two (a
     Bonferroni context of order 0.01 x 148), carried by the strict per-arm bar p < 0.01 and the untouched holdout. If
     both arms PASS, the holdout bar divides by two.
  The second pinned choice, from D-044 Finding 2: DROP the mixed cells. 42 (root, date) days carry both an acquisition
  and a sell-down (net reaction undefined), and a (root, month) cell that mixes directions inherits the ambiguity. A
  net-ambiguous cell has an undefined expected sign, so any sign I assign is a free post-hoc choice; dropping is the
  pre-committed, assumption-free option, at a cost of a trivial slice of the 1,535 signed company-days. The control of
  both arms is the root's own quiet months (no crossing of either direction); a pure-opposite-direction month is
  excluded from the other arm so a low "control" cannot inflate the tested rho.
  Alternative weighed and rejected: the pooled +1/-1 signed test as the primary (it saves one logged try and gives one
  clean number). Rejected because it buys a single weaker test at the cost of construct validity, and reading each
  distinct mechanism on its own terms protects the evidence better than averaging them. It is kept as a report-only read.
  Verdict per arm mirrors I1/E14 (PASS p_block < 0.01, rho > 0, same sign each year, holds without the top company,
  >= 50 kept treatment-months; FAIL >= 50 kept and rho <= 0.02 or p_block >= 0.05; INCONCLUSIVE otherwise). Holdout
  opens once per PASS arm only, on a search PASS. This keeps exactly one new thesis in flight (T-015/I12, the only one).
  No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. Next (a separate run, the one-step
  cadence): `i12/BUILD-I12.md` (the construction doc, dated before any code and any join), then the two scored runs,
  then the mandatory fresh-context audit (rule 6).

- D-046 (agent, by delegation) T-015 I12 build decisions: wrote and dated `BASE/i12/BUILD-I12.md` (sha256
  96419d788696cfbcaeb3bf4eb603b033cd0df0b0bf6cc3755aed8aa1c0d4d267) before any code and before any join of a signal with
  a return. It is the `i1/BUILD-I1.md`, `e14/BUILD-E14.md`, `x1/BUILD-X1.md` and `j9/DECISIONS.md` analog. The frozen
  PREREG-I12 (D-045) fixes the two signed arms, the panel shape, the signal and the per-arm verdict, but leaves the
  construction open. This file fills it.
  Decision, by the rule "protect the evidence": freeze the construction choices now, in a separate dated file, not in
  the frozen PREREG. A choice made after the result is a spec change after the freeze (LESSON 21, rule 7). Dating them
  before the join keeps the result from reaching back into the spec. The one genuinely new construction over I1 (which
  scored a single panel) is the SIGNED two-arm panel, so this file owns it. Key choices fixed, each grounded in the data
  confirmed on disk this run:
  1. The 4-way month class and the per-arm routing (BUILD section C, items 9-10). Fold every in-window crossing of a
     root to its first-delivery `Data_Entrega`, group by `(root, month, direction)`, and classify each `(root, month)`
     cell by whether the month holds an acquisition and a sell-down: quiet (neither), pure-aq (acquisition only),
     pure-al (sell-down only), mixed (both). The acquisition arm takes a pure-aq cell as treatment (+1) and a quiet cell
     as control (0); the sell-down arm takes a pure-al cell as treatment (-1, negated so the hypothesis gives a positive
     Spearman) and a quiet cell as control (0). A quiet cell is the shared control of both arms. A pure-opposite-direction
     cell is EXCLUDED from the other arm (a pure-al cell is the sell-down arm's treatment, so using it as an acquisition
     control would inflate the acquisition rho; symmetric for the acquisition arm), per the PREREG. A MIXED cell is
     DROPPED from both arms (net-ambiguous, undefined expected sign), per the PREREG mixed-month rule; the dropped-mixed
     count is resolved at build (the 42 opposite-direction same-days are a lower bound, because a month can also mix
     across two days).
  2. The same-month same-direction crossing-day fold (item 11): all acquisitions of a root in one month fold to its one
     pure-aq cell and all sell-downs to its one pure-al cell, entry at the EARLIEST qualifying-direction `Data_Entrega`,
     so the position enters once per direction per month (the stock reacts to the company, not to each filing). The 57
     same-`(root, date, direction)` multi-protocol collisions and any same-direction cross-day crossings fold here.
  3. The entry and exit and the filter order (section D, items 12-16) reuse the I1 items verbatim: treated-cell entry =
     D+1 open after the arm-direction earliest `Data_Entrega`; control-cell entry = the first trading day of the month;
     exit at the close of day 21; the b1 filter order entry -> FCA ticker -> liquidity (`MIN_PRESENCE 0.80`,
     `MIN_VOL 200_000`, `LOOKBACK 21`) -> explicit end-of-calendar truncation at 2025-12-30 -> 15% spike or missing
     price. The only I12 difference is the arm-direction earliest `Data_Entrega` on a treated cell. All missing-input
     counters are named.
  4. Two `fish.score` calls (section E, items 18-19), one per arm (`I12-aq-primary`, `I12-al-primary`), each run once,
     each survivor-eligible, each verdict read from the returned dict (not the `survivor` flag, because FM is dropped).
     Per-arm (root, month) key uniqueness is asserted before scoring (a cell is an arm's treatment, or a control, or
     excluded, never two at once), so `fish.block_p` will not raise (LESSON 13). The pooled signed Spearman is
     report-only (item 22), never a survivor.
  Verified this run (C-012/C-050): 217 J9 roots; `b1/px_acn.parquet` 264,587 rows over 2023-01-02..2025-12-30 (749
  days, BOVA11 749 rows, 498 codes); calendar 749 days; FCA 2023-2025 present; the CNPJ registry present. 0 I12 rows in
  `fishing/ledger.csv` (146 data rows, grep success-path confirmed), holdout `b2/px_acn_holdout.parquet` mtime unchanged
  2026-11-05, no `fish.score` ran, `i12/` holds only the three signal-side files plus BUILD-I12.md. No frozen PREREG,
  SURVIVORS entry, search ledger row, or holdout was touched. Next (a separate run, the one-step cadence):
  `i12/build_i12.py` (the two-arm panel and the 21-day abnormal returns, no `fish.score`, no holdout read), verified,
  then the two scored runs, then the mandatory fresh-context audit (rule 6).

- D-047 (agent, by delegation) T-015 I12 scored search run, both arms, and the reading. Wrote `i12/score_i12.py` and
  ran it once, which called `fish.score` twice, one per arm, each appending one row to `fishing/ledger.csv` (the two I12
  rows, `I12-aq-primary` 4,811 cells and `I12-al-primary` 4,733 cells). The 2021-2022 holdout was not read (mtime
  unchanged 2026-11-05, verified C-012/C-050 before and after). The verdict is read per arm from the returned dict
  (BUILD-I12 item 19), not the `fish.score` survivor flag (FM dropped). Files: `i12/score_i12.py`,
  `i12/results_i12.json`, `i12/RESULTS-I12.md`. VERDICT (pending the mandatory fresh-context audit, the next step):
  - I12-aq-primary (acquisition arm): INCONCLUSIVE. 390 kept pure-aq treatment-months (floor met), rho 0.0269,
    `p_block` 0.0435, `p_block_strat` 0.1374, years same sign (all three weakly positive), rho without top 0.0237.
    `p_block` 0.0435 is above the strict 0.01 PASS bar, so not a survivor; rho 0.0269 > 0.02 and `p_block` < 0.05, so
    not a FAIL. The middle zone is INCONCLUSIVE.
  - I12-al-primary (sell-down arm): FAIL. 312 kept pure-al treatment-months (floor met), rho 0.0108, `p_block` 0.1004
    (>= 0.05, so FAIL by item 19), years NOT same sign (2024 negative), rho without top 0.0022.
  Reading, by the rule "protect the evidence":
  1. Record the run as it ran. No tuning after the result (rule 7, LESSON 21). Two `fish.score` calls, two ledger rows,
     the mechanical item-19 verdict over the returned numbers.
  2. Neither arm survives. No holdout opens (hard constraint 1). The acquisition arm's weak panel rho is not backed by a
     positive event-localized drift: the report-only event study is flat (mean -0.0029, sign p 0.0946) and the 120-day
     date placebo is MORE negative (-0.0255), so the rho reflects the quiet months sitting even lower, a relative level
     difference, not a positive reaction (LESSONS 4, 15). The stratified null (0.1374) is weaker than the primary.
  3. The one striking number, the sell-down raw event drift (-0.0196, sign p 0.0008), is a company-level and
     routine-crossing effect, not a within-company timing signal: the within-company split has the WRONG sign
     (+0.0014), the 120-day placebo is almost as negative (-0.0183), and the six serial band-crossers (passive-fund
     rebalancers) carry it (-0.0915 vs -0.0117 for the rest). This is exactly the B1 / B2 / J9 / X1 company-trait trap
     and the routine-versus-informed confound the PREREG named in its Limits. The signed art. 12 crossing is not a
     tradeable 21-day timing signal in this universe.
  4. The pooled signed Spearman stays report-only (rho 0.0271, `p_block` 0.0160 but `p_block_strat` 0.3293, an
     eight-fold divergence, the LESSON 14 off-centre warning), never promoted to the holdout.
  5. Do NOT record the result in `research/INDEX.md` yet, and do NOT run the audit in the same step that scored (the
     one-step build/score/audit cadence, D-023/D-038, and the E14/I1/X1 precedent: fresh-context, not same-context).
     The mandatory fresh-context audit (rule 6) is the next step.
  No frozen PREREG, SURVIVORS entry, prior ledger row, or holdout was touched. Two new ledger rows were appended
  (allowed, rule 3/5). The 6 h agent-work cap continues from the PREREG signature (2026-11-19T05:12:30Z).

- D-048 (agent, by delegation) T-015 I12 mandatory fresh-context audit (AGENTS rule 6), round 1, result and
  disposition. Pinned the eight audited `i12/` files by sha256 first (`audit-i12/r1/SHAS.txt`, all verified intact
  before and after), then ran four fresh-context auditors on the canonical axes read verbatim (correctness from the
  audit-convergence skill, plus `quant-harness/axes/` look-ahead, stats-validity, blind-replication) and a
  false-positive evaluator, each barred from the locked 2021-2022 holdout and from writing outside its scratch dir.
  Recorded `audit-ledger record keranos-i12-art12 1 --real 1 --latent 1 --fp 1 --repo .../i12 --budget 3` (rounds=1
  budget=3 clean_streak=0 latent_total=1 state=CONTINUE; scoped to `i12/`, the X2/E14/X1/I1 precedent). Files:
  `audit-i12/r1/{correctness,lookahead,stats,blind}/FINDINGS.md`, `audit-i12/r1/fp/EVAL.md`, `audit-i12/r1/SHAS.txt`.
  Correctness ZERO, look-ahead ZERO and blind-replication ZERO. Correctness and blind independently reproduced every
  verdict-driving number bit for bit (rho, p_block, p_block_strat, years_same_sign, rho_without_top, the counts, two
  window returns straight from the parquet, and the item-19 branch); the blind rebuild from the PREREG text alone
  matched both arms cell for cell (0 only-mine, 0 only-theirs, 0 signal mismatch, max abnormal-return |diff| 0.000).
  Look-ahead found treated entry is strictly D+1 open after the public filing (0 of 702 same-day or earlier),
  `Data_Referencia` never used for entry (p50 lag 0), direction from the structured first-delivery enum, 0 future
  tickers, 0 quiet controls with a within-month crossing; one INFO (serial-crosser window overlap) filed as INFO, not
  a finding. The false-positive evaluator adjudicated the three candidates REAL 1 / LATENT 1 / FALSE-POSITIVE 1, NONE
  verdict-changing.
  The one REAL finding (stats F1): the `i12/score_i12.py` module docstring claimed the company-block null is
  well-centred for both arms. The audit measured the null means (acquisition -0.0007 well-centred, sell-down -0.0105
  and the report-only pooled -0.0070 both below zero, anti-conservative) — the LESSON 14 off-centre-null class (the I1
  round-1 latent finding S-1).
  The one LATENT finding (stats F2): the as-run acquisition p_block 0.0435 is fragile (dropping the `Comércio` sector
  gives 0.0085, under the 0.01 bar; dropping the six serial band-crossers gives 0.0790), but the frozen PREREG
  pre-registers no sector exclusion, so the sub-0.01 route is a post-hoc drop that rule 7 forbids, and the valid
  pre-registered all-sector result (0.0435) misses the bar.
  The one FALSE-POSITIVE: the look-ahead INFO, which restates the PREREG-disclosed routine-versus-informed confound,
  does not bias `fish.block_p`, and inflates a non-survivor.
  Decision, by the rule "protect the evidence":
  1. Fix the REAL finding as a DOCUMENTATION correction, not a re-run. The docstring is corrected to state the null
     centring accurately (acquisition well-centred so its p_block is trustworthy; sell-down and pooled sit below zero,
     anti-conservative, so the stratified null and the within-company split are the arbiters there). `score_i12.py`
     sha256 moves e34ca143 -> 0d18af74, documentation only, no computed number and no verdict changed, syntax
     re-parsed clean. This mirrors the E14 round-1 F-A fix (D-025). Do NOT re-run `fish.score` with a re-centred null
     to adopt a different p: that is tuning after a result (rule 7, LESSON 21), and the correction would only weaken a
     non-survivor.
  2. Record the LATENT finding, do not act on it. Dropping a sector to clear 0.01 is the exact rule-7 violation; the
     DESIGN-literal all-sector 0.0435 stands. It reinforces the INCONCLUSIVE verdict.
  3. Neither finding changes the verdict. The acquisition arm (the only arm in the live zone) uses the well-centred
     null, so its INCONCLUSIVE is unaffected; the sell-down arm stays FAIL; no arm nears the p_block < 0.01 PASS bar
     under any valid null or multiplicity correction (146 prior logged tries; Bonferroni context leaves the nominal
     0.0435 adjusted ~1.0). The threat-model error — an invalid null opening the locked holdout — is not realized. The
     holdout is NOT opened (hard constraint 1): neither arm is a PASS. Verified (C-012/C-050): the holdout mtime is
     unchanged (2026-11-05) and exactly two I12 ledger rows exist (149 total).
  4. Close the audit at round 1. The test is already a non-survivor (INCONCLUSIVE + FAIL) with no trade and no holdout
     need, so two consecutive clean rounds (CONVERGED) are not worth the budget (the D-003/D-018/D-025/D-040
     precedent). A budget extension stays the operator's call (C-097). The one REAL finding is a fixed documentation
     inaccuracy and the one LATENT finding is a disclosed sensitivity, so a round 2 would re-audit unchanged numbers.
  5. Folded the audit into `i12/RESULTS-I12.md` (dated audit section, verdict header now "audit-confirmed round 1"),
     and recorded the I12 row in `research/INDEX.md` (append-only, all prior rows preserved; BULLDOZE_OK=1 used for the
     additive append because the index carries uncommitted prior-session research rows between the 19h scheduled
     commits, the T-004 precedent). Did NOT edit the frozen PREREG, the frozen snapshot, the dated BUILD-I12,
     any prior ledger row, or any SURVIVORS entry.
  The one-thesis slot is now free. The next ready agent task is the P-001 idea queue (do NOT start it in the same run
  that closed I12, the one-step cadence). A candidate FUTURE harness fix (a new, non-result-driven change, not a patch
  to this run), the same one the I1 audit raised: make a same-size stratified null the default company-block null on an
  unbalanced panel, or read near-bar verdicts off `p_block_strat`, with a candidate lesson beside LESSON 14.

## 2026-11-20

- D-049 (agent, by delegation) P-001 next thesis pick: T-016, the accruals anomaly (catalog E-family). The one-thesis
  slot came free when T-015 (I12) closed on 2026-11-19 (D-048), and this run is not the run that closed it, so the
  one-step cadence allows starting a new thesis. The P-001 rule asks for the idea with the clearest economic mechanism
  and the cheapest clean data. I pick the accruals anomaly.
  Decision, by the two P-001 criteria and the rule "protect the evidence":
  1. Mechanism. The accruals anomaly (Sloan 1996; Hribar and Collins 2002) is the single most replicated accounting
     anomaly in the catalog: accruals are less persistent than cash flows, the market overweights them, and
     high-accrual firms earn lower forward returns. The primary measure is Hribar-Collins total accruals =
     (net income DRE 3.11 minus CFO DFC 6.01) / average total assets (BPA code 1, current and prior). It is a
     cross-sectional negative predictor, the J9 / X1 shape, with the company-block null that is valid for a
     cross-sectional claim (the X1 audit precedent, D-018). It beats the rest of the queue because it is a
     mean-reverting FLOW that varies within a company over time, not a static level, so it is not pre-doomed to the
     company-trait trap that sank B1, B2, J9 and K1 (LESSONS 12, 15). The PREREG must still carry a within-company
     split and a signal-shift placebo to earn that distinction, not assume it.
  2. Cheapest clean data. The inputs are already extracted point-in-time in the validated X1 panel
     (x1/fundamentals.csv: ni_ttm, cfo_ttm, assets_b1, assets_b0), dated by delivery DT_RECEB <= E
     (x1/build_fundamentals.py FLOW map 3.11/6.01/3.05, verified in x1/VERIFY-fundamentals.md). The returns + BOVA11
     ride the validated J9 pipeline (rule 4). So there is no operator download, no PDF parse (rule 8 / LESSON 11), and
     no free-text match (no C-068 / LESSON 9 hazard). The density clears the floor by a wide margin, verified this run
     (C-012, signal-side only, x1/fundamentals.csv read, no return joined): 1,843 of 1,879 panel rows are
     accruals-computable (1,832 with an average-assets scaler), 217 companies over 10 rebalance dates, 173 to 199
     names per date, so every date is powered and the >= 50 floor clears about 37x over.
  3. Why Hribar-Collins (NI - CFO) and not E1 balance-sheet accruals as the primary. The cash-flow-statement measure
     avoids the delta-balance-sheet measurement error from mergers, divestitures and FX (Hribar and Collins 2002), and
     CFO is on disk directly (DFC 6.01, indirect member preferred). E1 balance-sheet accruals stay a report-only
     robustness variant. This is a construction choice made pre-join, pre-result, logged now, so it is not a spec
     change after a freeze (LESSON 21). The exact codes, the sign convention, the null and the PASS / FAIL bar are
     pinned later in the PREREG and the BUILD doc, not here.
  4. Why not the other queue heads. K1 is the B2 company-trait class (LESSON). J10 shares the J9 source and failure
     mode. M6 (fund short book) and FRE-11 (re-presentation count) need a mirror build and carry the in-place-rewrite
     look-ahead trap (D-019). E11 (supplier finance), I5, I8, I9 and I3 need a free-text or PDF match (rule 8, C-068).
     I11 re-tests the X1-F5 flag (not independent, D-043). I6 and I7 are too sparse in the listed universe (D-042,
     D-043). E13 going concern was already a flag in X1 (F6). The accruals family beats all of them on the two P-001
     criteria at once.
  Alternative weighed and rejected: DROP the whole queue and idle, on the ground that four prior event-drift theses
  (E14, I1, I12, I6) failed or dropped, so the slow-test program may be exhausted. Rejected because the accruals
  anomaly is a different shape (a cross-sectional accounting signal, not an IPE event drift), has the strongest
  literature of anything untested, and its data is already on disk at zero marginal cost. An honest FAIL or a genuine
  survivor both add evidence; idling adds none.
  This puts exactly one new thesis in flight (T-016), so the one-thesis rule holds (P-001 slot now taken by T-016).
  Verified (C-012/C-050): holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05, fishing/ledger.csv 149 rows,
  0 accruals ledger rows, no accruals thesis dir, no fish.score ran, no return joined. No frozen PREREG, SURVIVORS
  entry, search ledger row, or holdout was touched. Next step (a separate run): the characterize / event-set doc and
  the PROCEED / DROP gate, then the PREREG, signed before any join of the signal with a return.

- D-050 (agent, by delegation) T-016 accruals event-set characterization, and the PROCEED / DROP gate. Wrote and ran
  `BASE/e1/characterize_events.py` and `BASE/e1/EVENT-SET.md` (output `e1/event_set.json`). Signal side only: it read
  `x1/fundamentals.csv` (fundamentals, no return) and only the `sector` label from `j9/events_j9.csv` (the return
  columns ret_total / ret_price / bova were never read). No return was joined, no `fish.score` ran, no prereg was
  signed. The thesis dir is `e1` (the headline catalog rank, top-15 rank 13), but the primary measure is the cash-flow
  (E2) form (Finding 4). Verified the invariants this run (C-012 / C-050): holdout `b2/px_acn_holdout.parquet` mtime
  unchanged 2026-11-05, `fishing/ledger.csv` 149 rows with 0 accruals rows, `e1/` holds only the three signal-side
  files, no PREREG-accruals exists.
  The characterization resolves four findings, each a pin for the PREREG:
  1. Extremes are real, not a denominator artifact (LESSON 9). The 20 most extreme |accruals| are large one-off
     NI-vs-CFO gaps on billion-real asset bases (e.g. root 02950811 2024-10-23 NI 1,322.1 / CFO -63.5 / avg assets
     862.4 -> +1.607; root 60398369 2025-05-29 NI -1,947.4 / CFO +145.1 -> -1.253), not micro-denominator blow-ups.
     No data-quality DROP trigger, but large enough to dominate a mean GAP (the X1 AMBP3 lesson), so leave-one-company-
     out and a winsorized/median GAP must be pre-registered.
  2. Accruals is a time-varying flow here, not a static company trait (the finding that separates this thesis from the
     whole B1/B2/J9/X1/I1/I12 failure arc). A one-way variance decomposition gives a between-company share of 0.47, so
     a majority (53%) of accruals variance is within-company; 203 of 210 multi-date companies carry >= 2 distinct
     accruals values. The 0.47 is an upper bound on the trait fraction (the near-duplicate dates in Finding 3 deflate
     the within part). So the within-company split has real signal, and the test is not pre-doomed to the trait
     reading. The within-company split and a signal-shift placebo must still be pre-registered (LESSONS 12, 15), not
     left to the audit.
  3. The near-duplicate-date hazard (LESSON 3). The 10 J9 rebalance dates are PGFN-dump dates, not natural
     accruals-rebalance dates: lag-1 autocorrelation 0.77, and 44% of the 1,615 consecutive within-company date pairs
     reuse the SAME underlying filing (identical accruals, delta 0). The worst pair is 8 days apart (2023-11-30 ->
     2023-12-08, same cross-section scored twice). So the 10 dates are about 3 independent annual cycles, and
     `years_same_sign` is the honest independence check. Not a DROP reason (the company-block null keyed by date models
     the dependence), but a design pin.
  4. Only the cash-flow accruals measure (E2) is computable from the on-disk panel. Hribar-Collins (NI - CFO) / avg
     assets: computable, 1,832 rows. E1 balance-sheet accruals and E5 receivables-minus-revenue: NOT computable
     (`x1/fundamentals.csv` has no working-capital line items). Hribar and Collins (2002) also argue the balance-sheet
     measure carries measurement error, so E2-as-primary is the right call, not a fallback; E1/E5 are report-only
     future extractions, out of this test.
  Decision at the gate, by the rule "protect the evidence": PROCEED. Power is abundant (1,832 rows, 217 companies, 10
  dates, 172 to 199 names/date; the >= 50 floor clears 3.4x on the thinnest date, not the 37x D-049 quoted — that 37x
  was the whole-panel count over 50, while the per-date floor is what matters). The mechanism is the most replicated
  accounting anomaly, the signal has a real cross-sectional spread, the extremes are real, and accruals is a majority
  within-company flow. The one hazard (near-duplicate dates) is a known LESSON 3 issue the null and `years_same_sign`
  handle. Unlike I6 (dropped at this gate for 21 cells), I/E power and the trap-defense estimator coincide. The design
  choices (sign convention, the near-duplicate-date rebalance handling, the mandatory trap-defense estimators, the
  winsorize robustness, the multiplicity disclosure of 149 prior tries, the PASS / FAIL bar mirroring J9 / E14 / X1)
  are listed in EVENT-SET.md "What the prereg must pin" and are deferred to the PREREG, decided pre-join. Did NOT sign
  the PREREG in this run (the one-step cadence, the T-012 / T-013 / T-015 precedent). No frozen PREREG, SURVIVORS entry,
  search ledger row, or holdout was touched.

- D-051 (agent, by delegation) T-016 accruals PREREG: SIGNED. Wrote and froze `BASE/PREREG-E1-accruals-anomaly.md`
  (sha256 6612efc2565850feab658699da4608d3a57751d70b2176ce26f0bc4feff51a8b, bytes snapshotted to
  `prereg_snapshots/6612efc2...1a8b.md` per LESSON 19, signature file `PREREG-E1-accruals-anomaly.md.signature`,
  `signed_at_utc 2026-11-20T05:15:39Z`), signed before any join of the accruals signal with a return. The 6 h
  agent-work cap starts at the signature. Verified first (C-012 / C-050, grep success-path confirmed by the I12 control
  appearing): 0 E1 ledger rows in `fishing/ledger.csv` (149 data rows), holdout `b2/px_acn_holdout.parquet` mtime
  unchanged 2026-11-05, no `fish.score` ran, `e1/` holds only the three signal-side files.
  The accruals thesis is the J9 / X1 cross-sectional continuous shape, so the PREREG mirrors PREREG-X1 and PREREG-E14,
  not the I1 / I12 treatment-control presence panel. D-049 and D-050 already fixed the measure (Hribar-Collins cash-flow
  NI - CFO over avg assets, E1 / E5 out of scope), the sign convention (signal -accruals, rho > 0), and the PROCEED
  gate. This decision owns the three load-bearing choices that were left open, each by the rule "protect the evidence":
  1. Returns = the 12-month TOTAL excess return against BOVA11 in the SEARCH, not price-only. EVENT-SET.md item 6
     pre-suggested price-only, which is the 21-day E14 / I1 / I12 convention (over 21 trading days the dividend omission
     is small and symmetric). At a 12-month horizon the price-only-versus-total-return bias is large and asymmetric
     (LESSON 6), and the direct 12-month analog, X1-primary, scored total returns. I verified the J9 return column is a
     genuine ~12-month total return, not a censored one (modal holding 12 months 194/201, 166/177, 165/179 across the
     first and last cohorts; the ~6% that exit early are the delisted names via `early_exit`; the forward window is
     sourced externally, the `n_div` / `no_yahoo` columns, so it is observed, not truncated at the on-disk COTAHIST
     2025-12-30). So the search uses `returns="total"`, the identical column X1 scored. The correction is strictly more
     conservative (it removes a known bias), decided before any join and any result, so it is not result-driven
     (LESSON 21, rule 7). The holdout is also total (rule 4).
  2. The rebalance schedule DROPS 2023-12-08, an 8-day near-duplicate of 2023-11-30 (EVENT-SET.md Finding 3): identical
     TTM fundamentals, so the same accruals cross-section and rank, and the two 12-month windows overlap about 97%.
     Scoring the identical cross-section twice double-weights it in the pooled Spearman, overstates the null's precision,
     and fakes a second 2023 cross-section when 2023 holds only one. The primary is the 9 effective dates (10 J9 dates
     minus 2023-12-08); the all-10 version is report-only. Decided pre-join on the mechanism, LESSON-21 clean.
     `years_same_sign` over the 3 annual cycles (2023 one cross-section, 2024 four dates, 2025 four dates) is the binding
     independence check, not the raw date count (Finding 3: lag-1 autocorr 0.77, 44% of consecutive pairs reuse the same
     filing).
  3. The within-company split and the signal-shift (circular-shift) placebo are MANDATORY, computed in the scored search
     (not left to the audit), and pre-registered (LESSONS 12, 15). They CLASSIFY a PASS (a genuine within-company
     time-varying accruals effect versus a between-company accruals ranking), they do not flip the mechanical verdict.
     The company-block null is the valid null for a cross-sectional ranking claim (the X1 D-018 framing), so a non-null
     placebo (expected for a between-company level) bounds the interpretation of a PASS, it does not refute the
     cross-sectional claim. This honours the lesson without pre-dooming the test to the trait reading, which Finding 2
     (majority within-company variance) says is avoidable here.
  The scaler is average total assets (primary 1,832 rows, the 11 b0-less rows dropped; b1-only report-only, immaterial).
  The verdict bar is PREREG-E14 / PREREG-J9 verbatim: company-block p < 0.01, rho > 0, same sign each year, holds without
  the top company, >= 50 events. One `fish.score` call (E1-primary, family E1). The locked 2021-2022 holdout opens once,
  only after a search PASS (rule 5, LESSON 7). Report-only: the quintile long-short GAP with winsorized and median
  variants (Finding 1, the X1 AMBP3 lesson), leave-one-company-out, the all-10-dates and b1-only sensitivities, a sector
  read, the quintile mean / median excess returns, and a 24-month horizon if the pipeline carries it. Multiplicity: 149
  prior logged tries disclosed (X1 D-018 precedent). The eval-validity gate was applied: the pre-committed floor is the
  signed PREREG itself (item 8), the negative control is the signal-shift placebo (item 4), the sampling unit is
  (root, date) with the duplicate-date drop (item 1), the signal is a structured ratio not a keyword (items 9 / 11 / 12
  N/A), and the 12-month window is observed not right-censored (item 10, verified above).
  Did NOT write BUILD-E1 or score in this run (the one-step cadence, the T-012 / T-013 / T-015 precedent). No frozen
  PREREG, SURVIVORS entry, search ledger row, or holdout was touched.

- D-052 (agent, by delegation) T-016 accruals BUILD-E1 dated: wrote and dated `BASE/e1/BUILD-E1.md`, the
  construction-decisions doc (the `x1/BUILD-X1.md`, `e14/BUILD-E14.md`, `i12/BUILD-I12.md` and `j9/DECISIONS.md` analog),
  before any code and before any join of the accruals signal with a return (LESSON 21). The frozen PREREG-E1 (sha256
  6612efc2...1a8b, D-051) fixes the measure, the sign, the 9 effective dates, the null, the bar and the verdict;
  BUILD-E1 fills the construction below them and is itself written before `fish.score` runs. Each choice was made
  pre-join and pre-result, by the rule "protect the evidence", so no construction choice is reachable by a result:
  1. The scored rows reuse `x1/fundamentals.csv` and the `e1/characterize_events.py` accruals arithmetic bit for bit
     (`acc_avg = (ni_ttm - cfo_ttm) / ((assets_b1 + assets_b0) / 2)`, signal `-acc_avg`), the primary the 1,832 rows with
     `assets_b0 > 0`, dropping `2023-12-08` (the 9 effective dates), joining the 12-month total excess return
     `ret_total - bova` from `j9/events_j9.csv` (total, not price-only, the D-051 return deviation), dropping only
     empty-return and non-computable rows (the J9 liquidity rule is already baked into the event set, the X1 precedent).
  2. The (`lr`, `e`) key uniqueness assertion before the single `fish.score(name="E1-primary", family="E1", ...,
     returns="total")` call, so `fish.block_p` cannot raise (LESSON 13); the verdict read off the returned dict
     (`p_block`, `rho`, `years_same_sign`, `rho_without_top`, `events`), NOT the `survivor` key, because that key still
     requires `fm_p < 0.05` and Fama-MacBeth is dropped here (PREREG, the J9-audit precedent). One ledger row.
  3. The mandatory trap-defense (LESSONS 12, 15) is computed in the scored run with `fish.spearman` / plain arithmetic
     inline, no extra ledger row: the within-company demean (`rho_within` plus the per-company matching-sign count) and
     the circular-shift placebo (per-company shift `k = 1 .. n_i - 1`, pool companies with `n_i > k`, report the rho per
     `k` and `max |rho|`). They CLASSIFY a PASS (within-company timing vs between-company ranking), they do not flip the
     verdict.
  4. The report-only reads are fixed now (LESSON 21): the quintile long-short GAP (per date `k_d = max(1,
     floor(0.2 * n_d))`, lowest-accruals quintile mean minus highest-accruals quintile mean, by year), the winsorized GAP
     (clip excess to the per-date 1st/99th percentile), the median long-short spread, leave-one-company-out rho and GAP,
     the all-10-dates sensitivity (`fish.block_p` directly, no ledger row), the `assets_b1`-only scaler, the normalized
     sector read, the quintile tail means/medians with a sign test, and the 24-month horizon recorded as OMITTED (no
     24-month column on disk, not computed from a column that does not exist). Every drop and count goes to
     `e1/build_e1_counts.json` and `e1/RESULTS-E1.md`.
  Alternative weighed and rejected: computing the report-only block-null variants through extra `fish.score` calls, which
  would add ledger rows; rejected in favour of calling `fish.block_p` directly, keeping exactly one `E1` ledger row and
  honouring "one survivor-eligible primary, one fish.score call, one ledger row" literally (the X1 item-31 precedent).
  Verified on disk this run (C-012 / C-050, grep positive control the `I12-al-primary` row): `x1/fundamentals.csv` 1,879
  rows with every signal input present, `j9/events_j9.csv` carries `ret_total`/`bova`/`early_exit`/`sector`, `fish.py`
  `score`/`block_p`/`spearman` present and `block_p` raises on a shared key, `fishing/ledger.csv` 149 lines with 0 `E1`
  rows, holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05, `e1/` held only the three signal-side files
  before this write. Did NOT write `e1/build_e1.py` or call `fish.score` in this run (the one-step cadence; this run
  wrote BUILD-E1). No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. The 6 h agent-work cap
  runs from the PREREG signature (2026-11-20T05:15:39Z).

- D-053 (agent, by delegation) T-016 E1 accruals panel build, and the one-step-cadence choice it carried. Wrote and ran
  `BASE/e1/build_e1.py` (BUILD-E1 section I step 1). It joins the accruals signal (item 8 arithmetic reused bit for bit
  from `e1/characterize_events.py`) to the J9 12-month total excess return (`ret_total - bova`, item 5), applies the
  9-date and computability drops (items 4, 6, 9), asserts the (`lr`, `e`) key uniqueness (item 3) and the no-j9-event
  integrity count (item 7), and writes `e1/events_e1.csv` (1,879 rows, scored plus a `drop_reason`) and
  `e1/build_e1_counts.json`. It calls NO `fish.score` and reads NO holdout (`build_e1.py` imports no fish).
  Reconciliation vs `event_set.json` is all-pass (C-012): computable 1,843, primary 1,832, non-computable 36, b0-less 11,
  `2023-12-08` dropped 199, no-return 0, no-j9-event 0 (item 7 integrity), scored 1,633 (1,832 minus 199, no empty
  returns), rows-sum 1,879, every scored (`lr`, `e`) key unique. Per-date scored counts 172 to 198, the `>= 50` floor
  clears 3.4x on the thinnest date. Hand-checks reproduce the characterize values bit for bit: the extreme row `02950811`
  on `2024-10-23` gives `acc_avg` 1.606687 and on `2024-05-16` 1.465016, with `signal = -acc_avg` and
  `excess = ret_total - bova`.
  One benign observed fact, not a choice: 215 distinct companies are scored versus 217 in the primary panel. The two that
  drop (`22677520`, `90441460`) each carry their only primary avg-assets row on `2023-12-08`, so the frozen
  near-duplicate-date drop (item 4, D-051) removes them. This is a consequence of the frozen spec, not a new decision.
  Decision, by the rule "protect the evidence": do NOT score in the same run that built the panel. The one-step cadence
  (BUILD-E1 section I, the E14 D-023 / I1 D-038 / I12 precedent) separates the build from the scored run, because the
  `fish.score` call appends a one-shot irreversible ledger row and scoring in the same context as the build invites
  same-context confirmation. The scored run (one `fish.score` call) and then the mandatory fresh-context audit are the
  next steps. Verified (C-012 / C-050, grep positive control the `I12-al-primary` row): `fishing/ledger.csv` 149 lines
  with 0 `E1` rows, holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05. No frozen PREREG, SURVIVORS entry,
  search ledger row, or holdout was touched. The 6 h agent-work cap runs from the PREREG signature (2026-11-20T05:15:39Z).

- D-054 (agent, by delegation) T-016 E1 accruals scored run, its verdict and the reading. Ran
  `fish.score(name="E1-primary", family="E1", returns="total")` ONCE on the 1,633 scored cells over the 9 effective
  dates. One new `fishing/ledger.csv` row (1,633 events, 215 companies, 9 dates). The holdout was not read. VERDICT FAIL
  (BUILD-E1 item 14), pending the mandatory fresh-context audit (rule 6). The pre-registered signal points the WRONG
  way: the pooled Spearman of (`-accruals`, 12-month total excess return) is -0.1081, company-block p 0.987 (one-sided),
  `p_block_strat` 0.9885, `years_same_sign` False, `rho_without_top` -0.0944. FAIL fires on `events >= 50` (1,633) and
  both `rho <= 0.02` and `p_block >= 0.05`. The mandatory trap-defense agrees: `rho_within` -0.0412, and the
  circular-shift placebo max `|rho|` 0.1216 is larger than the true `|rho|` 0.1081, so there is no within-company timing
  effect in the hypothesized direction. The report-only GAP is -15.12 pp (the low-accruals quintile underperformed the
  high-accruals quintile, the opposite of the anomaly).
  Choices, all by the rule "protect the evidence":
  1. Record the run as it ran. `fish.score` ran once. Do not re-run or retune after the result (rule 7, LESSON 21). The
     FAIL is clean and does not rest on a near-bar null (the primary `p_block` 0.987 and the stratified 0.9885 are both
     far above the bar, so the I1 S-1 / LESSON 14 near-bar reading does not bind).
  2. No holdout. The verdict is not a PASS, so the locked 2021-2022 holdout stays closed (hard constraint 1, rule 5).
     The accruals anomaly (Sloan 1996; Hribar-Collins 2002) does not reproduce in this Brazilian small and mid-cap
     sample 2023-2025. It is the first E-family thesis and it fails in the hypothesized direction, not merely flat.
  3. Report-only robustness confirms the FAIL, none survivor-eligible: all-10-dates rho -0.0962 (keeping 2023-12-08
     moves nothing material), the `assets_b1`-only scaler rho -0.0947 over the 1,843 computable rows (the scaler moves
     nothing material). Two report-only construction details were fixed in `score_e1.py` before the `fish.score` call,
     so neither is result-driven: the `assets_b1`-only sensitivity uses all 1,843 computable rows across the 10 dates
     (the PREREG / BUILD-E1 "1,843 rows" figure), and the sector-neutral read demeans the signal and the excess inside
     each (sector, date) cell. Both are descriptive and outside the item-14 verdict.
  No frozen PREREG, SURVIVORS entry, prior ledger row, or holdout was touched. One new ledger row was appended (allowed,
  rule 3 and 5). The next step is the mandatory fresh-context audit (rule 6) before any `research/INDEX.md` row. Files:
  `e1/score_e1.py`, `e1/results_e1.json`, `e1/RESULTS-E1.md`.

- D-055 (agent, by delegation) T-016 E1 accruals mandatory fresh-context audit (AGENTS rule 6), round 1, result and
  disposition. Pinned the eight audited `e1/` files by sha256 (`audit-e1/r1/SHAS.txt`: `score_e1.py`, `build_e1.py`,
  `characterize_events.py`, `events_e1.csv`, `results_e1.json`, `BUILD-E1.md`, `build_e1_counts.json`, `RESULTS-E1.md`;
  all verified intact before and after) and ran four fresh-context auditors on the canonical axes read verbatim
  (correctness from the audit-convergence skill, plus `quant-harness/axes/` look-ahead, stats-validity,
  blind-replication) and a false-positive evaluator, each barred from the locked 2021-2022 holdout and from
  `fish.score`. Recorded `audit-ledger record keranos-e1-accruals 1 --real 0 --latent 0 --fp 0 --budget 3` (rounds=1
  budget=3 clean_streak=1 latent_total=0 state=CONTINUE; scoped to `e1/`, the X2/E14/X1/I1/I12 precedent). Files:
  `audit-e1/r1/{correctness,lookahead,stats,blind}/FINDINGS.md`, `audit-e1/r1/fp/EVAL.md`, `audit-e1/r1/SHAS.txt`, plus
  each axis's independent recompute script.
  Round 1 is CLEAN: zero real findings on every axis, the first clean-round-1 of the slow-test arc.
  - Correctness ZERO: an independent recompute re-derived `acc_avg`, the signal (= `-acc_avg`) and the excess return
    from the raw inputs with 0 mismatches over 1,633 rows; rho -0.1081, `rho_without_top` -0.0944, GAP -15.12 pp all
    equal `results_e1.json`; the item-14 FAIL logic reproduces the frozen spec verbatim.
  - Look-ahead ZERO: the real delivery date `DT_RECEB <= E` holds for all deadline-risk filings (0 violations; the
    tightest gap, root `56720428` Q2-2024 at E 2024-07-18, was genuinely delivered 2024-07-16/18); the J9 group-map
    `lookahead` fallback flag feeds only J9's own debt columns and the accruals signal and the returns never read the
    group map, so it does not contaminate E1 (mechanism verified, not asserted).
  - Stats-validity ZERO: the permutation null mean is -0.0018 (well-centred), so the LESSON 14 off-centre-null risk
    does not bite here and the company-block p 0.987 is the correct near-1 reading in the wrong tail;
    leave-one-sector and leave-one-company never flip the sign; the GAP block-bootstrap 95% CI [-23.81, -6.01] pp is
    fully negative. The FAIL fires on `rho <= 0.02` alone, independent of the p.
  - Blind-replication ZERO: a from-scratch rebuild from the frozen PREREG-E1 + BUILD-E1 + raw data alone gives
    rho -0.1081, p 0.987 identical; 1,633 common keys, 0 one-sided, max `|signal diff|` 0.0, max `|excess diff|` 0.0;
    all coverage counters match.
  - False-positive evaluator REAL=0 LATENT=0 FALSE-POSITIVE=0 (ALL CLEAR): an independent fifth recompute from
    `events_e1.csv` only gives pooled Spearman -0.108086 and null mean -0.001767, and each axis's ZERO conclusion is
    internally supported by its own on-disk recompute, with the disclosed limits (off-centre null, near-duplicate
    dates, dropped FM-NW) correctly separated from findings.
  Decision, by the rule "protect the evidence":
  1. The FAIL / wrong-sign result is audit-confirmed a true result, not a code / look-ahead / statistics artifact,
     reproduced four independent ways. The accruals anomaly (Sloan 1996; Hribar-Collins 2002) does not reproduce in
     this Brazilian small and mid-cap sample 2023-2025; the point estimate has the WRONG sign and the within-company
     split plus the circular-shift placebo agree there is no timing effect in the hypothesized direction.
  2. No holdout opens (hard constraint 1): the verdict is not a PASS. The locked 2021-2022 holdout stays closed
     (`b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05). The audit added no `fish.score` call and no ledger row
     (`fishing/ledger.csv` 150 lines, exactly 1 `E1` row, verified C-012 / C-050).
  3. Close the audit at round 1. This is the first clean round 1 of the arc (clean_streak=1), so unlike the prior
     frozen FAIL/INCONCLUSIVE closes (D-003, D-018, D-025, D-040, D-048, where round 1 carried one or more real
     findings and two clean rounds were literally unreachable in budget), a clean round 2 here WOULD formally CONVERGE
     and round 2 is within the budget of 3. It is not spent: the verdict is FAIL / no survivor / wrong sign, it mints
     no survivor and opens no holdout, so a second round re-audits byte-identical artifacts and changes no decision,
     and even a hidden defect that flipped the sign would require a NEW frozen pre-registered test (rule 7, LESSON 21),
     not a re-read of this run. The marginal evidence-protection value of round 2 is near zero and the blast radius of
     this FAIL is zero (C-077). Pursuing round 2 only for the CONVERGED label on a non-promotable FAIL is the
     operator's call (C-097).
  4. Record the E1 row in `research/INDEX.md` (append-only, all prior rows preserved) and fold the audit into
     `e1/RESULTS-E1.md` (dated section, verdict header now "FAIL, audit-confirmed round 1").
  No frozen PREREG, BUILD, SURVIVORS entry, search ledger row, or holdout was touched. The audit-ledger record is the
  audit-convergence round counter, not a search ledger.

## 2026-11-21

- D-056 (agent, by delegation) P-001 next thesis pick: E5, the revenue-quality divergence (receivables and inventory
  growth against sales), a slow cross-sectional forensic signal. The one-thesis slot was free (T-016 E1 closed FAIL,
  D-055, 2026-11-20); today 2026-11-21 is a FUTURE run, so the pick is allowed (hard constraint 4, the one-step cadence
  that the T-012/T-013/T-015/T-016 close notes name). Created T-017. The idea queue (P-001) asks for the idea with the
  clearest economic mechanism and the cheapest clean data.
  Decision, by the rule "protect the evidence" and the two P-001 criteria:
  1. Mechanism. Receivables growing faster than revenue is the canonical earnings-manipulation and channel-stuffing red
     flag (Beneish 1999 DSRI; Richardson, Sloan, Soliman, Tuna 2005; it is the top discriminator in the SEC AAER
     studies). The inventory leg (inventory growth above COGS growth) catches overstocking and obsolescence. The primary
     is one-sided (a high divergence predicts underperformance). It is a slow cross-sectional trait, so the company-block
     null is the correct null and a PASS is a cross-sectional ranking result, not a timing effect (LESSONS 12, 15). This
     is a different mechanism from the just-failed E1 (the aggregate Sloan accrual mispricing): E5 isolates the
     revenue-quality signal, not the total operating accrual.
  2. Cheapest clean data. All four inputs are already on disk in structured form and need no operator download and no
     mirror. Verified this run (C-012, signal-side only, NO return joined): the BPA_con files on disk carry receivables
     1.01.03 and inventory 1.01.04 across 2020-2026; the DFP and ITR account zips under deep-research/raw/dfp/ carry the
     DRE members (revenue 3.01, COGS 3.02) and x1/build_fundamentals.py already reads DRE and BPA with the point-in-time
     first-DT_RECEB TTM machinery (LESSONS 17, 20); the ITR/DFP index carries VERSAO and DT_RECEB. The E5 panel reuses
     the E1 panel, the J9 events, the company-block null and the fish.score scorer. The only build is to add the four
     codes and their prior-year values (LESSON 16) to the fundamentals panel.
  3. It avoids the three failure channels the prior theses died on. It is dense (about 330 firms, like E1), so it does
     not hit the E14/E12 degenerate-null sparsity trap. It is structured (fixed account codes), so it has no NL
     text-match construct-validity trap (LESSON 9, C-068), unlike E11/E13. It is a continuous cross-sectional signal,
     not a filing event, so it has no routine-versus-informed confound (the I1/I12 failure). It needs no point-in-time
     mirror and no PDF parse (rule 8), unlike M6/FRE-1/E11.
  4. Why not the other top-15 or E-family rows. E2 (cash-flow accruals) measures the same economic quantity as the
     failed E1 with a different denominator, so it is nearly a re-test and carries little information. E12 (auditor
     opinion) and E13 (going concern) are the catalog's own "power is small" rows (16 and 29 firms a year), the same
     sparsity scale as the degenerate E14. E11 (supplier finance) needs an NL text-match on balance-sheet line names and
     the line is often in the notes only, so "absence is not zero" (a construct-validity trap) and the data is not
     cheap and clean. J9/J10/K1 are the PGFN family already shown to be a company trait (B2 FAIL, J9 INCONCLUSIVE). M6
     needs a point-in-time mirror build and carries a look-ahead trap (rejected before, D-019).
  Disclosed residual concerns, carried to the event-set and feasibility gate (the next step), not blockers to the pick:
  (a) E5 shares working-capital inputs with the failed E1, so the prior of a PASS is low; disclose it, and the
  company-block null plus the untouched 2021-2022 holdout protect the evidence whatever the read. (b) Two legs
  (receivables, inventory) means the PREREG must pin ONE primary (receivables against revenue) to avoid the I12 two-arm
  multiplicity. (c) Use the change and divergence form, not the level, to cut the sector bias, and run the
  within-company split (LESSON 15) and a signal-shift placebo in the search, not only in the audit.
  This puts exactly one new thesis in flight (T-017); no other new thesis is open, so the one-thesis rule holds (hard
  constraint 4). P-001 is set blocked (slot filled by T-017) so no second thesis is picked. Alternative weighed and
  rejected: pick nothing and leave the slot open. Rejected because the slot is free, the queue is explicitly ready, and a
  dense structured forensic test with the correct null yields a crisp verdict (a PASS is real cross-sectional alpha; a
  clean FAIL complements the E1 accrual FAIL and is itself evidence). No frozen PREREG, SURVIVORS entry, search ledger
  row, or holdout was touched. No fish.score ran and no signal joined a return. Next: the E5 event-set and feasibility
  gate (PROCEED or DROP, signal-side only), the I6 precedent.

- D-057 (agent, by delegation) T-017 E5 event-set and feasibility gate: PROCEED. Wrote and ran
  `e5/characterize_events.py` (output `e5/event_set.json`, note `e5/EVENT-SET.md`), signal side only. It builds the four
  E5 inputs point-in-time from the one annual DFP base delivered `<= E` and measures the panel. No return was joined, no
  `fish.score` ran, no prereg was signed. Verified (C-012 / C-050): 0 E5 rows in `fishing/ledger.csv` (150 lines
  unchanged, exactly the 1 E1 row), holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05 21:42, and the top
  extreme (root 10629105) hand-checks bit for bit against the raw DFP (receivables R$ 166.3 mi -> 1,743.0 mi = +948%,
  revenue +87%, divergence +8.61).
  The measure is the Beneish DSRI annual-YoY divergence: receivables growth (BPA 1.01.03) minus revenue growth (DRE
  3.01), current fiscal year (ÚLTIMO) vs prior (PENÚLTIMO), both from the single annual DFP base. The point-in-time
  selection reuses `x1/build_fundamentals.py` verbatim (C-006). Because t-1 sits in the same filing as t, LESSON 16
  does not bite (no separate prior-year file). Inventory-vs-COGS is the report-only secondary.
  Decision, by the rule "protect the evidence" and the two P-001 criteria: PROCEED. The gate clears every criterion.
  1. Power is abundant: 1,852 of 1,879 events computable (98.6%), 215 companies, 10 dates, 176-198 names per date,
     the `>= 50` floor cleared 3.5x on the thinnest date. This is the opposite of I6 (21 cells, dropped here for
     sparsity) and E14 (58, degenerate null); it matches the powered E1.
  2. The divergence is a time-varying flow, NOT a static company trait: between-company variance share 0.39, so 61% of
     the variance is within-company (more within-varying than E1's 53%), with 198 multi-date companies carrying
     distinct values. So E5 is not pre-doomed to the company-trait failure mode that sank B1/B2/J9/X1/I1/I12 (LESSONS
     12, 15). The within-company split and a signal-shift placebo are still pre-registered, not left to the audit.
  3. The disclosed shared-data concern with the just-failed E1 (T-017 / D-056 concern (a)) is de-risked empirically:
     Pearson(divergence, E1 acc_avg) 0.017, Spearman 0.116 over 1,815 shared cells. E5 and E1 are nearly orthogonal,
     so E5 carries new information and is not an E1 re-test. The overlap is an economic-family note, not signal-level
     redundancy.
  4. The extremes are real one-year growth jumps on substantial bases (Finding 1, hand-checked), not tiny-denominator
     artifacts (LESSON 9 clear), but heavy enough that one firm-date can dominate a mean GAP, so the prereg must pin a
     leave-one-company-out and a winsorized or median GAP (the X1 AMBP3 / E1 lesson). A design pin, not a DROP trigger.
  5. The one real hazard is the near-duplicate dates: the annual base makes the 10 J9 dates about 3 independent annual
     cycles (lag-1 0.77, 77.6% of consecutive pairs reuse the same base; Finding 3, LESSON 3). This is handled by the
     company-block null keyed by date plus `years_same_sign` across the 3 cycles, with the effective-independence limit
     disclosed. A design pin, the same class as E1 Finding 3, not a DROP reason.
  The prior of a PASS stays honestly low (a revenue-quality anomaly in a thin Brazilian small/mid-cap panel is a hard
  ask and E1 just failed), but a dense structured test with the correct null yields a crisp verdict either way, and the
  untouched 2021-2022 holdout protects the evidence whatever the read. Alternative weighed and rejected: DROP on the low
  prior. Rejected because every feasibility criterion clears, the signal is empirically distinct from E1, and discarding
  a powered test with the correct null discards evidence (a clean FAIL is itself evidence, a PASS is real
  cross-sectional alpha). T-017 stays the one thesis in flight; the next step is to write and sign PREREG-E5 before any
  join of the signal with a return. No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched.

- D-058 (agent, by delegation) T-017 E5 pre-registration: SIGNED. Wrote and froze
  `BASE/PREREG-E5-revenue-quality-divergence.md` before any join of the E5 revenue-quality divergence signal with a
  return. sha256 c48e7f2507c526f10c08d7f2f8041a3fd14f69f2feb4e1b0587ef45053d1b55e, bytes snapshotted to
  `prereg_snapshots/c48e7f25...b55e.md` (LESSON 19, store not hash), signature
  `PREREG-E5-revenue-quality-divergence.md.signature`, signed_at_utc 2026-11-21T05:12:13Z, the 6 h agent-work cap
  starts at the signature. Verified first (C-012/C-050): 0 E5 rows in `fishing/ledger.csv` (150 lines, 149 prior logged
  tries, unchanged), the locked holdout `b2/px_acn_holdout.parquet` mtime unchanged (2026-11-05 21:42), both
  near-duplicate J9 dates (2023-11-30 n=201, 2023-12-08 n=202) present in the 10-date panel, no `fish.score` ran.
  Decision, by the rule "protect the evidence": sign. The spec is complete, deterministic and pre-join, and it encodes
  the relevant lessons (point-in-time by first DT_RECEB and the same-filing t/t-1 so LESSON 16 does not bite; the
  company-block null for a cross-sectional ranking claim, LESSONS 3, 12, 15; the mandatory within-company split and
  signal-shift placebo; total returns, rule 4 and LESSON 6; the untouched 2021-2022 holdout, rule 5). Signing before the
  join is the strongest evidentiary position (rule 1).
  Two pre-join design choices deviate from the `e5/EVENT-SET.md` pre-suggestions, both by the rule "protect the
  evidence", both precedented verbatim in PREREG-E1 (D-051, the identical J9 pair one day earlier), both decided
  pre-join and pre-result on a mechanism, so neither is a spec change after a result (LESSON 21, rule 7):
  1. Drop the near-duplicate date 2023-12-08. E5 reads only the annual DFP base, so 2023-11-30 and 2023-12-08 select
     the identical FY2022 cross-section (Δ = 0 for every firm) and their 12-month windows overlap ~97%. Scoring the
     identical portfolio twice double-weights it in the pooled Spearman, overstates the company-block null's precision,
     and fakes a second 2023 observation. The primary keeps 9 effective dates; the all-10-dates version is report-only.
     This is the more conservative choice than the EVENT-SET item-3 pre-suggestion (keep all 10 with years_same_sign).
  2. Total return in the search, not price-only. The EVENT-SET item-5 pre-suggestion (price-only in search) is the
     21-day E14/I1/I12 convention. At the 12-month horizon the price-only-vs-total bias is large and asymmetric
     (LESSON 6), and the direct 12-month analogs X1-primary and E1-primary both scored total returns. The correction
     removes a known bias and matches precedent, so it is strictly conservative and not result-driven.
  One primary is pinned (receivables-minus-revenue growth); the inventory-minus-COGS leg is report-only, so the test
  carries no two-arm multiplicity (the I12 lesson). The heavy divergence tail (|divergence| up to ~9) cannot distort the
  verdict because the primary is a rank statistic invariant to any monotone transform; a winsorized-signal check is
  report-only (the clean answer to the EVENT-SET item-7 signal-tail concern, no free parameter in the verdict).
  This keeps exactly one new thesis in flight (T-017); the one-thesis rule holds and P-001 stays blocked. Alternative
  weighed and rejected: defer or DROP on the honestly low prior (a revenue-quality anomaly in a thin Brazilian
  small/mid-cap panel, and E1 just failed in the same data family). Rejected because the feasibility gate cleared on
  every criterion (D-057), E5 is empirically near-orthogonal to the failed E1 (Pearson 0.017), and an honest crisp
  verdict with the correct null and an intact holdout protects the evidence better than discarding a powered test (a
  clean FAIL is itself evidence; a PASS is real cross-sectional alpha). Next: `e5/BUILD-E5.md`, the
  construction-decisions doc, before the single scored run. No frozen PREREG, SURVIVORS entry, search ledger row, or
  holdout was touched (PREREG-E5 is now frozen and unchanged).

- D-059 (agent, by delegation) T-017 E5 construction-decisions doc: wrote and dated `BASE/e5/BUILD-E5.md` before any code
  and before any join of the divergence signal with a return (the `e1/BUILD-E1.md`, `i12/BUILD-I12.md`, `i1/BUILD-I1.md`,
  `e14/BUILD-E14.md`, `x1/BUILD-X1.md` and `j9/DECISIONS.md` analog). The frozen PREREG-E5 (sha256 c48e7f25...b55e, D-058)
  fixes the measure, sign, 9 effective dates, null, bar and verdict; BUILD-E5 fills the construction below them.
  Decision, by the rule "protect the evidence": freeze the construction now, dated and before the join. A construction
  choice made after the result is a spec change after the freeze (LESSON 21). Writing the choices down before the join
  keeps them out of reach of the result, and names the exact source, column and rule so the mandatory fresh-context audit
  (rule 6) and the blind-replication axis can check the code against them. The E5-specific construction choices, each
  pre-join and pre-result:
  1. The divergence signal is NOT persisted per-event (unlike the E1 `x1/fundamentals.csv` panel), so `build_e5.py`
     REUSES the `e5/characterize_events.py` functions (`root`, `read`, `load_store`, `panel_e5`, `growth`, `pick`) bit for
     bit to recompute `divergence = rec_g - rev_g` per (lr, e) from the single annual DFP base delivered <= E, with
     signal = -divergence. No re-implementation and no new formula, so the panel reproduces the characterized values
     exactly (verified at the build step against `event_set.json`, for example root 10629105 divergence +8.61).
  2. The 12-month TOTAL excess return join (`ret_total - bova` from `j9/events_j9.csv`, D-058, not price-only, LESSON 6),
     read only at the join step. The 2023-12-08 drop (an exact FY2022-base duplicate of 2023-11-30, 202 J9 events), the
     (lr, e) key and uniqueness assertion (LESSON 13), and the no-j9-event integrity count (expect 0), all reused from the
     E1 build.
  3. The mandatory trap-defense (within-company demean + circular-shift placebo, LESSONS 12, 15) is computed inline with
     `fish.spearman`, NOT a second `fish.score` call, so the ledger keeps exactly one E5 row; it classifies a PASS and
     never flips the mechanical verdict (the company-block null is the valid null for a cross-sectional ranking claim, the
     X1 D-018 framing).
  4. The report-only reads pin ONE primary: the quintile GAP (rank by divergence ascending, k_d = max(1, floor(0.2*n_d)),
     tie-break (divergence, lr)), the winsorized GAP, the median spread, leave-one-out, the all-10-dates sensitivity, the
     winsorized-SIGNAL rank-invariance check (the clean answer to the heavy divergence tail, no free parameter in the
     verdict), the sector read with the two construction and machines spelling variants normalized, the quintile tails,
     and the inventory-minus-COGS secondary via `fish.spearman` + `fish.block_p` directly (the I12 two-arm lesson).
  Verified on disk (C-012/C-050): the ledger holds 150 lines (header + 149 tries) with 0 E5 rows (positive control: the
  last data row is `E1-primary`), `j9/events_j9.csv` carries `ret_total`/`bova`/`sector`, `fish.py` exposes
  `score`/`block_p`/`block_p_stratified`/`spearman`, the 10 J9 dates count 201/202/196/190/186/187/179/182/177/179, and
  the locked holdout `b2/px_acn_holdout.parquet` mtime is unchanged (2026-11-05). Did NOT write `build_e5.py` or call
  `fish.score` this run (the one-step cadence; this run wrote BUILD-E5). No frozen PREREG, SURVIVORS entry, search ledger
  row, or holdout was touched. The 6 h agent-work cap continues from the PREREG signature (2026-11-21T05:12:13Z). Next:
  `e5/build_e5.py`, the panel build, before the single scored run.

- D-060 (agent, by delegation) T-017 E5 panel build (BUILD-E5 section J step 1, the D-059 next step), its result and the
  one-step-cadence choice. Wrote `BASE/e5/build_e5.py` and ran it. It reconstructs the receivables-vs-revenue growth
  divergence per J9 event from the single annual DFP base delivered <= E, reusing the `e5/characterize_events.py`
  functions (`root`, `read`, `load_store`, `panel_e5`, `growth`, `pick`) bit for bit, joins the 12-month total excess
  return (`ret_total - bova` from `j9/events_j9.csv`, read only at the join step), applies the 2023-12-08 drop and the
  computability drop, asserts the (lr, e) key uniqueness, and writes `e5/events_e5.csv` (1,879 rows: 1,654 scored, 27
  non-computable, 198 on the dropped date) and `e5/build_e5_counts.json`. It called NO `fish.score` and read NO holdout.
  Reconciliation against the independently-run `event_set.json` is all-pass (C-012): computable primary 1,852;
  non-computable 27 (miss: receivables prior year <= 0 x17, revenue prior year <= 0 x24, overlapping); secondary div2
  1,483; 2023-12-08 computable 198; scored 1,654 plus 0 no-return; rows sum 1,879; the miss breakdown and the per-date
  computable counts (197/198/192/187/183/184/176/181/176/178 over the 10 J9 dates) match exactly; every scored (lr, e)
  key unique (`fish.block_p` will not raise, LESSON 13); no-j9-event 0. The 20 most extreme divergence rows hand-check
  bit for bit against the characterize extremes (rounded to 4), including root 10629105 +8.612919 on 2024-05-16, whose
  `base_ref` shifts 2022-12-31 -> 2023-12-31 -> 2024-12-31 across the dates (the point-in-time delivery selection is
  correct). Every one of the 9 effective dates clears the >= 50 floor by >= 3.5x (thinnest 176). One benign fact (the E1
  D-053 analog, not a choice): 215 computable distinct companies, 213 scored; the 2 difference (roots 22677520,
  90441460) carry their only computable divergence row on the dropped 2023-12-08 date.
  Decision, by the rule "protect the evidence": do NOT score in the same run that built the panel. The PREREG/BUILD
  one-step cadence (item J) separates the build from the single irreversible `fish.score` ledger write, and scoring in
  the same context as the build invites same-context confirmation bias. This is the E14 (D-023) and E1 (D-053)
  precedent.
  Verified (C-012/C-050): exactly 0 E5 rows in `fishing/ledger.csv` (150 lines, positive control: the last data row is
  `E1-primary`, so the grep success-path works), the locked holdout `b2/px_acn_holdout.parquet` mtime unchanged
  (2026-11-05 21:42). No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. Files:
  `e5/build_e5.py`, `e5/events_e5.csv`, `e5/build_e5_counts.json`.

- D-061 (agent, by delegation) T-017 E5 revenue-quality divergence scored search run, its verdict (FAIL) and
  disposition. Wrote `BASE/e5/score_e5.py` and ran `fish.score(name="E5-primary", family="E5", returns="total",
  n_perm=2000, seed=11)` once on the 1,654 scored cells. One new row appended to `fishing/ledger.csv` (E5-primary,
  1,654 events, 213 companies, 9 dates). The 2021-2022 holdout was not read. Files: `e5/score_e5.py`,
  `e5/results_e5.json`, `e5/RESULTS-E5.md`.
  Verdict FAIL by BUILD-E5 item 14 (the PREREG-E14/J9 bar verbatim), pending the mandatory fresh-context audit (rule 6).
  The pre-registered signal does NOT predict, and if anything points the opposite way: pooled Spearman rho -0.0302
  (PASS needs > 0; the FAIL leg rho <= 0.02 fires), company-block p 0.8166 (PASS needs < 0.01; the FAIL leg p >= 0.05
  fires), stratified p 0.8691, `years_same_sign` True but all three years negative, `rho_without_top` -0.0231, GAP
  -3.66 pp (the low-divergence quintile UNDERperformed the high-divergence quintile, the opposite of the anomaly). The
  FAIL rests on the computable rho and the null together, both decisive, so there is no near-bar ambiguity (unlike I1).
  Trap-defense (computed inline, no second `fish.score`): `rho_within` +0.0295 and circular-shift placebo max |rho|
  0.0756, both near zero, so this is not a company trait masking a within-company timing effect (the B2/J9/X1 failure
  mode) -- there is simply no effect of either sign. Every report-only read agrees: all-10-dates rho -0.0304 (block p
  0.8226), winsorized-signal rho -0.0302 (rank-invariance holds, the heavy divergence tail does not move the verdict),
  leave-one-company-out rho in [-0.039, -0.0231] over 213 companies (never crosses positive). The report-only
  inventory-vs-COGS secondary reads a positive pooled rho +0.0809 but its company-block p is 0.2264 (not significant)
  and its GAP is -5.03 pp.
  Decision, by the rule "protect the evidence":
  1. Record the run as it ran and do NOT tune after it (rule 7, LESSON 21). `fish.score` ran once. Do not relax the
     bar, and do not switch the primary to the inventory-vs-COGS secondary because its pooled rho reads positive: the
     secondary is pinned non-primary in the frozen PREREG-E5 (sha256 c48e7f25) to avoid the I12 two-arm multiplicity,
     promoting it after seeing the result is tuning (and its own p 0.2264 is not significant regardless).
  2. No `E5` ledger row edited beyond the one appended, and no `fish.py` edit.
  3. The holdout stays locked and untouched (FAIL, no survivor; AGENTS hard constraint 1). No holdout opens.
  4. The mandatory fresh-context audit (rule 6) is a separate later run (the one-step cadence), before any claim of the
     result and before the `research/INDEX.md` row. This mirrors the E1 (D-053->D-055) and E14 (D-023->D-025) cadence.
  Verified (C-012/C-050): exactly one new `E5` ledger row (`fishing/ledger.csv` 149 -> 150 data rows, E5 rows = 1,
  positive control E1-primary still present), and the locked holdout `b2/px_acn_holdout.parquet` mtime unchanged
  (2026-11-05 21:42:55, read before and after the run). No frozen PREREG, SURVIVORS entry, prior ledger row, or holdout
  was touched.

- D-062 (agent, by delegation) T-017 E5 mandatory fresh-context audit (AGENTS rule 6), round 1, result and the
  disposition of its one real finding. Pinned the eight audited `e5/` files by sha256 (`audit-e5/r1/SHAS.txt`, verified
  intact before and after) and ran four fresh-context auditors on the canonical axes read verbatim (correctness from the
  audit-convergence skill, plus `quant-harness/axes/` look-ahead, stats-validity, blind-replication) and a false-positive
  evaluator, each barred from the locked 2021-2022 holdout and from `fish.score`. Recorded `audit-ledger record
  keranos-e5-revquality 1 --real 1 --latent 1 --fp 2 --budget 3` (rounds=1 budget=3 clean_streak=0 latent_total=1
  state=CONTINUE; scoped to `e5/`, the X2/E14/X1/I1/I12/E1 precedent).
  Correctness, stats, look-ahead and blind each reproduced the FAIL bit for bit. Blind rebuilt the full panel from the
  frozen PREREG-E5 + BUILD-E5 + the raw CVM DFP zips alone (0 mismatches over 1,879 rows, rho -0.0302 / p_block 0.8166
  from an independent permutation). Look-ahead confirmed every sampled event used an annual DFP base delivered
  DT_RECEB <= E (0 of 54 after E, margins 63 to 331 days), the prior-year PENULTIMO sits in the same filing as the
  current-year ULTIMO (LESSON 16 clear), and the 12-month return is observed not censored. Stats measured the
  company-block null mean at +0.006 and confirmed no single company or sector removal flips FAIL -> PASS (worst-case
  pooled rho -0.0125); the GAP block-bootstrap 95% CI is [-6.83, -0.33] pp. False-positive evaluator: REAL 1, LATENT 1,
  FALSE-POSITIVE 2 (`audit-e5/r1/fp/EVAL.md`), none verdict-changing.
  The one REAL finding (correctness, MEDIUM, report-only): `score_e5.py` `sector_read()` labels the sector-concentration
  count "raw" (field `n_raw_labels`) but reads `sec_key`, which `load_returns()` already normalized through
  `SECTOR_CANON`, so `results_e5.json` and RESULTS-E5.md item 26 publish 24 labels / top-1 15.3% / top-5 53.1% (the
  normalized count) where the true raw is 26 / 14.33% / 48.55% (BUILD-E5's pre-registered reference). No verdict input
  (rho, p_block, events, years_same_sign, rho_without_top) reads inside `sector_read()`, confirmed by the correctness and
  false-positive recomputes, so it changes no verdict number, no survivor and no holdout. The LATENT (not counted): the
  +0.006 off-centre company-block null (LESSON 14, the I1 S-1 class) sits on the side that makes a PASS harder and the
  observed rho is far below it, so it only strengthens the FAIL. The two FALSE-POSITIVES: the blind "con if any
  consolidated DFP exists" basis reading (a company-level decision that reproduces `events_e5.csv` exactly, so the code
  is correct) and the undefined "top-contributing company" selection rule (verdict-irrelevant; `rho_without_top` is
  negative for every company).
  Decision, by the rule "protect the evidence":
  1. Do NOT patch the frozen run for the one REAL finding. Re-running `score_e5.py` to regenerate the corrected
     concentration calls `fish.score` and appends a second E5 ledger row (rule 5, one shot). The as-run `results_e5.json`
     stays the immutable record of the pinned run, and the RESULTS-E5.md audit section records the true raw figure. The
     `sector_read()` code fix (compute the concentration from the unnormalized labels) is a named follow-up for any
     future E-family reuse of the helper, a new change, not a patch to this run (the X1 D-018 F7 precedent). It is
     report-only and touches no verdict path.
  2. The FAIL / wrong-sign / no-survivor verdict is unchanged and audit-confirmed: the revenue-quality divergence signal
     does not predict in this 2023-2025 Brazilian small/mid-cap sample, and if anything points the opposite way.
  3. The holdout stays locked and untouched (FAIL, no survivor; `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05
     21:42:55, exactly one E5 ledger row).
  4. Close the audit at round 1. The one REAL finding resets the clean streak, so two consecutive clean rounds need a
     round 2, but E5 is FAIL / no survivor / opens no holdout and the finding is a report-only mislabel, so a round 2 is
     not worth the budget (the D-003/D-018/D-025/D-040/D-048/D-055 precedent). A budget extension stays the operator's
     call (C-097).
  Folded the audit into `e5/RESULTS-E5.md` (dated section) and recorded the E5 row in `research/INDEX.md` (append-only,
  prior rows preserved). No frozen PREREG, SURVIVORS entry, prior ledger row, or holdout was touched; the audit-ledger
  record is the audit round counter, not a search ledger. Files: `audit-e5/r1/{correctness,lookahead,stats,blind}/
  FINDINGS.md`, `audit-e5/r1/fp/EVAL.md`, `audit-e5/r1/SHAS.txt`.

## 2026-11-22

- D-063 (agent, by delegation) P-001 next thesis pick: E13, a going-concern / modified audit opinion as a distress-drift
  event. T-017 (E5) closed 2026-11-21 (FAIL / no survivor / wrong-sign, D-062), so the one-thesis slot is free. No other
  task is ready (T-005 is owner: operator; T-008 and T-009 are blocked until 2027-01-15). So P-001 is the ready task.
  This is a new run (2026-11-22), not the run that closed E5, so the one-step cadence permits starting P-001 (the
  T-012/T-013/T-015/T-016/T-017 precedent: pick in its own step, gate next).
  Pick, by the two P-001 criteria (clearest economic mechanism, cheapest clean data) and the rule "protect the
  evidence":
  1. Clearest mechanism, clean sign. A going-concern qualification is the auditor's explicit doubt the company survives,
     and a modified opinion (Com Ressalva / Negativa de Opinião / Adverso) is a documented distress red flag with
     negative post-announcement drift in thinly covered names (Menon and Williams 2010; Ogneva and Subramanyam 2007). It
     is the single most unambiguous distress signal in the catalog and its sign is ONE-SIDED and clean (bad news only).
     There is no good-reason confound, unlike I1 debenture meetings (routine heavy issuers versus distressed) or I11
     capital raises (growth versus rescue), and unlike E14 restatement which failed wrong-sign. So even a null is
     informative: it would read "already priced / no drift", not "the structured field is too coarse" (the I1 problem).
  2. Cheapest clean data. The structured opinion-type extraction is already built AND validated against boilerplate in
     `x1/build_flags.py` F6 (D-016): the modified-opinion leg reads the structured type field (ITR `TP_RELAT_ESP`, DFP
     `TP_RELAT_AUD`) in {Com Ressalva, Negativa de Opinião, Adverso}, and the going-concern leg matches the real
     emphasis heading `incerteza relevante relacionada (com )?a continuidade operacional`, after a cross-tab proved the
     naive free-text match invalid (bare "ressalva" fires on 462 clean filings) — the C-068 / LESSON 9 trap is already
     solved. The source zips are on disk (ITR 2020-2026 in `j9/itr-zips`, DFP 2021-2026 in `../deep-research/raw/dfp`),
     dates are point-in-time by `DT_RECEB` (LESSON 2, 20), and the J9 price + BOVA11 infra supports 21-day abnormal
     returns from arbitrary event dates (the E14/I1 precedent). No operator download is needed for the search.
  3. It avoids the failure mode that sank the six prior cross-sectional tests. B1, B2, J9, X1, E1 and E5 all collapsed
     to a company trait or found nothing (LESSONS 12, 15). E13 is a DATED timing event with a real publication date, so
     it is tested as an event, not a persistent level, the same shape as E14/I1/I12.
  4. Why not the alternatives. E6/E7 are a 3rd/4th cross-sectional forensic ratio, the same 0-for-6 trait shape, with no
     clean timing sign. I11 (private capital increase) shares I1's routine-versus-distress confound, a likely
     uninformative null. J9/J10/K1 are the PGFN company-trait family (known fail). FRE-11 and M6 carry a point-in-time
     look-ahead (rejected D-019). E11 (supplier finance) is an NL text field inside the notes (the C-068 trap). M2
     needs options data not on disk. I7 (first RJ) is the clearest distress of all but too sparse among listed
     small/mid-caps (the E14/I6 DROP risk).
  Verified on disk this run (C-012, signal-side only, NO return joined, NO fish.score, NO prereg signed): the parecer
  zips are present and carry the member and the structured column (DFP 2024 across all listed companies: 39 Negativa de
  Opinião + 34 Com Ressalva + 5 Adverso = 78 modified opinions, plus the going-concern emphasis in `TXT_PARECER_DECL`),
  and `x1/build_flags.py` holds the validated F6 rule to reuse. This puts exactly one new thesis in flight (no other new
  thesis is), so the one-thesis rule holds.
  Disclosed concerns carried to the event-set and feasibility gate (the next step), before any prereg or join: (a)
  DENSITY is the binding question — distinct (root, `DT_RECEB`) modified/going-concern filing-events over the 217 J9
  roots in 2023-2025 may be near the >=50 floor (the E14/I6 sparse-null DROP risk); the gate decides PROCEED or DROP.
  (b) A standing going-concern opinion re-fires on consecutive filings, so the PREREG must pin FIRST-filing versus
  every-filing (LESSONS 3, 13). (c) Point-in-time by `DT_RECEB`, latest version only, restatement after E drops
  (LESSONS 17, 20). (d) Overlap with X1 (the opinion was one of 7 annual cross-sectional flags there, INCONCLUSIVE,
  driven by F5 not F6); a standalone event study is distinct but disclosed. (e) Salience — the tradeable form is
  under-reaction drift in thin names, not the immediate reaction.
  Logged as the new task T-018 (status ready, owner: agent). Alternative weighed and rejected: DROP the slot and run
  only the two blocked forward reads later; rejected because the owner delegates continuous progress on the idea queue
  and an honest clean-sign distress test (even a null) adds to the signal map. No frozen PREREG, SURVIVORS entry, search
  ledger row, or holdout was touched. The next step is the event-set + feasibility gate, signal side only.

- D-064 (agent, by delegation) T-018 E13 event-set + feasibility gate: DROP at the gate. Wrote and ran
  `BASE/e13/characterize_events.py` (output `e13/event_set.json`, write-up `e13/EVENT-SET.md`). Signal side only: no
  return joined, no `fish.score` call (0 E13 rows in `fishing/ledger.csv`, positive control X1=5 proves the grep works,
  C-050), no prereg signed, holdout untouched (`b2/px_acn_holdout.parquet` mtime 2026-11-05). The event is a modified /
  going-concern auditor report (X1 F6 rule verbatim, D-016), dated at its DT_RECEB, over the 217 J9 roots, DT_RECEB in
  2023-2025. Density: every flagged filing = 154 events but only 25 distinct companies; first per company = 25 (BELOW the
  50 floor); fresh onset (earliest-ever flagged filing in window, i.e. not left-censored) = 11 (BELOW). 14 of the 25
  in-window companies carry a standing opinion predating the window. Autocorrelation is extreme: 13 of the 25 companies
  fire 8 to 12 filings each.
  Decision, by the rule "protect the evidence":
  1. The clean timing event (fresh distress onset, the thesis's whole premise, D-063) fires 11 times over three years,
     far below the 50-event floor and sparser than E14 (58) and I6 (21). A scored run is pre-determined
     INCONCLUSIVE-by-floor and the pre-registered company-block null would be degenerate on so few one-per-company draws
     (the E14 sparse-null class, D-024).
  2. The only count-clearing framing (every flagged filing, 154) sits on 25 companies observed about six times each. A
     going-concern opinion is a persistent cross-sectional level, not a dated timing event — the exact B1/B2/J9/X1/E1/E5
     company-trait failure mode (LESSONS 1, 12, 15) the thesis claimed to sidestep, on a weak ~25-block null with extreme
     within-company autocorrelation. The D-063 premise ("a clean timing event, not a persistent level") is empirically
     false in this data.
  3. So the trusted estimator (fresh onset) is unpowered and the only powered estimator (every filing) is the trap. This
     is the I6 shape (D-042): drop rather than spend the one-shot `fish.score` and the one-thesis slot on a test whose
     strong-looking cross-sectional stats would invite the misreading the lessons warn against. The universe cannot
     widen without new priced small/mid data (an operator download) or the locked holdout, neither available here.
  Alternative weighed and rejected: PROCEED to a pre-registered scored run on the 154-event every-filing set with the
  company-block null, carrying an honest "likely INCONCLUSIVE / company-trait" disclosure (the E14 precedent, which did
  proceed). Rejected because E14 at least tested a genuine per-event severity gradient at 58 events, whereas E13's dense
  framing is a 25-company persistent level with a near-degenerate null — it has less information than E14 and re-runs an
  already-exhausted failure mode. Dropping at the gate protects the evidence better and frees the slot for a
  not-yet-exhausted idea. Standalone value (modified/going-concern opinions are rare and firm-concentrated in the listed
  small/mid universe) is captured in `e13/EVENT-SET.md` and `event_set.json`. T-018 set status: dropped. The one-thesis
  slot is now free; P-001 is ready again on the next run (not this one — the one-step cadence, the T-012/T-013/T-014
  precedent). No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched.

## 2026-11-22 (cont.)

- D-065 (agent, by delegation) P-001 next thesis pick: E10, short-term debt share as a refinancing / rollover-risk
  signal (catalog family E). The new task is T-019. The idea queue asks for the idea with the clearest economic
  mechanism and the cheapest clean data; the overriding rule is "protect the evidence". I pick E10 from the 2026-11
  signal catalog.
  The measure is a ratio in [0,1]: short-term loans and debentures (BPP 2.01.04) over total loans and debentures
  (2.01.04 + 2.02.01). A high and rising share means the firm must refinance soon. Over 2023-2025 the Selic sat near
  15%, so a near-term rollover is punishing, which is a documented distress / under-performance channel (the
  debt-maturity and refinancing-risk literature: Almeida, Campello, Laranjeira and Weisbenner 2012; Valenzuela 2016).
  The test scores the signal cross-sectionally at each J9 rebalance date, so the company-block null is the correct null
  and a PASS is a ranking result, not a timing signal (LESSONS 12, 15).
  Decision, by the rule "protect the evidence" and the two P-001 criteria:
  1. Mechanism. Rollover risk is a clean negative predictor with a known literature and a sharp sign, and it is
     specific to the 2023-2025 high-rate regime the sample sits in. It is economically distinct from the two E-family
     tests already run: E1 (aggregate accruals, FAIL, D-054) and E5 (receivables-vs-revenue quality, FAIL, D-061) both
     read the income statement and working capital; E10 reads the financing structure alone.
  2. Cheapest clean data. The two inputs are structured balance-sheet codes (BPP 2.01.04, 2.02.01) already inside the
     on-disk DFP zips (../deep-research/raw/dfp/) and ITR zips (j9/itr-zips/) that x1/build_fundamentals.py already
     reads with the point-in-time first-DT_RECEB machinery (LESSONS 17, 20). No operator download, no PDF parse, and no
     free-text match, so no C-068 / LESSON 9 text trap. Quarterly computation from the ITR is possible, which adds
     within-company time variation.
  3. The row least pre-doomed to the two failure modes the arc has shown. (a) Sparsity: the density probe this run (see
     below) finds 451 listed companies carrying both codes in DFP 2024 alone, so the 217-root J9 subset will be about
     E1/E5 scale (about 200 names, 176 to 198 per date over the 10 J9 dates) and clears the >=50 floor several times
     over. It is not the I6 (21) / E13 (11 fresh onsets) sparse-null DROP. (b) Static company-trait collapse: the SHARE
     has a sector / funding-style component (retailers fund short, utilities fund long), so the LEVEL carries a trait
     part, but the CHANGE of the share (a firm shifting toward short funding as it fails to refinance long) is a
     within-company flow with a distress sign. The PREREG will carry the within-company split and the signal-shift
     placebo in the SEARCH, not only the audit (LESSON 15), as E1 and E5 did, and the event-set gate will measure the
     between / within variance share (E1 0.47, E5 0.39) before any join. A bounded ratio in [0,1] also removes the
     denominator-blow-up robustness risk (LESSON 9) that E8 and E9 carry.
  4. Why not the catalog alternatives. E2 (cash-flow accruals) is a near-duplicate of the failed E1 (D-056). E3 and E4
     (Beneish M, Dechow F) are composites built from the accrual and receivables inputs that already failed in E1 and
     E5. E6 (intangibles growth) and E7 (capex / depreciation) are narrower quality signals with a weaker direct return
     sign in small caps. E8 (interest coverage) and E9 (net debt / EBITDA) share E10's financing-distress mechanism but
     both have an unbounded denominator that blows up or flips sign for near-zero-EBIT or near-zero-expense firms
     (LESSON 9), and E9 needs the DVA depreciation member; E10's bounded ratio is cleaner. E11 (supplier finance) is a
     notes-only free-text match ("risco sacado"), the C-068 trap, where absence is not zero. E12 and E13 (auditor
     opinion, going concern) are the sparse-null class E13 just dropped for (D-064). The remaining I-family timing
     events (I2, I3, I5, I7, I8, I9, I10, I11) are sparse, PDF-gated, or routine-versus-distress confounded (I7 and I11
     rejected D-063). The J, K, P and R families are cross-sectional graph and fine traits, the B1 / B2 / J9 / K1
     known-fail company-trait family. The M and U families need options, price-microstructure or external-mirror data
     not confirmed on disk, so they fail "cheapest clean data". E10 beats all of them on the two criteria at once.
  Signal-side verification this run (C-012 / C-050, signal side only, NO return joined, no fish.score, no prereg): the
  DFP zips 2021-2026 and the ITR zips are on disk; the BPP_con member carries the standard CD_CONTA column; DFP 2024
  BPP_con holds 906 rows at code 2.01.04 and 926 at 2.02.01, which resolve to 451 distinct listed companies carrying
  both codes at the ÚLTIMO exercise (427 with positive total debt, 93% with a positive short-term leg). Invariants
  intact: fishing/ledger.csv 150 data rows with 0 E10 / E9 / E8 rows (positive control: the grep returns the real rows,
  C-050), holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55. No return joined, no fish.score ran,
  no prereg signed.
  This puts exactly one new thesis in flight (T-019), so the one-thesis rule holds. The next step is the event-set
  characterization and the PROCEED / DROP feasibility gate (the E1 / E5 / E13 pattern), on a later run, signal side
  only. Do NOT start P-001 again while T-019 is in flight. No frozen PREREG, SURVIVORS entry, search ledger row, or
  holdout was touched.

- D-066 (agent, by delegation) T-019 E10 event-set + feasibility gate: PROCEED to the pre-registration. Wrote and ran
  `BASE/e10/characterize_events.py` (output `e10/event_set.json`, write-up `e10/EVENT-SET.md`). Signal side only: no
  return joined, no `fish.score` call (0 E10 rows in `fishing/ledger.csv`, positive control: 150 real data rows present,
  C-050), no prereg signed, holdout untouched (`b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05 21:42:55 before
  and after). The signal is the short-term debt share = BPP 2.01.04 / (2.01.04 + 2.02.01), a bounded ratio in [0,1],
  from the one annual DFP base delivered `<= E`, over the 217 J9 roots, reusing the `x1/build_fundamentals.py`
  point-in-time machinery.
  Findings (all signal side): (0) LAYOUT GUARD found on disk — the code 2.02.01 is "Depósitos" for 10 banks and 2.01.04
  is "Capitalização" for 2 insurers (the E5 financial-layout trap), so both codes must carry the description
  "Empréstimos e Financiamentos"; the guard drops 0 J9 events (no financials in J9) but is mechanically required. (1)
  Dense: 1,804 computable rows, 207 companies, 170-193 names per date, the `>= 50` floor cleared 3.4x on the thinnest
  date — matches E1/E5, the opposite of the I6 (21) / E13 (11) sparse DROP. (2) LESSON 9: 14 rows carry total debt below
  R$ 1 mi and 21 below R$ 10 mi; the share pins at 0/1 for near-debt-free firms (root 14110585 share 1.000 on R$ 132k,
  root 26345998 on R$ 547k), so a pre-registered minimum-debt floor is mandatory. (3) between-company variance share =
  0.78 (vs E1 0.47, E5 0.39, the most trait-like of the arc; lag1 0.92, 78% same-base pairs) — the level is a stable
  funding-style trait. (4) the CHANGE (delta) is mean -0.006, symmetric (921 up / 852 down), carrying no
  distress-directional flow. (5) nearly orthogonal to the failed E1 (Pearson -0.146) and E5 (Pearson -0.049), not a
  re-test. (6) 26 sectors, top-1 13.5%, moderate.
  Decision, by the rule "protect the evidence":
  1. PROCEED. E10 meets none of the harness's actual DROP triggers (all prior DROPs were sparsity of the clean
     estimator — I6, E13; or look-ahead; or data-unavailability). E10 is dense with a well-powered, non-degenerate
     company-block null (207 companies, not E13's ~25-block degenerate null). Its primary is explicitly a
     cross-sectional RANKING claim, for which the company-block null is the correct null (the X1 D-018 framing), and a
     trait-dominated level (Finding 3) is CONSISTENT with a ranking claim, not disqualifying — unlike B1/B2/J9/X1, which
     CLAIMED a timing effect and were refuted by the trait finding. A dense test with the correct null, the mandatory
     within-company split and signal-shift placebo, a pre-registered minimum-debt floor, and the untouched 2021-2022
     holdout yields a crisp honest verdict either way (the E1/E5 posture), closes a cataloged hypothesis (rollover
     risk), and risks nothing on the one-shot holdout (which opens only on a conjunctive-bar search PASS a funding-style
     tilt is very unlikely to clear).
  2. The LEVEL stays the single primary; the CHANGE stays report-only (D-065 concern 3). The gate showed the level is
     trait-dominated, which is the pre-committed condition under which the change would be elevated — but the change is
     mean-zero symmetric noise (Finding 4), so elevating it would be strictly worse. Keeping the change report-only and
     the level primary is decided at the gate, before any return join, so it is not a post-result spec change (LESSON
     21). This also keeps ONE primary (no I12 two-arm multiplicity).
  3. The prereg MUST pin: the layout guard (Finding 0), a minimum-total-debt floor plus a winsorize/bounded-share
     robustness pin (Finding 1, LESSON 9), the sign convention (-share), the mandatory within-company split and
     signal-shift placebo with the 0.78 between-share disclosed as the central limit (Finding 3, LESSONS 12/15), the
     company-block null via fish.score keyed (root, date) with the 3-annual-cycle dependence disclosed (LESSON 3), total
     returns in the holdout (rule 4), and the bar `p_block < 0.01`, `rho > 0`, same sign each year, holds without the
     top company, `>= 50` events.
  Alternative weighed and rejected: DROP at the gate (the E13 precedent, D-064). Rejected because E10, unlike E13, is
  DENSE and its null is well-powered and non-degenerate; the 0.78 between-share is a low-prior disclosure for a ranking
  claim, not the sparsity/degeneracy that justified the E13/I6/E14 DROPs. The honest prior of a PASS is the lowest of
  the arc (a funding-style trait close to a sector tilt, six prior traits failed), but low prior is not a DROP reason —
  E1 and E5 proceeded on low priors and produced valuable clean FAILs, and the evidence (holdout) is never at risk.
  Standalone value (the signal-side layout guard, the trait-dominance, the micro-denominator floor) is captured in
  `e10/EVENT-SET.md` and `event_set.json`. T-019 stays status: ready, owner: agent; the next step is to write and sign
  the PREREG before any join, on a later run (the one-step cadence, the E5/E13 precedent). No frozen PREREG, SURVIVORS
  entry, search ledger row, or holdout was touched.

- D-067 (agent, by delegation) T-019 E10 pre-registration: SIGNED. Wrote and froze
  `BASE/PREREG-E10-short-term-debt-share.md` before any join of the short-term debt share with a return. sha256
  537f0ff9dc6f1128bf09441227e5066940c21830bf0b10068b5550f2734b835f, bytes snapshotted to
  `prereg_snapshots/537f0ff9...835f.md` (LESSON 19, store not hash; snapshot re-hashed and matches), signature file
  `PREREG-E10-short-term-debt-share.md.signature`, signed_at_utc 2026-11-22T08:11:45Z, the 6 h agent-work cap starts at
  the signature. Verified first (C-012 / C-050): 0 E10 ledger rows in `fishing/ledger.csv` (positive control: 150 real
  data rows present, last row E5-primary, so the grep works), holdout `b2/px_acn_holdout.parquet` mtime unchanged
  2026-11-05 21:42:55.
  Decision, by the rule "protect the evidence": sign. The spec is complete, deterministic and pre-join, and it encodes
  the relevant lessons: dates from the delivery date (LESSONS 2, 20), the point-in-time annual DFP base reusing
  `x1/build_fundamentals.py` (LESSON 17), the company-block null for a cross-sectional ranking claim (LESSONS 3, 12,
  15), the (root, date) key with the `fish.block_p` no-raise check (LESSON 13), total returns vs BOVA11 from the J9
  pipeline (rule 4, LESSON 6), and the locked 2021-2022 holdout run once only after a search PASS (rule 5, LESSON 7).
  The prereg pins all nine items the event-set named (`e10/EVENT-SET.md`). Three choices had latitude and were decided
  now, pre-join and pre-result (0 E10 rows), so none is a spec change after a result (LESSON 21, rule 7):
  1. The minimum-debt floor (Finding 1, LESSON 9) is pinned at total loans and debentures `st + lt` below R$ 10 million
     excluded, counted. Chosen on the economic ground that rollover risk needs material debt, and a round threshold for
     a small or mid-cap. It drops the 21 near-debt-free micro-filers the event set flagged (a firm pinned at share 0 or
     1 on a few hundred thousand reais of debt is noise). The R$ 1 million floor and the no-floor version are report-only
     sensitivities (they must move the verdict nothing material). The share is bounded [0, 1] and the verdict is a rank
     statistic, so no winsorization of the SIGNAL enters the verdict (rank-invariant); the report-only GAP uses a
     winsorized-return bound, the E5 posture.
  2. Drop the 2023-12-08 near-duplicate date, keep 2023-11-30, 9 effective rebalance dates. Identical mechanism and
     precedent to PREREG-E1 (D-051) and PREREG-E5 (D-058): E10 reads only the annual DFP base, no new annual DFP is
     delivered in the 8-day window, so both dates select the same FY2022 cross-section and the two 12-month windows
     overlap ~97%; scoring the identical cross-section twice double-weights it and fakes a second 2023 observation. The
     more conservative, precision-protecting choice. The all-10-dates version is a report-only sensitivity.
  3. Total returns in the search, not price-only. A one-line deviation from EVENT-SET item 7 (which pre-suggested
     price-only), decided pre-join on the mechanism: at a 12-month horizon the price-only bias is large and asymmetric
     (LESSON 6), and the direct 12-month analogs X1-primary, E1-primary and E5-primary all scored total returns. Strictly
     more conservative, mirrors PREREG-E1 (D-051) and PREREG-E5 (D-058).
  The honest central limit is pinned up front: the level is 78% a between-company trait (the most trait-like of the arc),
  so the primary is a cross-sectional funding-style RANKING claim read by the correct company-block null, and the
  mandatory within-company split and signal-shift placebo (LESSONS 12, 15) describe a PASS, they do not rescue it. The
  prior of a PASS is the lowest of the arc (six prior traits failed), disclosed; the untouched holdout protects the
  evidence either way. This keeps exactly one new thesis in flight (the one-thesis rule holds). Alternative weighed and
  rejected: DROP without a prereg on the low prior. Rejected because the test is dense with a well-powered null, signing
  before the join is the strongest evidentiary position (rule 1), and an honest clean FAIL or INCONCLUSIVE closes a
  cataloged hypothesis (rollover risk) while risking nothing on the one-shot holdout. No frozen artifact was edited
  (PREREG-E10 is now frozen and unchanged). Next: a new task step, `e10/BUILD-E10.md` (the construction-decisions doc,
  dated before any code and any join), then the panel build, then one scored `fish.score` run, then the mandatory
  fresh-context audit.

## 2026-11-22 (cont.)

- D-068 (agent, by delegation) T-019 E10 construction-decisions doc: wrote and dated `BASE/e10/BUILD-E10.md` before any
  code and before any join of the share with a return (the `e5/BUILD-E5.md`, `e1/BUILD-E1.md`, `i12/BUILD-I12.md`,
  `i1/BUILD-I1.md`, `e14/BUILD-E14.md`, `x1/BUILD-X1.md` and `j9/DECISIONS.md` analog). The frozen PREREG-E10 (sha256
  537f0ff9...835f, D-067, confirmed intact on disk this run) fixes the measure, sign, 9 effective dates, layout guard,
  R$ 10 mi floor, null, bar and verdict; BUILD-E10 fills the construction below them.
  Decision, by the rule "protect the evidence": freeze the construction now, dated and before the join. A construction
  choice made after the result is a spec change after the freeze (LESSON 21). Writing the choices down before the join
  keeps them out of reach of the result, and names the exact source, column and rule so the mandatory fresh-context audit
  (rule 6) and the blind-replication axis can check the code against them. The E10-specific construction choices, each
  pre-join and pre-result:
  1. The share is NOT persisted per-event, so `build_e10.py` REUSES the `e10/characterize_events.py` functions (`root`,
     `read`, `pick`, `to_float`, `load_store`, `share`, `panel_e10`) bit for bit to recompute
     `share = st_t / (st_t + lt_t)` per (lr, e) from the single annual DFP base delivered <= E, with signal = -share. No
     re-implementation and no new formula, so the panel reproduces the characterized values exactly (verified at the build
     step against `event_set.json`). The layout guard (`panel_e10` already sets `financial_layout` from the `DS_CONTA`
     field, not free text, so the C-068 / LESSON 9 text trap does not apply to the signal side) is reused as-is; the
     R$ 10 mi floor is applied in `build_e10.py` after the share, because `panel_e10` was written before the prereg and
     does not floor.
  2. The 12-month TOTAL excess return join (`ret_total - bova` from `j9/events_j9.csv`, D-067, not price-only, LESSON 6),
     read only at the join step. The 2023-12-08 drop (an exact FY2022-base duplicate of 2023-11-30, 193 computable E10
     rows), the (lr, e) key and uniqueness assertion (LESSON 13), and the no-j9-event integrity count (expect 0), all
     reused from the E1 / E5 build.
  3. The mandatory trap-defense (within-company demean + circular-shift placebo, LESSONS 12, 15) is computed inline with
     `fish.spearman`, NOT a second `fish.score` call, so the ledger keeps exactly one E10 row; it classifies a PASS and
     never flips the mechanical verdict (the company-block null is the valid null for a cross-sectional ranking claim, the
     X1 D-018 framing). Finding 2 (0.78 between-company) is disclosed up front: the within split is expected weak and does
     not refute the ranking claim.
  4. The report-only reads pin ONE primary: the quintile GAP (rank by share ascending, k_d = max(1, floor(0.2*n_d)),
     tie-break (share, lr); lowest-share = predicted winners, highest-share = funds short = predicted losers), the
     winsorized-return GAP, the median spread, leave-one-out, the minimum-debt-floor sensitivity (R$ 1 mi and no floor),
     the all-10-dates sensitivity, a one-line winsorized-SIGNAL rank-invariance note (the share is bounded [0,1] with no
     tail, so no signal winsorization enters the verdict), the sector read with the two construction and machines spelling
     variants normalized, the quintile tails, and the CHANGE companion (`delta = share_t - share_tm1`, scored signal
     -delta, via `fish.spearman` + `fish.block_p` directly, report-only per Finding 3, the I12 two-arm lesson).
  Verified on disk (C-012/C-050): the ledger holds 151 lines (header + 150 tries) with 0 E10 rows (positive control:
  the name is in column 2 after the timestamp, so the match anchors on `,E10-` returning 0 while `,E5-` and `,E1-` each
  return 1 — a true absence, not a wrong-anchor artifact), `j9/events_j9.csv` carries `ret_total`/`bova`/`sector` over
  1,879 events, `fish.py` exposes `score`/`block_p`/`block_p_stratified`/`spearman`, the DFP zips 2021-2026 are present,
  `x1/build_fundamentals.py` is present, and the locked holdout `b2/px_acn_holdout.parquet` mtime is unchanged
  (2026-11-05 21:42:55). Did NOT write `build_e10.py` or call `fish.score` this run (the one-step cadence; this run wrote
  BUILD-E10). No frozen PREREG, SURVIVORS entry, search ledger row, or holdout was touched. Next: `e10/build_e10.py`
  (the panel build, BUILD-E10 section J step 1), in a later run, then one scored `fish.score` run, then the mandatory
  fresh-context audit.

## 2026-11-22 (cont.)

- D-069 (agent, by delegation) T-019 E10 panel build, result and the one-step cadence. Wrote and ran
  `BASE/e10/build_e10.py` (BUILD-E10 section J step 1). It reconstructs the short-term debt share per J9 event by reusing
  the `e10/characterize_events.py` functions (`root`, `read`, `load_store`, `panel_e10`, `pick`, `share`, `to_float`) bit
  for bit, applies the layout guard (item 10a, in `panel_e10`) and the R$ 10 million minimum-debt floor (item 10b, in
  `build_e10.py` after the share), joins the 12-month total excess return (`ret_total - bova`, item 5), applies the
  9-date drop of `2023-12-08` (item 4) and the computability drops (item 9), asserts the (`lr`, `e`) key uniqueness
  (item 3, LESSON 13) and the no-j9-event integrity count (item 7), and writes `e10/events_e10.csv`
  (1,879 rows: 1,592 scored, 75 non-computable, 193 on the dropped `2023-12-08` date, 19 below the floor) and
  `e10/build_e10_counts.json`. It calls NO `fish.score` and reads NO holdout (`build_e10.py` imports no fish).
  Reconciliation vs `event_set.json` is all-pass (C-012): computable primary 1,804; non-computable 75 (miss breakdown
  72 total loans+debentures <= 0 plus 3 no-DFP-delivered-<=E, matching the characterization); `2023-12-08` computable
  193; the all-10-date sub-floor characterization reproduces (21 rows below R$ 10 mi, 14 below R$ 1 mi); rows sum 1,879;
  scored + floor-drop + no-return == computable-on-9-dates (1,611); every scored (`lr`, `e`) key unique
  (`fish.block_p` will not raise); no-j9-event 0; individual basis 0; bank/insurer layout 0. Panel = 1,592 scored cells,
  203 companies, 9 effective dates, 168 to 189 names per date (the >= 50 floor cleared about 3.4x on the thinnest date).
  The floor drops 19 of the 21 sub-R$ 10 mi rows; the other 2 fall on the dropped `2023-12-08` date and are counted
  there (the date removes the whole duplicate cross-section first). Hand-checked root 14110585 bit for bit against the
  characterize extremes (share to 4 dp, `total_debt` exact): all 10 of its micro-debt rows (R$ 132 k to R$ 846 k total
  debt) are dropped by the floor or the date, none scored, as the floor requires.
  Decision, by the rule "protect the evidence": do NOT score in the same run that built the panel. The one scored
  `fish.score` call is an irreversible one-shot ledger write, so it runs fresh in a later run, not in the same context
  that just built and inspected the panel (same-context confirmation bias; the one-step cadence and BUILD-E10 section J
  separate the build from the scored run). This is the E14 (D-023), E1 (D-053) and E5 (D-060) precedent.
  Verified (C-012/C-050): exactly 0 E10 rows in `fishing/ledger.csv` (150 data rows, positive control `,E5-` and `,E1-`
  each return 1, so the 0 is a true absence), holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05 21:42:55.
  No frozen PREREG, BUILD-E10, SURVIVORS entry, search ledger row, or holdout was touched. Files: `e10/build_e10.py`,
  `e10/events_e10.csv`, `e10/build_e10_counts.json`.

## 2026-11-23

- D-070 (agent, by delegation) T-019 E10 short-term debt share scored search run (BUILD-E10 section J step 2, the D-069
  next step), its verdict and the no-holdout choice. Wrote `BASE/e10/score_e10.py` and ran it once. It scores the frozen
  share panel (`e10/events_e10.csv`, 1,592 cells over the 9 effective dates) through a single
  `fish.score(name="E10-primary", family="E10", returns="total", n_perm=2000, seed=11)` call, which appended exactly one
  row to `fishing/ledger.csv` (the `E10` prefix). The verdict is read off the returned dict per BUILD-E10 item 15 (the
  PREREG-E5/E14/J9 bar verbatim), not the `survivor` flag: Fama-MacBeth is dropped (PREREG; the J9 audit showed FM
  invalid on overlapping dates). The mandatory trap-defense (within-company split, circular-shift placebo), the
  report-only reads (GAP, winsorized, median spread, leave-one-out, floor sensitivity, all-10-dates, sector, tails) and
  the report-only CHANGE companion (`delta`) are computed inline with `fish.spearman` / `fish.block_p` directly, so the
  ledger keeps exactly one `E10` row. The locked 2021-2022 holdout was never read.
  VERDICT INCONCLUSIVE (pending the mandatory fresh-context audit, rule 6). The scored run: rho +0.0848, company-block p
  0.0265 (stratified 0.0945), years_same_sign False (by year 2023 +0.028 / 2024 -0.008 / 2025 +0.194), rho_without_top
  +0.0721 (top 38456921), 1,592 events, 203 companies, 9 dates, fm_mean 0.093 / fm_p 0.0569 (ignored). Not a PASS: the
  company-block p 0.0265 does not clear the strict 0.01 bar AND the sign is not stable across the three years. Not a
  FAIL: rho 0.0848 > 0.02 and p_block 0.0265 < 0.05. So INCONCLUSIVE. The honest read, as the PREREG disclosed up front:
  the level is 78% a between-company funding-style trait, so a weak, unstable cross-sectional tilt is the expected
  outcome, not a tradeable rank (six prior cross-sectional traits produced no tradeable rank in this universe). The
  trap-defense classifies, it does not flip: within-company rho_within -0.03 over 1,585 demeaned pairs (92 of 196
  multi-date companies carry their own positive within sign), the circular-shift placebo max|rho| 0.128 stays as strong
  as the true 0.0848 for the low shifts -> a between-company reading, not within-company timing (the expected B2/J9/X1
  shape given the 0.78 between-company share). Report-only magnitude: GAP +19.16 pp (2023 +8.4 / 2024 +5.9 / 2025 +35.1,
  dominated by one year), winsorized GAP +19.21 pp, median spread +11.71 pp, leave-one-company-out rho min 0.0721 / max
  0.0949; the R$ 10 mi floor moves nothing material (R$ 1 mi floor p 0.0235, no floor p 0.0165); all-10-dates rho 0.0807
  p 0.0275; sector-neutral (within-(sector,date)-demeaned) rho 0.0947 over 24 sectors (top-1 15.6%, top-5 52.8%);
  quintile tails low-share mean -0.152 vs high-share mean -0.339, per-date GAP sign test 8+/1- p 0.039; the CHANGE
  companion (`delta`, signal -delta) rho +0.0275 p 0.0965 (mean-zero, weak), report-only, never promoted.
  Decision, by the rule "protect the evidence": do NOT open the holdout. An INCONCLUSIVE search is not a survivor, and
  hard constraint 1 opens the holdout only for a survivor that passed the search bar under its frozen spec. Spending the
  one-shot 2021-2022 holdout on a non-survivor would waste the locked evidence (the T-002 precedent, D-001). No
  `fishing/fish.py` edit (rule 7; the FM/survivor behaviour is as designed), no second `fish.score` call, no spec change
  after the result. The next step is the mandatory fresh-context audit (rule 6, BUILD-E10 section J step 3), then the
  `research/INDEX.md` E10 row, then T-019 closes done.
  Verified (C-012/C-050): a read-only pre-flight (import the module, which does not call `fish.score`; preview the
  primary via `fish.block_p`/`fish.spearman` directly) ran clean and left the ledger at 0 E10 rows before the official
  run, so the one-shot write was not risked by a late code bug. After the run: `fishing/ledger.csv` grew 151 -> 152
  lines with exactly 1 `E10-primary` row (positive control `,E5-` and `,E1-` each 1, so the count is a true presence),
  and the locked holdout `b2/px_acn_holdout.parquet` mtime is unchanged 2026-11-05 21:42:55. No frozen PREREG-E10,
  BUILD-E10, SURVIVORS entry, prior search ledger row, or holdout was touched. Files: `e10/score_e10.py`,
  `e10/results_e10.json`, `e10/RESULTS-E10.md`.

- D-071 (agent, by delegation) T-019 E10 mandatory fresh-context audit (AGENTS rule 6, the D-070 next step), its
  round-1 result, the FAIL-boundary disclosure, the no-holdout choice, and closing the audit at round 1. Pinned the 9
  audited files by sha256 (`audit-e10/r1/SHAS.txt`, all intact; `PREREG-E10` matches the frozen `537f0ff9`, `fish.py`
  matches `d5aebe50`) and ran four fresh-context auditors on the canonical axes read verbatim (correctness from
  `audit-convergence`, plus `quant-harness/axes/` look-ahead, stats-validity, blind-replication), each barred from the
  locked holdout and from writing outside its scratch dir, then the canonical false-positive evaluator. Recorded
  `audit-ledger record keranos-e10-debtmaturity 1 --real 1 --latent 0 --fp 3 --repo .../e10 --budget 3` (rounds=1,
  clean_streak=0, state=CONTINUE; scoped to `e10/` because `keranos-x1-redflag` still holds the BASE path, the
  E14/E1/E5/I12 precedent).
  Result: correctness ZERO; look-ahead ZERO (0 of 1,592 scored events use a DFP base delivered after E; the restatement
  fallback reaches backward to the prior annual base, never forward); blind reconciled bit-for-bit (the 1,592 scored rows
  an identical set, max |diff| 0.0 on share/signal/excess/total_debt, rho +0.08476, INCONCLUSIVE reproduced, counts
  1,879 -> 1,804 -> 193 -> 19 -> 1,592). Stats raised one MEDIUM + two LOW, all ruled FALSE-POSITIVE by the evaluator;
  one REAL LOW came from blind. REAL=1 LATENT=0 FALSE-POSITIVE=3.
  The decision, by the rule "protect the evidence": the honest record must not read as a near-miss at the 0.01 bar. The
  stats S-1 finding is true and load-bearing for the characterization: `item15_verdict` reads the NON-stratified
  company-block p 0.0265, but that null is off-centre on this unbalanced panel (LESSON 14: 0 of 2,000 permuted draws
  match the observed 1,592 rows, null mean -0.0131), and the frozen PREREG (lines 137-138) pre-commits that near the bar
  the stratified value is the one read. The valid same-sample stratified p is 0.0945, which fires the FAIL rule
  (p >= 0.05). So the PREREG-compliant near-bar reading is FAIL. This is strictly MORE adverse than the mechanical
  INCONCLUSIVE, so adopting it is not tuning (rule 7 / LESSON 21 guard against adopting a BETTER post-freeze result; this
  adopts the frozen spec's own pre-committed rule and produces the WORSE result), and INCONCLUSIVE and FAIL both mint no
  survivor, so no holdout opens either way. I therefore recorded the verdict as "INCONCLUSIVE as the frozen code computed
  it; FAIL-boundary under the valid same-sample null" in RESULTS-E10.md and INDEX, rather than leaving it as an
  unqualified near-bar INCONCLUSIVE. The evaluator's FALSE-POSITIVE ruling on S-1 (outcome-invariant, both nulls logged,
  PASS independently blocked, the I1 S-1 class) is consistent with this: it is not a holdout-gating defect, but the
  measurement is surfaced, not buried. S-2 (FM Newey-West p rises with lag, confirming the PREREG's drop of FM is
  justified) and S-3 (significance is sector-composition-dependent, sign never flips, sharpens the disclosed 78%
  between-company limit) are FALSE-POSITIVE restatements of disclosed/intentional choices.
  The one REAL finding (B-1, LOW, report-only): the `miss_breakdown` counter omits the 3 "no-DFP-delivered-<=E" rows
  (root 43776517) because `characterize_events.py` returns before the counter loop while the bank/insurer branch
  increments first, so the published breakdown sums to 72 while `non_computable_rows` is 75. No verdict-entering number
  is affected (the 75 and the 1,804 computable are counted independently in `build_e10.py`, and the 3 rows are inside the
  75). By rule 7 the frozen run was NOT re-run; the one-line counter fix (move the increment before the early return) is
  a named future harness follow-up for E-family reuse, not a patch to this result.
  Closed the audit at round 1: the one REAL finding is a verdict-neutral reporting counter, so a round 2 chasing two
  consecutive clean rounds is not worth the budget for a frozen non-survivor run (the X1 / E14 / E1 / E5 / I12 precedent,
  C-097). A budget extension is the operator's call. No holdout opens (hard constraint 1: a holdout opens only for a
  survivor that passed the search bar under its frozen spec; E10 is not a survivor under any valid null).
  Verified (C-012/C-050): holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05 21:42:55, `fishing/ledger.csv`
  still exactly 1 E10 row (positive control `,E5-` and `,E1-` each 1). No frozen PREREG-E10, BUILD-E10, SURVIVORS entry,
  prior search ledger row, or holdout was touched. Files: `audit-e10/r1/{correctness,lookahead,stats,blind}/FINDINGS.*`,
  `audit-e10/r1/fp/EVAL.md`, `audit-e10/r1/SHAS.txt`, `e10/RESULTS-E10.md`, `research/INDEX.md`. T-019 closes done; the
  one-thesis slot is free for the next run (do NOT open P-001 in this same run).

## 2026-11-23 (cont.)

- D-072 (agent, by delegation) P-001 next-thesis pick: open T-020, catalog id I10 (fato-relevante burst as a
  disclosure-intensity timing signal). This run is NOT the run that closed T-019 (E10 closed in the prior
  `thesis-drain[2026-11-23b]` run, which stopped after closing it per the one-thesis cadence), so the slot is free and
  picking one new thesis now is compliant (never two new theses at once; T-020 is the only one in flight).
  The decision, by the P-001 rule "clearest economic mechanism AND the cheapest clean data" read through "protect the
  evidence": the arc has now run eight cross-sectional balance-sheet / distress TRAITS (A1, B1, B2, J9, E1, E5, E10, X1),
  every one FAIL or INCONCLUSIVE because the effect is a persistent BETWEEN-company level, not a timing signal
  (LESSONS 12, 15); and the thin event studies (E14, I1, I6, I12, E13) mostly FAILED or DROPPED on sparsity or the
  routine-vs-distress confound. So the evidence-protecting pick must escape BOTH failure modes: a WITHIN-company flow with a
  nameable sign, DENSE and STRUCTURED (no sparse DROP, no C-068 text trap), and already on disk (no download). I10 is the one
  catalog row that fits. It counts Fato Relevante filings off the structured `Categoria` field of the on-disk `cvm-cache/ipe/`
  index, framed as a burst against the firm's OWN trailing rate (a deviation, not a level), so it attacks the between-company
  trait dominance head-on and adds a disclosure-intensity dimension distinct from the eight traits. It is not a ninth trait.
  Rejected, each for a reason that LOWERS evidence protection relative to I10: FRE-9 net share issuance is the clearest-sign
  anomaly remaining (the net-stock-issues effect), but the share-count source is the FCA/FRE dataset, which is NOT on disk
  (the on-disk CVM mirror holds only `cvmref`, `ipe`, `itr`, `vlmo`, and DFP/CEIS/CNEP under `deep-research/raw/`), so it
  needs a download AND is exposed to the LESSON 17 "open-data holds only the latest version" look-ahead hazard — it fails
  "cheapest clean data" and carries a known trap. E6/E7 are narrow quality traits with a weak small-cap sign (D-065); E8/E9
  carry an unbounded denominator (LESSON 9); E11 is a notes text match (C-068); the distress-specific events I2/I7/I9 have
  the clearest sign but live in a keyword match over a sparse subset (text trap plus the E13 / I6 sparse DROP); I5 overlaps
  the dropped I6 and is text-gated; J/K/P/R are the company-trait family; M/U need data not on disk.
  Verified on disk this run (C-012/C-050, signal-side ONLY, NO return joined, no fish.score, no prereg): `Categoria =
  "Fato Relevante"` is dense (10,882 rows all companies 2022-2025; 6,189 on the 217 J9 roots, per year 1,493 / 1,456 /
  1,597 / 1,643; all 217 roots file at least one, joined on CNPJ first-8 at 100%), the per-(root, year) count has median 6 /
  mean 7.65 / max 86 over 809 cells (a trailing rate and a deviation computable for nearly every name at every J9 date, so no
  sparse DROP), and the within-company part is non-degenerate (204 roots with >= 3 years, median within-root stdev 2.12, 32
  roots with a clear burst year). The honest central risk, pinned up front and carried to the event-set gate: DIRECTION
  AMBIGUITY — a burst mixes good and bad news, so a signed signal can wash to zero; the prior of a PASS is modest and the
  event-set gate decides whether a one-sided distress read is defensible before any prereg. The untouched holdout protects
  the evidence either way.
  Invariants (C-012/C-050): `fishing/ledger.csv` 152 lines with exactly 0 I10 rows (positive control `,E10-` and `,E5-` each
  1, a true absence), holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05 21:42:55. No frozen PREREG, SURVIVORS
  entry, search ledger row, or holdout was touched. One step only: picked and feasibility-probed. Next step (a later run):
  the event-set gate `BASE/i10/characterize_events.py` + `EVENT-SET.md`, signal side only, before any prereg or join.

- D-073 (agent, by delegation) T-020 I10 event-set + feasibility gate: PROCEED to the pre-registration. Wrote and ran
  `BASE/i10/characterize_events.py` (output `event_set.json`, write-up `EVENT-SET.md`), signal side only: NO return column
  read (only the j9 signal columns `size` and `sector`; `ret_total`/`ret_price`/`bova`/`excess` never read), NO `fish.score`,
  NO prereg. The decision, by the evidence-protecting rule: PROCEED, because I10 is the first design of the arc whose scored
  signal is a genuine WITHIN-company flow, and the gate confirmed it with the data, not an argument.
  1. Measure pinned from the shape: the primary is `excess = n_recent - base_count*(90/365)`, a 90-day recent FR count
     against the firm's own 365-day base rate, from the structured `Categoria = "Fato Relevante"` IPE field, dated at the
     first `Data_Entrega` of a `Protocolo_Entrega` (LESSON 20; only 37 of 12,950 protocols are multi-version, so the dedup is
     near a no-op). The 180-day window is a disclosed robustness read, not a second primary (avoid the I12 two-arm
     multiplicity); `pois_z` and `level` are report-only companions; `ratio` report-only and flagged for the LESSON 9
     tiny-denominator risk.
  2. The core result (Finding 1): the one-way between-company variance share of the DEVIATION (`excess`) is 0.16 (84%
     within-company), the LOWEST of the arc, far below E10 (0.78, killed as pure trait), E1 (0.47), E5 (0.39); the LEVEL
     `n_recent` is 0.48 between-company (a trait, as feared), so the deviation framing is load-bearing and it works. The
     90-day window is more within-company than the 180-day (deviation 0.16 vs 0.30), so 90 d is pinned primary.
  3. Finding 2 clears T-020 concern 3: `excess` vs `size` Spearman is -0.037 (orthogonal), while `base_count` vs size is
     +0.31 and `level` vs size +0.21 (big caps do file more). The burst is not a size tilt in disguise.
  4. Density: 1,879 (root, e) cells, 217 companies, 10 J9 dates, 177-202 names per date, >= 50 floor cleared 3.54x on the
     thinnest date. 100% J9-panel coverage (a zero recent count is a valid low-intensity value). 216 cells carry a clear
     burst (n_recent >= 3 and excess >= 2). Not the I6 / E13 sparse DROP.
  5. The honest central risk (Finding 3), pinned before any return: DIRECTION AMBIGUITY. FR carries NO structured subtype
     (`Tipo` and `Especie` are empty for all 7,402 listed protocols), so good-vs-bad-news content is only in free text / PDF,
     which rule 8 and C-068 keep out. A signed one-sided signal rests entirely on the disclosure-intensity economic prior and
     a mixed burst can wash it to zero. Handled the I1 way: pre-register the sign (high burst -> lower return, scored -excess),
     disclose the two-sided risk, do not split direction after the result (LESSON 21). A null is a clean INCONCLUSIVE / FAIL.
  6. Cross-sectional-at-J9-rebalance form pinned (reuse the frozen J9 pipeline + company-block null); the event-study form is
     the noted alternative, rejected to avoid a post-hoc burst-onset threshold (LESSON 21). Panel keyed (root, e), FR deduped
     to first delivery; the 10 J9 dates are distinct so no LESSON 13 panel collision; the near-duplicate 2023-11-30 /
     2023-12-08 pair and the ~2-3 annual cycles are the LESSON 3 dependence, read through the company-block null.
  Alternative weighed and rejected: DROP at the gate (the E13 / I6 precedent). Rejected because I10 meets NONE of the
  harness's actual DROP triggers (sparsity, free-text keyword dependence, look-ahead, data-unavailability) and is the only
  within-company-flow idea in the queue; the direction-ambiguity risk lowers the PASS prior but does not disqualify a
  defensible pre-registered one-sided hypothesis, and the untouched holdout protects the evidence either way. The PASS prior
  is stated plainly as modest. C-012 hand-check: root 43776517 at E 2024-07-18 reproduces independently (n_recent 14, base
  14, expected 3.452, excess 10.548). Invariants (C-012/C-050): `fishing/ledger.csv` 152 lines, 0 I10 rows (positive control
  `,E10-` returns 1, a true absence); holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05 21:42:55. No frozen
  PREREG, SURVIVORS entry, search ledger row, or holdout was touched. Next step (a later run): write and SIGN
  `BASE/PREREG-I10-fato-relevante-burst.md` before any join of the signal with a return.

- D-074 (agent, by delegation) T-020 I10 pre-registration SIGNED. Wrote and froze
  `BASE/PREREG-I10-fato-relevante-burst.md` (sha256
  cae40e048323bc021de320ba3e2f9b7408673cfb350b6490e5dc063ceb213074, snapshot
  prereg_snapshots/cae40e04...3074.md per LESSON 19, signature PREREG-I10-fato-relevante-burst.md.signature with
  signed_at_utc 2026-11-23T08:15:18Z), before any join of the signal with a return. Verified first (C-012/C-050):
  fishing/ledger.csv 152 lines with 0 I10 rows (positive control `,E10-` = 1, a true absence), holdout
  b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55, the IPE index on disk covers 2022-2026, and the 10 J9
  rebalance dates with the 2023-11-30 / 2023-12-08 near-duplicate are present. No `fish.score` ran. No frozen artifact,
  SURVIVORS entry, search ledger row, or holdout was touched.

  Two design choices decided now, pre-join and pre-result, on the mechanism (not on any return, so not LESSON 21 / rule
  7 tuning):

  1. Return horizon = 21 trading days (primary), 63-day report-only. I10's scored signal is a transient within-company
     FLOW (event-set between-company share of the deviation 0.16, 84% within), so the forward window that reads it is
     weeks, not a year. The mechanism — a disclosure burst raises uncertainty and drives negative drift in thinly
     covered small caps — is short-horizon. This matches the EVENT-SET item 6 "price-only in the search" language (the
     E14 / I1 / I12 21-day convention) and the harness's already-validated 21-day abnormal-return machinery
     (b1/px_acn.parquet, abnormal vs BOVA11). A 12-month horizon (X1 / E1 / E5 / E10) would read the firm long after
     the burst reverted. So I10's return leg mirrors I1 / E14, not E10: price-only in the search (marked, LESSON 6 is
     small over 21 days), total return in the holdout (rule 4). A nice property of the short horizon: no J9 date's
     21-day forward window reaches the last search price on disk (2025-12-30), so there is no end-of-calendar
     truncation (unlike the 12-month tests).

  2. Drop the near-duplicate date 2023-12-08, keep 2023-11-30 (9 effective rebalance dates); the all-10-dates version
     is a report-only sensitivity. For I10 the 90-day burst windows of the two dates overlap about 91% (82 of 90 days)
     and their 21-day forward windows share most of December 2023, so the two cross-sections and their returns are
     near-identical; scoring both double-weights a near-duplicate 2023 observation in the pooled Spearman and the
     GAP-by-year and fakes a near-second 2023 draw when 2023 holds effectively one burst cross-section. This DIVERGES
     from EVENT-SET item 5 (which suggested keeping all 10 dates and leaning on the company-block null and
     `years_same_sign`): the company-block null handles the within-company cross-date dependence (a company's two
     near-identical rows stay in its block), but it does not undo the pooled double-weighting, so the conservative drop
     removes that precision inflation before any join and keeps I10 comparable to E1 / E5 / E10, which dropped
     2023-12-08 on the identical J9 schedule. Unlike E10 (the two dates select the identical annual base, Δ=0), the I10
     windows differ by 8 days, so dropping discards about 9% incremental information; the conservative principle
     dominates for a search feeding a one-shot holdout, and the all-10 sensitivity recovers it as a report-only read.

  The signed primary: `excess = n_recent - base_count*(90/365)` from the structured `Categoria = "Fato Relevante"` IPE
  field, dated at the first `Data_Entrega` of a protocol (LESSON 20), scored as `-excess` (one-sided, high burst ->
  lower return, a real anomaly gives rho > 0), cross-sectional at the 9 J9 dates over the 217 J9 roots, a 21-trading-day
  abnormal return vs BOVA11, the company-block permutation null through `fish.score` (one row per (root, date),
  LESSONS 3, 13, 14), with the MANDATORY within-company split and circular-shift placebo (LESSONS 12, 15). Bar: PASS =
  p_block < 0.01, rho > 0, the same sign in 2023/2024/2025, holds without the top company, >= 50 scored cells (the E10 /
  I1 / J9 bar verbatim). The 180-day window, the raw level, pois_z, ratio, the 63-day horizon and the GAP are all
  report-only, so the test pins ONE primary and carries no two-arm multiplicity (the I12 lesson).

  Two limits pinned up front. (a) DIRECTION AMBIGUITY is the central risk: a Fato Relevante carries no structured
  good-versus-bad subtype (`Tipo` and `Especie` are empty for all 7,402 listed FR protocols), so the one-sided sign
  rests entirely on the disclosure-intensity economic prior, and a mixed burst can wash the effect toward zero. The
  PASS prior is modest; a null is a clean INCONCLUSIVE / FAIL that closes the idea, with no post-result direction split
  and no `Assunto` keyword filter (C-068 / LESSON 9). (b) The holdout (2021-2022) needs the FR history back to about
  2020, which is not on disk (IPE on disk starts 2022), so a holdout build needs an operator IPE 2020-2021 download (a
  hard stop, constraint 5), and the holdout runs only after a search PASS; given the modest PASS prior this may never
  bind.

  Alternative weighed and rejected for each choice: for the horizon, a 12-month window reusing the J9 total-return
  columns (rejected — it misreads a transient flow and a 12-month price-only search would hit LESSON 6); for the date,
  keeping all 10 dates (kept as the report-only sensitivity, not the primary, for the double-weighting reason above).
  The untouched holdout protects the evidence either way. Next step (a later run): write and date `BASE/i10/BUILD-I10.md`
  (the construction-decisions doc) before any code and before any join, then build and verify the panel, then score
  once through `fish.score`. The 6 h agent-work cap starts at the signature (2026-11-23T08:15:18Z).

- D-075 (agent, by delegation) T-020 I10 BUILD-I10 dated. Wrote and dated `BASE/i10/BUILD-I10.md`, the
  construction-decisions doc (the `e10/BUILD-E10.md`, `i1/BUILD-I1.md`, `e14/BUILD-E14.md` analog), before any code and
  before any join of the signal with a return (LESSON 21). No `fish.score` ran, no holdout read, no frozen PREREG /
  SURVIVORS / ledger row edited. Verified first (C-012 / C-050): `fishing/ledger.csv` 152 lines with 0 `I10` rows
  (positive control `,E10-` and `,E5-` each 1, a true absence), holdout `b2/px_acn_holdout.parquet` mtime unchanged
  2026-11-05 21:42:55, `j9/events_j9.csv` 1,879 cells all carrying a non-empty `ticker` and `ret_total` (0 empties), and
  the `i10/event_set.json` per-date and variance numbers (between-company DEVIATION 0.1614, LEVEL 0.4837, size Spearman
  of `excess` -0.037, 2023-12-08 = 202 cells).

  BUILD-I10 fixes the construction gaps the frozen PREREG (sha256 cae40e04...3074) leaves open. I10 is a hybrid: the
  SIGNAL and NULL are the J9 / E1 / E5 / E10 cross-sectional-at-rebalance shape, and the RETURN is the E14 / I1 / I12
  21-trading-day event-drift leg from `b1/px_acn.parquet`. So the doc pins TWO genuinely new construction choices, both
  decided now pre-join and pre-result on the mechanism. (1) Ticker per cell: reuse the audited J9-resolved `ticker` from
  each `j9/events_j9.csv` cell and change only the exit horizon to 21 trading days, rather than re-resolving through
  `b1.load_fca` and a max-ADV pick (the I1 / E14 path). I1 and E14 needed the FCA path because their event sets were not
  the J9 panel; I10 IS scored on the exact J9 (root, date) panel, so reusing the J9 ticker keeps the I10 cross-section
  identical in membership to the audited E1 / E5 / E10 cross-sections and introduces no second resolution parameter that
  could diverge from the audited panel post-hoc. (2) Entry: `bisect_left(P.cal, E)`, the first trading day ON OR AFTER
  the rebalance date E (the I1 control-cell mechanics, the PREREG "on or after E"), NOT `b1.start_idx` (which is
  `bisect_right` = D+1, the I1 call-cell entry). The 90-day burst window is strict `[E - 90, E)`, so the full burst is
  public at E's open and entering at E (not E+1) uses no information unavailable before the open; the J9 dates are
  trading days, so `bisect_left` lands on E. Both choices protect the evidence: they are the minimal, least-tuned
  construction (reuse the frozen audited J9 resolution, swap only the horizon), decided before the signal joins a return
  (LESSON 21, rule 7), so neither can be picked to the result.

  Alternative weighed and rejected: the FCA max-ADV re-resolution (rejected, item 12 reason above) and a `bisect_right`
  D+1 entry (rejected, item 13 reason above; it would needlessly discard a day of drift and diverge from the "on or
  after E" PREREG). Next step (a later run): write `i10/build_i10.py` — reuse the `characterize_events.py` helpers to
  compute the burst, reconcile bit-for-bit against `event_set.json`, drop 2023-12-08, attach the j9 ticker and the
  21-day abnormal with the b1 liquidity / spike / end-of-calendar drops, assert the (root, date) key uniqueness, and
  write `events_i10.csv` + `build_i10_counts.json`, calling NO `fish.score` and reading NO holdout. The one-step cadence
  keeps the build out of this run. The 6 h agent-work cap runs from the PREREG signature (2026-11-23T08:15:18Z).

- D-076 (agent, by delegation) T-020 I10 scored once; VERDICT INCONCLUSIVE; no holdout. Wrote `BASE/i10/score_i10.py`
  (BUILD-I10 section J step 2) and ran it once. It called `fish.score(name="I10-primary", family="I10", rows,
  returns="price-only", n_perm=2000, seed=11)` on the 1,593 scored cells `[(lr, e, -excess, abnormal)]` of the 9
  effective dates, which appended exactly one `I10` row to `fishing/ledger.csv` (152 -> 153 lines, 0 -> 1 `I10` row,
  positive control `,E10-` = 1). Verdict read off the returned dict per BUILD-I10 item 18 (the PREREG
  E1/E5/E10/E14/I1/J9 bar verbatim), not the survivor flag (FM dropped, PREREG). Result: rho 0.05, company-block p
  0.0255 (stratified 0.047), years_same_sign False, rho_without_top 0.0442, events 1,593. INCONCLUSIVE: no PASS
  (p_block 0.0255 is not < 0.01, and the sign is not the same across 2023/2024/2025), and no FAIL (rho 0.05 > 0.02 and
  p_block 0.0255 < 0.05). This is the pre-registered likely outcome under the DIRECTION-AMBIGUITY limit (a Fato
  Relevante carries no structured good/bad subtype, so a burst that mixes good and bad news washes the signed effect
  toward zero; PREREG, EVENT-SET Finding 3). Trap-defense (descriptive only, there is no PASS to classify): rho_within
  0.035 (close to the pooled 0.05) and the circular-shift placebo max |rho| 0.0462 (as strong as the true rho), so the
  weak positive does not survive the placebo, consistent with noise rather than a within-company burst-timing flow.
  Report-only GAP +1.11 pp. Decision rule (protect the evidence): (1) NO holdout — the holdout opens only for a
  survivor that passed the search bar (hard constraint 1), and INCONCLUSIVE is not a PASS, so opening it would spend
  the one-shot sample on a non-survivor (rule 7); the locked `b2/px_acn_holdout.parquet` mtime is unchanged
  2026-11-05 21:42:55 (C-050). (2) NO tuning — the measure, sign, 9 dates, 21-day horizon, entry rule, null and bar
  are frozen in PREREG-I10 (sha256 cae40e04...3074, verified intact on disk) and BUILD-I10; nothing was added, dropped
  or retuned after the result, and the report-only reads are never promoted (rule 7, LESSON 21). (3) a C-012 guard ran
  BEFORE the ledger write: the script recomputes the 90-day burst from the `characterize_events` helpers and asserts it
  reproduces the frozen `events_i10.csv` excess bit for bit on every scored cell, so a wrong reimplementation would
  abort before writing the ledger (it passed). No frozen PREREG / SURVIVORS / ledger row / holdout touched; exactly one
  new `I10` row. The scored run and the mandatory fresh-context audit are separate steps (the D-023 one-step cadence,
  BUILD-I10 section J), so the audit is the next run; no `research/INDEX.md` row or result claim is made before it.
  T-020 stays in flight (the one-thesis slot is not free until the audit closes it). Files: `i10/score_i10.py`,
  `i10/results_i10.json`, `i10/RESULTS-I10.md`, one `fishing/ledger.csv` row.

- D-077 (agent, by delegation) T-020 I10 mandatory fresh-context audit, round 1, done; verdict UNCHANGED
  (INCONCLUSIVE, no survivor, holdout never opened). Ran the AGENTS-rule-6 audit on the `i10/` scope. Pinned the 10
  audited files by sha256 (`audit-i10/r1/SHAS.txt`, re-verified intact before AND after the round; PREREG matches the
  frozen cae40e04...3074, fish.py matches d5aebe50). Four fresh-context auditors read the canonical axes verbatim
  (correctness from audit-convergence; `quant-harness/axes/` look-ahead, stats-validity, blind-replication) plus a
  false-positive evaluator, each barred from the locked holdout and from `fish.score`, each writing only in its scratch
  dir. Ledger: `audit-ledger record keranos-i10-fato-relevante 1 --real 5 --latent 2 --fp 1 --budget 3` (rounds=1
  budget=3 clean_streak=0 state=CONTINUE). Scoped to `i10/` (the E10/E14/I1 precedent; the BASE scope is held by other
  families).

  Result. Correctness ZERO and blind ZERO: the blind auditor rebuilt the primary from the frozen PREREG+BUILD text alone
  and reconciled bit-for-bit (abnormal returns match to 0.0, excess to 1e-7; the one spec ambiguity — base window
  `[E-455, E-90)` — and the spike/missing-price guard both resolve in the run's favour against the b1 primitive,
  reproducing rho 0.05 / company-block p 0.0255 / scored 1,593 exactly). The FP evaluator confirmed PASS is blocked by
  TWO independent, recompute-verified conjuncts: p_block 0.0255 >= 0.01 AND years_same_sign False (2023 is a single
  cross-section at rho -0.0542, which no single-company or single-sector leave-one-out flips positive). The tempting
  companion `level` p 0.004 is pre-registered REPORT-ONLY and survivor-ineligible, so it cannot open the holdout.

  Findings (FP tally REAL=5 LATENT=2 FALSE-POSITIVE=1, none verdict-changing). The 4 REAL documentation findings were
  corrected in `i10/RESULTS-I10.md` as a dated note, with NO re-run and NO adoption of a better p (rule 7), and the
  frozen PREREG cae40e04 untouched: (1) the "near-balanced panel, the two nulls should almost agree" claim is measured
  false — only 124/212 = 58.5% of companies sit at all 9 dates, the two nulls bracket [0.0255, 0.047], and the
  designated primary (non-stratified 0.0255) is the more lenient of the two; both are 2.5-4.7x the 0.01 bar, outcome
  invariant (LESSON 14 class, the E10-S1 sibling). (2) the stratified null is itself off-centre positive (35 singleton
  strata, conservative), so the true one-sided p lies ~[0.025, 0.047], nowhere near 0.01, and can only strengthen
  INCONCLUSIVE. (3) the FM report-only reason was mis-stated as "overlapping dates" — the 21-day forward windows do not
  overlap (min gap 36 trading days); the real reason is 9 periods over ~3 annual cycles make Newey-West lag-2
  unreliable. (4) the prior-tries count 152 -> 151 (off-by-one, immaterial to the haircut). The 5th REAL finding is a
  look-ahead robustness caveat (disclosed in RESULTS): entering at E+1 instead of E's open roughly halves the headline
  (rho 0.05 -> 0.0302, GAP +1.11 -> +0.55 pp), which is NOT a leak (the `[E-90, E)` window strictly excludes E, 0
  filings dated on/after E) and moves AWAY from PASS. The 2 LATENT items are program-wide and were NOT patched this run
  (rule 7): (a) the frozen PREREG/BUILD PASS bar needs rho>0 while FAIL needs rho<=0.02, a spec-design seam for FUTURE
  prereg wording (non-binding here at rho 0.05); (b) `fish.py` `score()` sets `survivor = pb<0.01 and fm_p<0.05 and ...`,
  embedding an FM gate every PREREG disowns — immaterial to I10 (the verdict is re-derived from the PREREG bar in
  `results_i10.json`, not from `fish.survivor`), but `fish.py` is shared by all 13 families, so it is a future harness
  follow-up. The 1 FALSE-POSITIVE is the blind spike-guard selection-on-outcome note (spec-disclosed LESSON 6, inherited
  from b1/E14/I1, symmetric, removing it entirely still gives INCONCLUSIVE rho 0.0471 p 0.0275).

  Decision rule (protect the evidence): (1) NO holdout — INCONCLUSIVE is not a survivor (hard constraint 1), and PASS is
  blocked by two independent conjuncts the audit re-verified; the locked `b2/px_acn_holdout.parquet` mtime stayed
  2026-11-05 21:42:55 throughout (C-050). (2) NO tuning — only documentation corrections landed (false/inaccurate prose
  in the non-frozen RESULTS write-up, the X2/E14 precedent), no number re-computed, no better p adopted, the frozen
  PREREG and the scored ledger row untouched; the LATENT program-wide items are named future work, not post-result
  edits. (3) Audit closed at round 1 — two clean rounds are structurally unreachable for a frozen non-survivor
  (re-scoring would be a second `fish.score` try = tuning after the result), every REAL finding is verdict-invariant,
  and a budget extension is the operator's call (C-097). Files: `i10/RESULTS-I10.md` (dated audit section + 4 inline
  corrections), `audit-i10/r1/{correctness,lookahead,stats,blind}/FINDINGS.md`, `audit-i10/r1/fp/EVAL.md`,
  `audit-i10/r1/SHAS.txt` (post-audit note), `research/INDEX.md` (I10 row). T-020 I10 is now DONE: FAIL-family outcome
  INCONCLUSIVE, no survivor, audit-closed, recorded in INDEX; the one-thesis slot is free. The next ready agent task is
  the P-001 idea queue (do NOT start it in the same run that closed T-020; one thesis in flight at a time).

## 2026-11-24

- D-078 (agent, by delegation) P-001 next thesis pick: D3, a CVM-forced re-filing (an exigência) as a
  regulator-flag distress-drift event. This opens the new task T-021. The one-thesis slot was free: T-020 (I10)
  closed done / INCONCLUSIVE, audit-confirmed (D-072 to D-077), in the prior run (2026-11-24 01:36). This run is the
  one after the run that closed I10, so the "do not start P-001 in the same run that closed T-020" guard is satisfied.
  The P-001 rule is "pick the idea with the clearest economic mechanism and the cheapest clean data". I pick D3 from the
  2026-11 signal catalog (the label-source section, equally usable as a dated event signal).
  The event is a document re-filed because CVM issued an exigência: an IPE row with `Tipo_Apresentacao` =
  "RC - Reapresentação por Exigência", dated at its `Data_Entrega`. The test asks whether the event predicts the stock's
  forward abnormal return against BOVA11 over a short horizon (post-event drift), one-sided negative, small and mid caps.

  Decision, by the rule "protect the evidence" and the two P-001 criteria:
  1. Mechanism. A forced re-filing is the regulator flagging a deficiency in a public filing: an accounting, disclosure
     or governance problem the company did not fix on its own. The market learns the flag at the re-filing date. This is
     the regulator-intervention class (the SEC comment-letter and AAER literature, for example Dechow, Ge, Larson and
     Sloan 2011, and the comment-letter studies, all find negative drift after a regulator forces a correction). The sign
     is clean (a forced correction is bad), unlike I10 (a fato-relevante burst, direction ambiguous) or I11 (dilution,
     two-sided). It is a distinct channel from every prior thesis: not a tax-debt or insider family (B1, B2, J9, X1, K),
     not the debenture-meeting call (I1), not the blockholder crossing (I12).
  2. Cheapest clean data, and the direction is STRUCTURED. The whole event lives in one IPE enum field,
     `Tipo_Apresentacao`, not in free text and not in the PDF. So it satisfies rule 8 natively (no document parse) and
     dodges the C-068 / LESSON 9 keyword-match trap (read the controlled vocabulary, never a free-text word match).
     Verified on disk this run (C-012, signal-side only, no return joined, no fish.score): the IPE index
     (`cvm-cache/ipe/ipe_cia_aberta_2023..2025.csv`) carries 120 RC events at the 217 J9 listed roots over the 2023-2025
     price window (46/35/39 by year), out of 230 RC rows across all companies (13,033 RE spontaneous, 136,057 AP normal).
     The price and BOVA11 infrastructure (`b1/px_acn.parquet`, the 217 J9 roots, the locked 2021-2022 holdout) is the
     validated E14 / I1 / I12 pipeline. No operator download is needed for the search.
  3. Right shape, and now verified dense. It is a dated timing event, not a persistent cross-sectional level, so it is
     tested as an event (LESSONS 12, 15). 120 events is far above the 50-event floor and much denser than E14 (58) or I6
     (21) or E13 (11), so the company-block null will be powered and will not repeat the E14 / E13 degenerate sparse null
     (D-024, D-064). Re-filing propensity is partly a chronic company trait, so the test must add a within-company read
     (a firm's non-RC periods as control) to the company-block null, the I1 / I12 design, to dodge the trait trap.

  Distinct from E14 (the one closest prior thesis), on two axes. E14 tested restatement SEVERITY (a version-count
  gradient) on the ITR / DFP ACCOUNT index and FAILED with the wrong sign (the severity gradient washed). D3 is (a) a
  BINARY regulator-FORCED subset, not a severity gradient, and (b) on the IPE DOCUMENT surface across all document types
  (the sampled RC rows span blank Tipo, AGE assembly notices and financial statements), not only the account restatement
  index. D3 is the sharp form of E14's single suggestive report-only finding (a binary restatement-is-bad-news hint, mean
  21-day abnormal -0.034, sign-test p 0.087). So D3 refines a disclosed E14 hint on a cleaner, denser construct. It does
  not re-run the failed E14 severity gradient.

  Alternatives weighed and rejected, all on the two P-001 criteria and the accumulated failure modes:
  - E12 (structured auditor-opinion type) and a revived E13 (going-concern): a clean mechanism and a structured enum,
     but the modified-opinion set is sparse and annual, so it dies at the same sub-50 floor as E13 (11) and I6 (21) on
     the 217-root priced universe (D-064 already named this). Rejected on density.
  - I5 (a fato relevante announcing a delayed filing), I9 (rating downgrade), I3 (auditor change excluding rotation),
     I2 (AGD calls whose subject lists a waiver): all need a free-text classification of the subject or the PDF body
     (C-068, a document parse against rule 8 / LESSON 11), and I2 confirmed this run (the AGDEB `Assunto` names the
     debenture emission, not the agenda, so the waiver / covenant reason is only in the PDF). Rejected on data cleanness.
  - I8 (guidance revision) and I11 (dilution): structured and dated, but the sign is genuinely two-sided. Rejected on
     "clearest mechanism" (the I10 direction-ambiguity failure mode).
  - M6 / M7 (short interest) and FRE-9 (net share issuance): the most robust return-predictor anomalies in the
     literature, but the CVM / FRE / CDA open-data files keep only the latest version (rewritten in place, LESSON 17),
     so a point-in-time build needs an archived version mirror, not cheap on-disk data. B3 BTB short-interest is not on
     disk and would be an operator download. Rejected on "cheapest clean data".
  - M8 (rights discount, the G1 test): structured and on-disk (COTAHIST rights codes), but rights offerings are a thin
     event set, and it is an arbitrage test more than a fundamental-data signal. Rejected on density and fit.
  - The K / J / P group and the E-group accrual levels: slow cross-sectional levels, the known B1 / B2 / J9 / X1
     company-trait failure mode (LESSONS 12, 15), already set aside in D-019 and D-026. Rejected on shape.
  - A buyback-announcement test (the one strong positive-drift corporate action, Ikenberry et al. 1995): genuinely
     fresh, but it is NOT in the catalog, and the crude filter found 0 under the obvious Tipo names, so its structured
     surface is unverified. Rejected: off-catalog and unverified this run.

  Confounds to pin in the event-set step and the PREREG, not decided now, by the rule "protect the evidence":
  (a) Keep all document types vs restrict to financial-statement / FRE re-filings. The all-types set is the broadest
      regulator-flag; the financial-statement subset is the sharpest accounting-quality signal. Decided with evidence at
      the event-set step, named in the PREREG (a count-driven choice is the LESSON 9 / C-068 construct hazard).
  (b) Key and dedup by (root, event_date), LESSON 13 (a company can file several RC documents on one day).
  (c) A within-company read plus the company-block null, LESSONS 12, 15, to guard the company-trait trap.
  (d) One-sided negative sign, with the disclosed benign ambiguity (a minor clerical exigência is not material, and the
      severity lives only in the PDF, which rule 8 keeps out), the same honest framing E14 used for lag and I1 for its
      routine-vs-distress confound.
  (e) Event date = `Data_Entrega` of the re-filing (LESSON 2). Confirmed this run that it must be `Data_Entrega`, not
      the reference date: a sampled RC row (GAFISA) has `Data_Referencia` 2021-08-25 but `Data_Entrega` 2024-04-26, a
      re-filing of an old reference period.
  (f) The b1 liquidity rule and the 15% spike guard reused from `b1/score_b1.py` (the E14 / I1 precedent).

  This puts exactly one new thesis in flight (T-021), so the one-thesis rule holds. No data was joined with a return this
  step. No `fish.score` call ran. No PREREG signed. No frozen PREREG, SURVIVORS entry, search ledger row or holdout was
  touched (only the signal-side IPE index and the catalog were read). Verified (C-012 / C-050 success-path): the ledger
  `fishing/ledger.csv` has 153 lines and 0 D3 rows with a working positive control (I10 = 1, a true absence), and the
  holdout `b2/px_acn_holdout.parquet` mtime is unchanged 2026-11-05 21:42:55. Next: T-021 writes
  `BASE/d3/characterize_events.py` + `BASE/d3/EVENT-SET.md` (signal-side only), then signs PREREG-D3 before any join.

- D-079 (agent, by delegation) T-021 D3 event set verified, and the five construct-validity choices from D-078
  resolved with on-disk evidence. Wrote `BASE/d3/characterize_events.py` + `BASE/d3/EVENT-SET.md` (output
  `d3/event_set.json`), signal-side only. Read all 5 IPE years (236,805 rows). Event = `Tipo_Apresentacao = "RC -
  Reapresentação por Exigência"`, all document types, dated at the first RC `Data_Entrega` over the protocol
  (LESSON 20). Listed subset (217 J9 roots): 119 protocol-events -> 87 (root, event_date) company-days -> **82
  RC-months** (the I1 panel cell and the floor metric). Clears the 50 floor comfortably (I1 had 52, E14 58-but-
  degenerate, I6 21), so the company-block null is powered and will not repeat the E14/E13 sparse-null degeneracy.
  Resolutions, by the rule "protect the evidence":
  (a) KEEP ALL document types. The financial-statement-only subset (`Categoria = Dados Econômico-Financeiros`) is
      18 protocol-events / 13 RC-months — below the 50 floor, which would repeat the E14/I6 degenerate-null trap.
      The all-types set (82 RC-months) matches the literal thesis (a regulator flag on any public filing). The
      financial-only subset is kept report-only, not survivor-eligible. This is the count-driven construct choice the
      D-078 note named (a) as the LESSON 9 / C-068 hazard: resolved toward the powered, thesis-literal definition, not
      toward the subset that reads "sharpest" but starves the null.
  (b) KEY + DEDUP by (root, event_date), binding. 17 LESSON-13 collisions; GERDAU batch-refiled 13 documents on 2 days
      (2025-01-10 ×5, 2025-02-21 ×8) that fold to 2 company-days. Without the dedup GERDAU alone would be a
      single-issuer batch artifact. The dedup takes 119 -> 87.
  (c) COMPANY-BLOCK null + leave-one-company-out + the I1 control-month within-company panel (65 event-carrying roots;
      signal -1 on an RC-month, 0 on the firm's control-months). Concentration is LOW after the dedup (top1 4.6%, top3
      12.6%, 51/65 roots single-event), far flatter than I1, so the company-trait trap (LESSONS 12, 15) is less acute,
      but the null stays the company-block permutation.
  (d) ONE-SIDED NEGATIVE binary signal, with the minor-exigência and benign-outcome ambiguity disclosed as a limit:
      most RC events are Comunicado ao Mercado / Assembleia / Fato Relevante / policy / bylaw re-filings, not financial
      statements, and the exigência severity lives only in the PDF (rule 8 keeps it out). The noise biases toward the
      null, not a false positive (the I1 posture).
  (e) Event date = `Data_Entrega` (LESSON 2), confirmed decisively: the lag `Data_Entrega - Data_Referencia` has p75
      723d / p90 2244d / max 2499d (104/119 refer-before-entrega). GAFISA re-filed a 2021-08-25 code of conduct on
      2024-04-26 (975-day gap). Dating at `Data_Referencia` would read the market at a period it priced years earlier.
  (f) REUSE the b1 rule (21-day window, 80% presence, R$ 200k mean volume, 15% spike guard), the I1 / E14 precedent.
  No return was joined. No `fish.score` ran. No PREREG signed. No frozen PREREG, SURVIVORS entry, search ledger row or
  holdout touched. Verified (C-012 / C-050 success-path): `fishing/ledger.csv` 153 lines, 0 D3 rows, positive control
  I10 = 1; holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05 21:42:55; no PREREG-D3 on disk. Next: sign
  `BASE/PREREG-D3-forced-refiling-event.md` before any join, using the I1 prereg as the template.

- D-080 (agent, by delegation) T-021 D3 pre-registration SIGNED. Wrote and froze
  `BASE/PREREG-D3-forced-refiling-event.md` (sha256 5b30632c45103c15bcdd3fa4608e1dec35dee91e3f80049b73abfd1a34442cdd),
  snapshot `prereg_snapshots/5b30632c...2cdd.md` (LESSON 19, byte-verified against the frozen file), signature
  `PREREG-D3-forced-refiling-event.md.signature` with `signed_at_utc 2026-11-24T08:10:33Z`. Signed before any join of the
  event with a return, by the rule "sign a pre-registration only before any data join". The I1 prereg was the template.
  Verified first (C-012 / C-050 success-path): `fishing/ledger.csv` 153 lines, 0 D3 rows, positive control ,I10- = 1 (a
  true absence, not a broken grep); holdout `b2/px_acn_holdout.parquet` mtime unchanged 2026-11-05 21:42:55; no prior
  PREREG-D3 on disk. The prereg pins the 7 items from d3/EVENT-SET.md "What the prereg must pin":
  (1) the event = an IPE row `Tipo_Apresentacao = "RC - Reapresentação por Exigência"`, all document types, dated at the
      first RC `Data_Entrega` over the protocol (LESSON 20), deduped to one (root, event_date) (LESSON 13);
  (2) the universe = the 217 J9 listed roots, 65 carry events (the effective universe), large-cap drop (GERDAU, CCR)
      report-only;
  (3) the 21-trading-day BOVA11 abnormal window, price-only in the search (fatcot-adjusted, marked, LESSON 6), total
      return in the holdout (rule 4), the b1 liquidity + 15% spike rule reused;
  (4) one-sided negative binary signal (signal -1 on an RC-month), not a severity gradient;
  (5) the company-block permutation null through `fish.score` on the I1 control-month (root, month) panel, stratified
      reported (LESSONS 3, 13, 14), FM report-only, the bucketing and dedup fixed in BUILD-D3 before the join;
  (6) the disclosed limits: the minor-exigência confound (most RC events are Comunicado / Assembleia / Fato Relevante /
      policy re-filings, not financial statements; severity is in the PDF, rule 8 keeps it out), the benign-outcome
      ambiguity, and the large reference-to-delivery lag that forces the `Data_Entrega` dating (Finding 1);
  (7) the bar (block p < 0.01, rho > 0, same sign each year, holds without the top company, >= 50 kept RC-months), the
      FAIL / INCONCLUSIVE rule, and only `D3-primary` survivor-eligible. The holdout (locked 2021-2022) opens only after
      a search PASS, once (rule 5, LESSON 7).
  Honest posture carried from E14: `fish.score` tests the RC-month-versus-own-control contrast, a binary presence read,
  not the restatement-severity gradient E14 failed. No return joined, no `fish.score` ran in this signing run. No frozen
  PREREG, SURVIVORS entry, search ledger row or holdout touched. Next: write and date `BASE/d3/BUILD-D3.md` (the
  construction-decisions doc) before any join, then build the panel, then score once through `fish.score`.

- D-081 (agent, by delegation) T-021 D3 construction doc dated. Wrote `BASE/d3/BUILD-D3.md`, the construction-decisions
  doc (the `i1/BUILD-I1.md`, `e14/BUILD-E14.md`, `x1/BUILD-X1.md` and `j9/DECISIONS.md` analog), dated before any code
  and before any join of a signal with a return (LESSON 21). Decision rule (AGENTS rule 10): fix every construction
  choice below the frozen PREREG now, so none is made after the result. D3 reuses the I1 treatment-and-control monthly
  panel verbatim (an RC-month carries signal -1, a non-RC month of the same root carries signal 0, one row per
  (root, month), the within-company control of LESSONS 12, 15), so BUILD-D3 is the I1 build with a D3-specific event
  (a CVM-forced re-filing on the whole IPE document surface, not a debenture-holder call). The choices it fixes:
  (1) reuse `b1/score_b1.py` `Prices` / `window_return` / `adv` / `in_universe` / `start_idx` / `load_fca` verbatim and
      the b1 constants `SPIKE, MIN_PRESENCE, MIN_VOL, LOOKBACK = 0.15, 0.80, 200_000.0, 21` (line 30), the I1/E14
      precedent, not the x2 63-session variant;
  (2) the effective universe is the 65 J9 roots that carry an in-window RC re-filing, the panel grid is 65 x 36 = 2,340
      candidate cells, each either an RC-month or a control-month of the same root;
  (3) the month bucket `"%Y-%m"` (the b1 / I1 convention, not a quarter), so `(root, month)` is unique by construction
      and `fish.block_p` does not raise (LESSON 13);
  (4) the two-fold order, fixed before the join: first the `(root, event_date)` dedup (the 17 collisions, GERDAU eight
      protocols on 2025-02-21 and five on 2025-01-10, fold to one company-day each; 119 protocol-events -> 87
      company-days), then the same-month fold to one RC-month with entry at the earliest `Data_Entrega` of the month
      (87 company-days -> 82 RC-months);
  (5) the fixed filter order with named counters: entry index (D+1 after the RC `Data_Entrega` for an RC-month, first
      trading day of the month for a control-month), ticker by max 21-day ADV + `in_universe`, end-of-calendar
      truncation checked explicitly before `window_return` (prices end 2025-12-30), then the 15% spike + missing-price
      guard;
  (6) the verdict read from the returned dict (FM dropped as a gate, the I1/E14/X1 precedent), `p_block` primary with
      `p_block_strat` reported, PASS/FAIL/INCONCLUSIVE verbatim from the PREREG, 50-floor counts kept RC-months only;
  (7) the report-only set matches the PREREG exactly (classic event study + 120-day placebo, within-company split,
      63-day horizon, two-sided lag gradient, large-cap drop GERDAU/CCR, financial-statement-only subset 13 RC-months) —
      no new read added after the freeze. Verified on disk this run (C-012 / C-050 success-path): 217 J9 roots;
  `b1/px_acn.parquet` 264,587 rows / 498 codes / 2023-01-02..2025-12-30 / 749 trading days with BOVA11 present (749
  rows) and `fii/f1/cal.parquet` the same 749 days; the b1 constants and the three `fish.py` guards
  (`SEARCH_FIRST_MONTH = "2023-01"` line 12, pre-2023 raise line 151, duplicate-key raise line 70); `fishing/ledger.csv`
  153 lines with 0 D3 rows and positive control `,I10-` = 1; holdout `b2/px_acn_holdout.parquet` mtime unchanged
  2026-11-05 21:42:55. No return joined, no `fish.score` ran, no frozen PREREG / SURVIVORS entry / search ledger row /
  holdout touched. Next: write `BASE/d3/build_d3.py` (the panel + returns, sections B-D), verify the counts against
  d3/event_set.json and the named hand-checks, then the single `fish.score` call in a later run. Do NOT join a return
  or run `fish.score` in the build run.

- D-082 (agent, by delegation) T-021 D3 scored once; verdict FAIL. Wrote `BASE/d3/score_d3.py` (the I1 `score_i1.py`
  reused verbatim with the D3 paths, the RC-month count metric, the D3 note, and item 27 swapped from the I1 distressed
  subset to the financial-statement-only subset) and ran the single `fish.score(name="D3-primary", family="D3", rows,
  returns="price-only")` call over the frozen 64 kept RC-months plus 1,786 control-months. Decision rule (AGENTS
  rule 10): protect the evidence. The run is the one-shot irreversible ledger write pinned by the frozen PREREG and the
  dated BUILD-D3, so nothing new was decided about the universe, panel, signal, filter order or cadence; the only calls
  were the mandatory ones that keep the evidence clean. By BUILD-D3 item 19 the verdict is FAIL: 64 kept RC-months
  (>= 50) and rho -0.0196 (<= 0.02) and p_block 0.7046 (>= 0.05). The signal points the wrong way and near zero, like
  E14's severity gradient. rho -0.0196, p_block 0.7046 (primary), p_block_strat 0.8396 (both nulls agree), by-year
  rho +0.0439 / -0.0414 / -0.0771 (years_same_sign False), rho without the top company (root 07882930, MTRE3) -0.0113,
  FM dropped (fm_p 0.5640). Report-only, all null: 21-day RC-month mean abnormal -0.0117 (sign test 33 neg / 31 pos,
  p 0.9007) with a flat 120-day placebo (-0.0005), so the binary drift read that E14 hinted at (-0.034, p 0.087) does
  NOT survive on this broader all-document forced-refiling surface; within-company split 27 of 51 roots negative
  (coin flip); 63-day horizon rho 0.0006; lag gradient (two-sided) -0.1554; large-cap drop keeps rho near zero; the
  financial-statement-only subset is 9 RC-months (sub-floor, mean +0.0098, coin-flip sign test), a labeled read, never a
  re-pick (LESSON 21). Evidence protection: a FAIL mints no survivor, so no holdout opened; `fish.py` was not edited
  (rule 7); exactly one `fishing/ledger.csv` row appended (D3-primary, 153 -> 154 lines, no prior row touched). Verified
  (C-012 / C-050): the D3 row is on disk and matches the printed numbers, holdout `b2/px_acn_holdout.parquet` mtime
  unchanged 2026-11-05 21:42:55, frozen PREREG-D3 and its signature keep their 2026-11-24 mtimes. Files: `d3/score_d3.py`,
  `d3/results_d3.json`, `d3/RESULTS-D3.md`. Next: the mandatory fresh-context audit (AGENTS rule 6, the `axes/` plus the
  canonical correctness axis) gates any claim of this result and any `research/INDEX.md` entry; it is a separate run.
  The one-thesis slot stays held by D3 until the audit closes.

- D-083 (agent, by delegation) T-021 D3 mandatory fresh-context audit, round 1, done; verdict unchanged (FAIL), audit
  closed at round 1. Decision rule (AGENTS rule 10): protect the evidence. The run is a FAIL, so the only live risk is a
  hidden PASS that would wrongly open the locked 2021-2022 holdout; the audit was framed to break the FAIL, not confirm
  it. Pinned the 10 scored D3 files + the frozen PREREG + fish.py by sha256 (`audit-d3/r1/SHAS.txt`, all verified intact
  before AND after; PREREG matches the frozen 5b30632c, fish.py matches d5aebe50), wrote and validated a threat model
  (`audit-d3/r1/THREAT-MODEL.md`, accepted by the ledger's own checker), then ran four fresh-context auditors on the
  canonical axes read verbatim (audit-convergence correctness, plus `axes/` look-ahead, stats-validity,
  blind-replication) and a false-positive evaluator, each barred from the locked holdout and from writing outside its
  scratch dir. Recorded `audit-ledger record keranos-d3-forced-refiling 1 --real 2 --latent 2 --fp 1 --repo .../d3
  --threat-model .../audit-d3/r1/THREAT-MODEL.md --budget 3` (rounds=1 budget=3 state=CONTINUE; the C-097 budget gate).
  Result: the FAIL reproduces and is robust. Blind rebuilt the panel from the frozen PREREG + raw data alone and matched
  the result bit-for-bit (64 kept RC-months, the 64 treated abnormals identical < 1e-6, rho -0.0191 vs -0.0196, p_block
  0.7061 vs 0.7046). Look-ahead ZERO (event dated at the earliest RC Data_Entrega, never Data_Referencia; entry
  D+0/D+1/D+2 all negative; flat event-date curve; no mapping / window-overlap leak). Correctness ZERO blocking/medium.
  Stats ZERO on the null itself (primary company-block null centred at -0.0068; 0 of 65 leave-one-company-out and 0 of 20
  leave-one-sector-out removals turn rho positive; within-company split, circular shift and FM all flat). The FAIL misses
  PASS on four independent conjuncts (rho > 0, p_block < 0.01, same sign each year, holds without the top company), so no
  finding and no combination opens the holdout. FP evaluator counts REAL=2 / LATENT=2 / FALSE-POSITIVE=1, none
  verdict-changing.
  The FALSE-POSITIVE: the blind auditor kept 18 more control-months because the audit withheld the CVM FCA file and it
  read the ticker from the j9 column instead of b1.load_fca(); the original follows the frozen spec (the B2/J9 FCA
  precedent), the gap moves rho by 0.0005, the treated panel is identical.
  The two LATENT (future-spec, not patched, rule 7): (a) the item19_verdict PASS and FAIL bands overlap at
  0 < rho <= 0.02 with p_block < 0.01 (PASS-first), unreachable on this negative-rho run; (b) the frozen PREREG
  under-specifies the share-class candidate source and listing-start filter (they live in BUILD-D3 / b1).
  The two REAL findings are accuracy defects in frozen PROSE, both verdict-safe, corrected in d3/RESULTS-D3.md as a dated
  note only (no re-run, no better-p adopted, AGENTS rule 7; the frozen PREREG 5b30632c, BUILD-D3 and score_d3.py stay
  byte-for-byte as scored, the I10 D-077 precedent): (R1) the FM-drop rationale ("fm_p is nan / rarely reaches the
  5-company floor") is false on this dense panel — fm_p is a finite 0.564, all 34 months reach the floor, FM is
  report-only and never a gate, the verdict reads from item19_verdict which never consumes fm_p; (R2) the "near-balanced
  panel, the two nulls almost agree" claim is false — the panel is 83.7% balanced with 57.8% of rows in singleton strata,
  so p_block 0.7046 and p_block_strat 0.8396 diverge; the designated primary is the non-stratified p_block, which
  permutes all 65 companies freely and is unaffected, so the verdict is safe and the stratified p is the low-freedom
  report-only null it was always meant to be. Audit closed at round 1: two clean rounds are unreachable for a frozen FAIL
  run (re-running cannot change a frozen non-survivor, and the only open items are the two doc corrections plus two
  future-spec LATENT notes), so a budget extension is the operator's call (C-097). Verified (C-012 / C-050): the 10 pins
  still verify, the ledger holds exactly one D3 row (154 lines), the holdout `b2/px_acn_holdout.parquet` mtime is
  unchanged (2026-11-05 21:42:55), the frozen PREREG-D3 and its signature keep their 2026-11-24 mtimes. Folded the audit
  into d3/RESULTS-D3.md and added the D3 row to research/INDEX.md (appended before "Queue of untested ideas", a pure
  append over prior-session agent rows confirmed via git diff, BULLDOZE_OK for the tracked-WIP append). Files:
  `audit-d3/r1/{correctness,lookahead,stats,blind}/FINDINGS.md`, `audit-d3/r1/fp/EVAL.md`, `audit-d3/r1/SHAS.txt`,
  `audit-d3/r1/THREAT-MODEL.md`. T-021 is DONE. The one-thesis slot is now free; the next ready agent task is the P-001
  idea queue (do NOT start it in the same run that closes D3).

- D-084 (agent, by delegation) T-022 new thesis picked from the P-001 idea queue: J10, new payroll-tax arrears (FGTS plus
  Previdenciario/INSS) of a listed group, scaled by assets, as a cross-sectional distress rank over a 12-24 month horizon.
  The one-thesis slot was free (T-021/D3 closed in the prior run, not this one). Decision rule: pick the idea with the
  clearest economic mechanism and the cheapest clean data, and best protect the evidence. J10 wins the conjunction.
  Mechanism: payroll taxes are the first a cash-stressed firm stops paying, so a rise in new payroll arrears is the sharpest
  early-distress mark in the PGFN family (metaxon procurement-signals-credit-default-prediction ranks tax arrears first among
  default predictors); the catalog pre-specified the 12-24 month horizon. Data: all PGFN dumps are on disk (b2/extract/
  2020 Q1-2026 Q3 search, b2/extract-holdout/ 2021-2022 locked), each dump carries a separate FGTS and Previdenciario file,
  the raw CSVs hold the per-member inscription records, and b2/group_map.csv + b2/itr_assets.csv + the locked holdout prices
  are on disk, so no operator download is needed and the dating is already solved by the J9/B2 dump-public-date precedent
  (LESSON 2). Runners-up rejected: M6 (fund short book) is the best NEW family and the clearest directional mechanism
  (informed funds short -> underperformance; Chague et al 2014 verified), but its CVM FI-CDA data is NOT on disk anywhere
  under keranos (the catalog's cvm-raw-smoke/files/FI/DOC/CDA path does not exist), so it needs a 96+ monthly-file fetch with
  the catalog's hardest look-ahead problem (the confidentiality date, month-end+90), which fails "cheapest clean data" and
  raises the LESSON 2 dating-error risk; pick it once its data is mirrored. K1 (new PGFN registrations, all types) is the
  same family on disk but re-extends B2's exact pooled signal at a new horizon, whereas J10 isolates the never-separately-
  tested payroll slice with the sharper mechanism. Evidence-protection notes carried to the pre-registration step: this is
  the J9/X1/E1/E5/E10 cross-sectional-rank shape, so it carries the between-company trait risk the whole arc keeps hitting
  (J9, the Em-cobranca status share, already came back INCONCLUSIVE as a pure company trait), and the mandatory within- vs
  between-company split (LESSONS 12, 15), the company-block null (LESSON 3), the LESSON 16 prior-year baseline, the LESSON 18
  sentinel-root guard (root 00000000 = Banco do Brasil, plus the malformed 00.000.000/3214-00 root the catalog names), and
  LESSON 17 (FRE group map is last-version) all apply; the PGFN family J9/K1/J10 is ONE test family for the multiple-testing
  correction, so the audit must count the prior PGFN tries. This step only picked the thesis and verified the signal side on
  disk (C-012, counts in T-022): no return was joined, no fish.score ran, no pre-registration was signed, no frozen artifact
  or ledger row or holdout was touched.

- D-085 (agent, by delegation) T-022 pick REVERSED within the same run: J10 -> E8, after a C-050 contamination check.
  SUPERSEDES the D-084 conclusion (J10). D-084's reasoning about mechanism and data stands, but a verification of the search
  ledger (C-050: a surprising non-zero count must be read, not assumed) found that the J9 test on 2026-11-10 (runs J9/J9b/
  J9c) had ALREADY scored both J10 and K1 as report-only companion signals on the J9 panel, joined with the 12-month total
  excess return: J9-J10 rho ~0.025 p_block ~0.15 (weak), J9-K1 rho ~0.057-0.065 p_block ~0.046-0.068 (marginal). Their
  signal-return join already happened. AGENTS rule 1 / hard constraint 2 lets me sign a pre-registration only BEFORE any
  join of its signal with returns; that join is done, the result is seen, and K1's marginal p near 0.05 makes a fresh run a
  rule-7 / LESSON-21 tuning trap (chasing the 0.01 bar on a seen result). So the whole on-disk PGFN family (J9 done; K1 and
  J10 seen report-only) is used up as a clean pre-registration candidate. Best-protects-the-evidence therefore requires a
  signal whose return-join has NOT happened. Re-pick: E8, interest coverage = EBIT (DFP DRE 3.05) over abs(financial expenses
  3.06.02), the one annual DFP delivered DT_RECEB <= E, cross-sectional 12-month rank, the J9/X1/E1/E5/E10 shape. E8 is clean
  (the ledger holds zero interest-coverage rows, verified by grep), on disk (the DRE codes 3.05 / 3.06 / 3.06.01 / 3.06.02
  are confirmed present; the E1/E5 point-in-time DFP panel + b1/BOVA11 total-return + fish.score company-block infra are
  reusable), and the clearest single-ratio DIRECT solvency mechanism, distinct in content from the E arc so far (E1 accruals,
  E5 revenue quality, E10 debt maturity). M6 (fund short book) stays the best NEW family and the top runner-up, but its CVM
  FI-CDA data is not on disk (a large fetch with the catalog's hardest dating problem), so it fails "cheapest clean data" and
  is a poor fit for an unattended worker; pick it once mirrored. This step only picked E8 and verified its signal side on
  disk: no return joined, no fish.score, no pre-registration signed, no frozen artifact / ledger row / holdout touched.

- D-086 (agent, by delegation) T-022 E8 event set characterized, and the PROCEED/DROP gate resolved PROCEED. Wrote
  `BASE/e8/characterize_events.py` and `BASE/e8/EVENT-SET.md` (output `e8/event_set.json`), signal side only: no return
  joined, no `fish.score`, no pre-registration signed, no frozen artifact / ledger row / holdout touched. The return
  columns of j9/e1/e5/e10 were never read (only the j9 sector label and the prior signals acc_avg/divergence/share, to
  measure redundancy). Verified on disk (C-012): the primary coverage = EBIT (DRE 3.05) over abs(financial expenses, DRE
  3.06.02) is computable on 1,819 of 1,879 J9 events, 213 companies, 173-195 names per date, the >=50 floor cleared
  3.46x; root 03847461 coverage 3463.7 reconciles bit-for-bit to the 2023-12-31 DFP (EBIT 1,828,846 MIL over burden 528
  MIL). Found the E5/E10 financial-layout trap in the DRE too (a bank 3.05 is pre-tax result and 3.06.02 is "Diferido"
  deferred tax), so the layout guard requires DS "Resultado Antes do Resultado Financeiro e dos Tributos" on 3.05 and DS
  "Despesas Financeiras" on 3.06.02 (0 J9 drops, mechanically required). The three construct-validity choices the PREREG
  must pin, decided at the gate before any join (LESSON 21), with the evidence-protecting recommendation: (A) 57
  no-interest-burden events (finexp <= 0) are DROPPED as the primary (coverage is only meaningful where there is interest
  to cover), with a report-only sensitivity assigning them to the safe extreme — forcing a sentinel adds 57 arbitrary top
  ranks for no economic gain; (B) negative EBIT (235 events, 214 computable negative coverage) is KEPT and sorts to the
  distressed end, which a rank test orders correctly with no special-casing; (C) the explosive tail (raw max 6254) is
  handled by a 1/99 winsorize that is report-only for the rank p (Spearman is robust to magnitude) and load-bearing only
  for a GAP, plus a disclosed burden < R$ 1 mi sensitivity (LESSON 9). PROCEED reasoning: dense test, correct well-powered
  company-block null (213 companies), nearly orthogonal to the failed E5 (Spearman 0.09) and E10 (-0.03), and it clears
  every actual DROP trigger (sparsity / look-ahead / data-unavailability), none of which applies. The honest limits,
  disclosed and carried to the prereg and audit, not DROP triggers: (1) the coverage LEVEL is 85% between-company (lag-1
  0.92), the MOST trait-like signal of the arc, so the primary is explicitly a cross-sectional RANKING claim read by the
  company-block null, with the lowest PASS prior of the arc (six prior traits produced no tradeable rank); (2) a MODERATE
  +0.36 Spearman rank overlap with the FAILED E1 accruals signal, so part of the E8 rank moves with a failed signal — E8
  is a fresh test (the construct is solvency, not earnings quality, and 0.36 is moderate not high), but the multiplicity
  view must count the E-arc prior tries (X1 D-018 posture). Decision rule applied (best protect the evidence): proceeding
  closes a cataloged hypothesis properly and risks nothing on the one-shot holdout (which opens only on a conjunctive-bar
  search PASS a trait tilt is very unlikely to clear); dropping would leave it untested with no evidentiary gain. Next
  step: write and sign `BASE/PREREG-E8-interest-coverage.md` before any return join.

- D-087 (agent, by delegation) T-022 E8 pre-registration WRITTEN and SIGNED, before any join of the coverage signal with
  a return. Wrote `BASE/PREREG-E8-interest-coverage.md` (sha256 73912e52ba2e205d79c9e11d7839b59263ef3b5537b0af172165d142c8440779),
  snapshotted the exact bytes to `BASE/prereg_snapshots/73912e52...0779.md` (LESSON 19), and signed
  `BASE/PREREG-E8-interest-coverage.md.signature` with signed_at_utc 2026-11-25T08:12:45Z. Hard constraint 2 met: the
  signature precedes any signal-return join. Verified first (C-012 / C-050): the search ledger holds 153 total tries and
  ZERO genuine E8 / interest-coverage rows — the only two grep hits for "E8" are the X2 DESIGN sha256 substring e6e8fa64
  in two X2 rows (X2-pead-ebit-assets-top-quartile and X2-fwd-2026-w1w2), NOT coverage rows, so D-085's clean-candidate
  finding holds; the locked holdout `b2/px_acn_holdout.parquet` mtime is 2026-11-05 21:42:55 (unchanged); the J9 10-date
  set is confirmed (column `e`, the 2023-11-30 / 2023-12-08 near-duplicate present); the J9 return columns ret_total /
  ret_price / bova are present. The prereg pins the 9 EVENT-SET items (D-086), and it makes TWO pre-join corrections
  relative to the EVENT-SET's own item 6 / item 7 wording, each strictly more conservative, mechanism-based and matching
  the E1 (D-051) / E5 (D-058) / E10 (D-067) precedent, so neither is a post-result spec change (LESSON 21, rule 7):
  (1) DROP the 2023-12-08 near-duplicate rebalance date (9 effective dates), because E8 reads only the annual DFP base,
  so 2023-11-30 and 2023-12-08 select the identical FY2022 cross-section and its identical rank, and scoring it twice
  double-weights the pooled Spearman, inflates the company-block null's precision, and fakes a second 2023 observation;
  the all-10-dates version is a report-only sensitivity; (2) use TOTAL returns in the SEARCH (not the EVENT-SET item-7
  price-only), because at a 12-month horizon the price-only bias is large and asymmetric (LESSON 6) and the direct
  12-month analogs X1 / E1 / E5 / E10 all scored total returns. Decision rule applied (best protect the evidence): both
  corrections remove a known precision-inflating or biasing choice before any join, and the signature itself is the one
  pre-join, evidence-protecting action that hard constraint 2 explicitly permits. The verdict bar is J9 / E1 / E5 / E10
  verbatim (p_block < 0.01, rho > 0, same sign each year, holds without the top company, >= 50 events); the prior of a
  PASS is the lowest of the arc (coverage is 85% a between-company trait, the most trait-like signal measured). No frozen
  PREREG / SURVIVORS / ledger row / holdout was touched; no `fish.score` ran; the 6 h agent-work cap starts at the
  signature. Next step (a NEW run, not this one): write `BASE/e8/BUILD-E8.md` before any code, then build the panel, then
  score once via `fish.score`.

- D-088 (agent, by delegation) T-022 E8 construction-decisions doc WRITTEN and DATED, before any code and before any join
  of the coverage signal with a return. Wrote `BASE/e8/BUILD-E8.md` (the `e10/BUILD-E10.md`, `e5/BUILD-E5.md`,
  `e1/BUILD-E1.md`, `x1/BUILD-X1.md` analog), which fills the construction gaps the frozen PREREG-E8 (sha256
  73912e52ba2e205d79c9e11d7839b59263ef3b5537b0af172165d142c8440779, signed_at_utc 2026-11-25T08:12:45Z) leaves open: the
  (root, date) key uniqueness assertion (LESSON 13), the exact coverage arithmetic reused bit-for-bit from the eight
  `e8/characterize_events.py` functions (`root`, `read`, `pick`, `to_float`, `load_store`, `coverage`, `winsor`,
  `panel_e8`), the layout-guard and decision-A counters, the GAP quintile cut (rank by coverage ASCENDING, low = distressed
  losers, high = safe winners, GAP = high minus low) and tie-break, the winsorize-and-leave-one-out mechanics, the sign
  convention (`signal = +coverage`, a real anomaly gives `rho > 0`, the mirror of E5/E10 which scored the negated signal),
  and every missing-input counter. The one E8-specific construction choice the PREREG pins and BUILD-E8 operationalizes:
  coverage is UNBOUNDED, so the within-company demean (a MEAN op) runs on the 1/99 winsorized coverage (bounds frozen here
  pre-join from the gate full-panel percentiles, lo -10.146904 / hi 26.476786) with the raw within split reported beside
  it, while the primary rank verdict and the circular-shift placebo (both rank statistics) run on raw coverage and are
  transform-invariant (decision C).
  Decision rule applied (best protect the evidence): dating every construction choice before the join keeps it out of reach
  of the result (LESSON 21), and writing the BUILD doc as its own step, separate from the panel build and the one-shot
  scored run, keeps the one-step cadence (D-023, never score in the same step that builds the panel). Verified on disk
  (C-012 / C-050): `fishing/ledger.csv` 154 lines (1 header + 153 tries), 0 `E8` rows on the case-sensitive `,E8-` anchor,
  positive control `,E10-` / `,E5-` / `,E1-` each 1 (so the 0 is a true absence, not a wrong-anchor artifact); locked
  holdout `b2/px_acn_holdout.parquet` mtime 2026-11-05 21:42:55 unchanged; `j9/events_j9.csv` 1,879 events over 10 dates
  with the `ret_total` / `bova` columns the join reads; `e8/event_set.json` reconciles (1,819 computable, 213 companies,
  173-195 per date, 57 no-interest-burden, 214 negative-coverage, between 0.85, lag-1 0.92, boundary split 214/489/750/366,
  winsor bounds -10.146904/26.476786, redundancy +0.359 E1 / +0.092 E5 / -0.033 E10). One material correction vs the
  BUILD-E10 section-I wording: the annual-DFP income-statement source dir is `out/deep-research/raw/dfp`
  (`BASE.parent/deep-research/raw/dfp`, a sibling of `nowcast-spike`, NOT the BASE-relative `deep-research/raw/dfp` that
  BUILD-E10 printed), member `dfp_cia_aberta_DRE_{con,ind}_{year}.csv`, confirmed present inside the 2024 zip this run.
  No join of the signal with a return, no `fish.score` ran, no frozen PREREG / SURVIVORS / ledger row / holdout was
  touched. The 6 h agent-work cap continues from the signature (2026-11-25T08:12:45Z). Next step (a NEW run, not this one):
  write `e8/build_e8.py`, build and VERIFY the E8 panel without calling `fish.score` or reading the holdout; the one scored
  `fish.score` run is a separate later step.
- D-089 (agent, by delegation) T-022 E8 panel BUILT and VERIFIED (BUILD-E8 section J step 1). Wrote `BASE/e8/build_e8.py`
  (the `e10/build_e10.py` analog), which reconstructs interest coverage per J9 event from the annual DFP income statement
  (DRE) base, reusing the `e8/characterize_events.py` functions bit for bit (`root`, `read`, `load_store`, `panel_e8`,
  `to_float`), joins the J9 12-month total excess return (`ret_total - bova`, read only at the join step), applies the
  layout guard (item 10a), decision A (the no-interest-burden drop, item 10b), keeps negative-EBIT rows (decision B, item
  11), drops `2023-12-08` (item 4), drops rows with no 12-month return (item 6), asserts the (`lr`, `e`) key uniqueness
  (item 3) and the no-j9-event count (item 7), and writes `e8/events_e8.csv` + `e8/build_e8_counts.json`. This script calls
  NO `fish.score` and reads NO holdout.
  Ran it once. Every reconciliation target from `event_set.json` matches exactly (C-012): 1,879 events total, 1,819
  computable primary coverage, 60 non-computable (parts sum to 60: 0 no-cnpj + 3 no-DFP + 0 bank/insurer layout + 57
  no-interest-burden + 0 missing-leg), 57 decision-A drops, 235 negative-EBIT (kept), 195 `2023-12-08` computable rows
  dropped, 0 no-return drops, 1,624 scored rows (= 1,819 - 195 - 0), 211 distinct companies scored, per-date counts
  173-194 on the 9 effective dates (every date 3.46x+ over the 50-event floor), the `,E8-` sum check = 1,879, the (`lr`,
  `e`) uniqueness assertion PASS, the miss_breakdown {no interest burden 57, prior-year coverage undefined 21} matching.
  Hand-check root 03847461 (Extração Mineral) bit for bit: coverage 6254.509433962264 on the 2022-12-31 base (dates
  2023-11-30 / 2023-12-08 / 2024-01-25) and 3463.723484848485 on the 2023-12-31 base (2024-05-16 onward), the
  point-in-time base switch correct, both reconcile to the event_set rounded values.
  Decision rule applied (best protect the evidence): build the panel and HOLD the one scored `fish.score` run to a
  separate later step (D-023 cadence: never score in the same step that builds the panel). The scored run is an
  irreversible one-shot ledger write, so splitting build from score keeps a same-context confirmation bias out of the
  scored read (LESSON 7, rule 7). Nothing new was chosen here beyond the pre-frozen BUILD-E8 / PREREG-E8 spec, so there
  is no post-freeze construction choice to record (LESSON 21). Verified on disk (C-012 / C-050): `fishing/ledger.csv` 154
  lines, 0 `E8` rows on the case-sensitive `,E8-` anchor with positive control `,E10-` / `,E5-` / `,E1-` each 1 (true
  absence, not a wrong-anchor artifact); locked holdout `b2/px_acn_holdout.parquet` mtime 2026-11-05 21:42:55 unchanged.
  No `fish.score` ran, no frozen PREREG / SURVIVORS / ledger row / holdout was touched. The 6 h agent-work cap continues
  from the signature (2026-11-25T08:12:45Z). Next step (a NEW run): write `e8/score_e8.py`, the one `fish.score` call
  (item 13), the verdict off the dict (items 14, 16), the trap-defense reads (D), the report-only reads (E, F), and
  `e8/RESULTS-E8.md`; then the mandatory fresh-context audit before any claim of a result.
- D-090 (agent, by delegation) T-022 E8 SCORED once (BUILD-E8 section J step 2). Wrote `BASE/e8/score_e8.py` (the
  `e10/score_e10.py` analog) and ran the one `fish.score(name="E8-primary", family="E8", returns="total", n_perm=2000,
  seed=11)` over the 1,624 scored rows. Raw search output, verdict read off the dict (item 16, FM dropped): **search
  PASS** — events 1,624 (>=50), pooled Spearman rho 0.2446 (>0), company-block p 0.0005 (<0.01), stratified block p
  0.0005, years_same_sign True, rho_without_top (drop 38456921) 0.2336 (>0). This is the FIRST E-arc PASS (E1/E5/E10
  all FAIL/INCONCLUSIVE). The mandatory trap-defense CLASSIFIES it (item 21, it does not flip the mechanical verdict):
  the within-company rho is -0.0267 winsorized / -0.0265 raw and the circular-shift placebo max|rho| is 0.278, as strong
  as the true rho, so E8 is a BETWEEN-company cross-sectional ranking, NOT a timing effect — the LESSON 12 / B2/J9/X1
  signature, disclosed in advance in the frozen PREREG/BUILD (85% between-company). The company-block null is the valid
  null for a cross-sectional ranking claim (the X1 D-018 framing), so the PASS stands as a ranking claim. Report-only
  GAP (highest-coverage quintile minus lowest) +31.25 pp, all sensitivities (decision-A re-add, R$1mi burden floor,
  all-10-dates) move nothing material (written in `e8/RESULTS-E8.md`).
  Two judgment calls logged (best protect the evidence). (1) HOLDOUT DEFERRED, not opened. A search PASS makes E8
  survivor-eligible and the 2021-2022 J9 holdout is available (J9 is INCONCLUSIVE, so no prior holdout run consumed
  it), but AGENTS rule 6 and BUILD-E8 item 17 order the mandatory fresh-context audit BEFORE any result claim, any
  SURVIVORS freeze, any INDEX row and any holdout open. The scored run stays its own step (D-023 cadence). So no
  survivor was frozen, no INDEX row written, the holdout was not touched this run. (2) CHANGE companion sign executed
  LITERALLY as frozen. BUILD-E8 item 32 freezes the report-only CHANGE signal as `-delta` while also saying it should
  share the `+coverage` primary's rho>0 convention; those two are internally inconsistent (for +coverage the consistent
  change signal is +delta). The CHANGE companion is report-only (zero verdict impact) and the construction is frozen
  (rule 7 / LESSON 21 / hard constraint 2 forbid retuning a frozen choice after the result), so I ran the literal
  `-delta` (CHANGE rho -0.0475) and DISCLOSED the sign inconsistency in `e8/RESULTS-E8.md` for the mandatory audit to
  adjudicate, rather than silently "correct" a frozen doc.
  Verified on disk (C-012 / C-050): `fishing/ledger.csv` 154 data rows, exactly 1 `E8-primary` row on the
  case-sensitive `,E8-` anchor (was 0; positive control `,E10-` / `,E5-` / `,E1-` each still 1), logged_at
  2026-11-26T00:18:11; locked holdout `b2/px_acn_holdout.parquet` mtime 2026-11-05 21:42:55 UNCHANGED;
  `e8/results_e8.json` and `e8/RESULTS-E8.md` written. No frozen PREREG / SURVIVORS / holdout touched; no prior ledger
  row edited. The 6 h agent-work cap continues from the signature (2026-11-25T08:12:45Z). Next step (a NEW run): the
  mandatory fresh-context audit (AGENTS rule 6; the `axes/` + the canonical correctness axis + a false-positive
  evaluator) BEFORE any result claim, any SURVIVORS freeze, any `research/INDEX.md` row, or any holdout open.

- D-091 (agent, by delegation) T-022 E8 mandatory fresh-context audit DONE, round 1; the search PASS is adjudicated REAL
  and the holdout is cleared to open (BUILD-E8 section J step 3; AGENTS rule 6). Pinned the 10 audited files by sha256
  (`audit-e8/r1/SHAS.txt`, all intact this run; PREREG `73912e52`, `fish.py` `d5aebe50`) and ran four fresh-context auditors
  on the canonical axes read verbatim — correctness (audit-convergence) + quant-harness `axes/` look-ahead, stats-validity,
  blind-replication (concentration-robustness folded into stats CHECK 3/6, the e10/e14/d3 precedent) — plus a false-positive
  evaluator, each barred from the locked holdout and from `fish.score` (pure helpers only, so no ledger row is minted).
  Recorded `audit-ledger record keranos-e8-interestcoverage 1 --real 4 --latent 2 --fp 0 --repo .../e8 --threat-model
  audit-e8/r1/THREAT-MODEL.md --budget 3` (rounds=1 last=1 budget=3 clean_streak=0 state=CONTINUE; scoped to `e8/` because
  keranos-x1-redflag still holds the BASE scope, the X2/E-arc precedent).
  OUTCOME: (A) no finding changes the mechanical search PASS (events>=50 AND p_block<0.01 AND rho>0 AND years_same_sign AND
  rho_without_top>0, all reconciled bit-for-bit); (B) no statistical or correctness reason to withhold opening the locked
  2021-2022 J9 holdout. Stats (the pivotal axis) adjudicated the disclosed trap — within-company rho -0.0267 with a
  circular-shift placebo max|rho| 0.278 as strong as the true rho 0.2446 — as the PRE-REGISTERED, statistically correct
  signature of a between-company cross-sectional ranking (a time-shift of a near-constant per-company series cannot destroy
  the cross-section; the company-block permutation is the valid null for a ranking claim, the X1 D-018 framing), NOT evidence
  of spuriousness; the null is well-centred (mean +0.0012, obs 4.7 sd out), robust to every leave-one-company (0.2336-0.2554)
  and leave-one-sector (0.2025-0.2662) removal, survives sector-neutralization (+0.19), stable across all 3 annual cycles,
  and clears <0.01 even with the whole negative-coverage distress tail dropped (rho 0.1438, p 0.0045). Look-ahead ZERO
  (0/1624 scored events use a DFP base or version delivered after E). Correctness no logic bug. Blind reconciles (independent
  rebuild rho 0.2431, both PASS). FP evaluator REAL=4 LATENT=2 FP=0; the 4 REAL are all LOW and non-verdict-changing: F1
  cosmetic counter label (235 neg-EBIT flag vs 214 computable neg-coverage), F2 a spec-PROSE sign error for decision A
  (PREREG line 102 / BUILD item 10b say drop "finexp<=0" while the data-correct code drops "finexp>=0", reproducing the 57
  no-burden drops), F5 the company-block p reported at the 2000-draw floor 0.0005 (tightened to 60000 draws, true p <= 5e-5,
  which clears even the all-153-ledger-tries Bonferroni and the same-panel E1/E5/E10/E8 family — it only strengthens the
  result), F6 the report-only +31.25pp GAP being a gross long-short whose spread sits entirely in an un-shortable distressed
  short leg (long-only leg -9.2% excess, NOT tradeable alpha); the 2 LATENT are the "consolidated else individual"
  granularity ambiguity (both readings PASS) and the duplicate-row pick determinism nit (root 58119199, frozen data yields
  the correct value). The frozen CHANGE -delta sign inconsistency (BUILD-E8 item 32, flagged by D-090) was adjudicated a
  disclosed report-only, zero-verdict-impact note.
  Decision rule applied (best protect the evidence): run the mandatory audit BEFORE any survivor freeze / INDEX row / holdout
  open (AGENTS rule 6, the e10/e14/d3/x1 order); close the audit at round 1 (two clean rounds are unreachable for a frozen
  one-shot run and the 4 REAL are all LOW report-only/doc/caveat, none holdout-gating — a budget extension is the operator's
  call, C-097). The two documentation findings (F1, F2) are recorded here and in `e8/RESULTS-E8.md` WITHOUT editing the
  frozen PREREG (`73912e52`) or BUILD-E8 (rule 7 / hard constraint 2: never edit a frozen PREREG; re-running to "fix" the
  prose would risk tuning after the result). Did NOT freeze the survivor or open the holdout in this same step: the survivor
  freeze is a consequential design act (the S4 holdout sample + Bonferroni pass bar) and the one-shot holdout is irreversible,
  so each stays its own step (D-023 cadence; the task's own "separate later step"). Folded the audit into `e8/RESULTS-E8.md`
  and added the E8 `research/INDEX.md` row (the FIRST PASS of the arc). Verified (C-012/C-050): holdout
  `b2/px_acn_holdout.parquet` mtime 2026-11-05 21:42:55 UNCHANGED; `fishing/ledger.csv` still exactly 1 `,E8-` row (154 data
  lines, controls `,E10-`/`,E5-`/`,E1-` each 1); the 10 pinned shas all match on disk. No frozen PREREG / SURVIVORS / ledger
  row / holdout touched; no prior ledger row edited. Next (a NEW run): freeze the E8 survivor as `SURVIVORS.md` S4 (LESSON 19
  snapshot + `SURVIVORS.sha256`), then — a SEPARATE later step — the one-shot holdout run via the holdout script.

- D-092 (agent, by delegation) T-022 E8 survivor FROZEN as `fishing/SURVIVORS.md` S4, before any holdout run (LESSON 19;
  the AGENTS rule 6 order; the search PASS is audit-confirmed REAL, D-091). Appended the S4 entry (the E8 measure +
  point-in-time annual-DFP rule, the layout guard, decisions A/B/C, the +coverage sign, the 9 effective search dates, the
  between-company ranking classification, the implementation files + frozen shas, the 2021-2022 J9 holdout sample and the
  exact inputs to rebuild coverage on holdout-period data, the pass bar, the F1/F2 documentation findings, the report-only
  reads). Stored the full current bytes to `fishing/survivors_snapshots/0e1c6f6e...47d8.md` and updated
  `fishing/SURVIVORS.sha256` to `0e1c6f6eac93309920feca73dbf15d8125b5beba22d42500d1c7ec8c1c8547d8` (`shasum -c` OK;
  snapshot filename sha == content sha; the prior e6cd882b snapshot is preserved).
  Two delegated sub-decisions, the rule applied = best protect the evidence:
  (1) Bonferroni survivor-count = 4. The S4 pass bar is rho > 0, the same sign in both holdout years (2021 and 2022),
  company-block p < 0.05 / 4 = 0.0125, and rho >= 0.1223 (half the search rho 0.2446). S1, S2 and S3 each spent a one-shot
  read of the locked sample before E8 (S1 run, S2 run then withdrawn, S3 run then invalidated). A read already spent still
  counts for the multiple comparison PROTOCOL rule 6 corrects, so E8 is the fourth survivor sent. This matches the S3 entry
  ("0.05 / 3 = 0.0167, third survivor sent after S1 and S2"). The frozen PREREG-E8 (`73912e52`, line 188) wrote "the number
  of survivors sent (one)", a documentation error that counted only E8 and ignored S1, S2 and S3 already sent. PROTOCOL rule
  6's authoritative text is "0.05 / (number of survivors sent)". The honest count 4 is STRICTER than the frozen prose
  (0.0125 vs 0.05), adopted after the PASS, so it cannot be tuning-to-pass (a stricter bar can only make a holdout pass
  harder). The frozen PREREG is NOT edited (rule 7 / hard constraint 2); recorded as a disclosed post-freeze documentation
  deviation, the F1/F2 class. The task note itself directed this honest recount at the freeze step.
  (2) holdout APPROVED (T-022 flipped holdout: locked -> approved). E8 passed the search bar under its frozen spec
  (`73912e52`) and the audit adjudicated the PASS REAL (D-091), so it is a qualified survivor and the one-shot 2021-2022 J9
  holdout read is authorized (hard constraint 1: open a holdout only for a survivor that passed under its frozen spec,
  through the holdout script; this is an agent action, not an operator hard stop; the FY2019/FY2020 DFP the holdout needs is
  CVM open structured data, free, not a COTAHIST download). The run itself stays a SEPARATE later step (the D-023 cadence;
  the one-shot read is irreversible, so the freeze and the read are each their own run).
  Observed a pre-existing integrity drift and closed it: `fishing/SURVIVORS.sha256` recorded e6cd882b (mtime Nov 10) while
  the live `SURVIVORS.md` had drifted to a60bafd5 (mtime Nov 12), because the T-003 S3 result + corrected-search notes were
  appended without re-snapshotting or updating the sha. Confirmed by diff that only those appended notes differ and the
  frozen S1/S2/S3 DEFINITIONS are byte-identical to the e6cd882b snapshot (no frozen entry was tampered). The S4 freeze
  captures the full current content (the S3 notes included) in the new 0e1c6f6e snapshot and re-establishes the hash match.
  Nothing is lost (the a60bafd5 interim content is a strict subset of the new snapshot).
  Verified (C-012 / C-050): `shasum -c fishing/SURVIVORS.sha256` OK; the snapshot `0e1c6f6e...47d8.md` byte-identical to the
  live file; holdout `b2/px_acn_holdout.parquet` mtime 2026-11-05 21:42:55 UNCHANGED; `fishing/ledger.csv` still exactly 1
  `,E8-` row. No frozen PREREG / ledger row / holdout touched; no prior SURVIVORS entry or note edited (append-only). Next
  (a NEW run): the one-shot E8 holdout via a holdout script (`holdout_e8.py`, the holdout_x2.py analog), reusing
  `e8/characterize_events.py` on holdout-period data — fetch FY2019 and FY2020 DFP from CVM open data, build the 2021-2022
  coverage cross-sections point-in-time, join the 12-month total excess return from the locked holdout prices, and score
  once against the frozen S4 pass bar.

- D-093 (agent, by delegation) T-022 E8 holdout — fetched the missing DFP and built the holdout-period coverage panel
  SIGNAL SIDE ONLY, splitting the one-shot holdout into a build run (this one) and a separate score run (next). Reason:
  the D-023 build-before-score cadence. The irreversible act is the read of the locked `b2/px_acn_holdout.parquet` (the
  12-month return join) plus the `fish.score` and the frozen-bar verdict. That act starts from a panel I have already
  checked, so a fetch error, a schema shift in the older DFP, or a point-in-time surprise surfaces BEFORE the one-shot
  read, not during it. This build touches no price parquet, joins no return, and calls no `fish.score`.
  Did: (1) fetched FY2019 and FY2020 DFP from CVM open data (`dados.cvm.gov.br/.../DFP/DADOS/dfp_cia_aberta_{2019,2020}.zip`,
  structured open data, rule 8 / LESSON 11, not a hard-stop download). Both HTTP 200, exact content-length, valid zips,
  index + DRE con/ind members present, DRE header matches the loader schema, and 3.05 carries DS "Resultado Antes do
  Resultado Financeiro e dos Tributos" and 3.06.02 "Despesas Financeiras" (the bank-layout variants present and correctly
  excluded). Installed under `../deep-research/raw/dfp/`, sha256 appended to that dir's `SHA256SUMS`
  (2019 bc82a116..., 2020 8fb97d18...). (2) wrote `e8/build_holdout_e8.py`, reusing `e8/characterize_events.py` verbatim
  (`read`, `root`, `load_store`, `panel_e8`), and ran it. Output `e8/holdout_events_e8.csv` (1,749 rows, one per holdout
  (root, date)) + `e8/build_holdout_e8_counts.json`.
  Result (signal side): 1,749 events, 0 duplicate (root, date) keys (uniqueness assertion PASS, LESSON 13), 1,607
  computable coverage, 142 non-computable (no-cnpj 0, no-DFP 19, bank/insurer layout 58, missing-leg 0, decision-A
  no-interest-burden 65; parts sum = 142, reconciles). 228 negative-EBIT kept (decision B). Per-date computable 195-205,
  floor-50 clearance 3.9x. Hand-check root 00001180 (Eletrobras) bit-for-bit against the raw con DRE: 2021-04-19 base
  FY2020 EBIT 8,624,292,000 finexp -10,802,169,000 coverage 0.79839; 2022-04-22 base FY2021 EBIT 13,050,695,000 finexp
  -8,495,058,000 coverage 1.53627 — the point-in-time base switch is correct, con preferred over ind.
  Sub-decision / finding (a): set the store year range to FY2019-FY2022 (`characterize_events.DFP_YEARS` set on the
  module at run time; the file on disk is NOT edited, its frozen sha stays intact). 30 of the 1,749 events reach a
  2022-dated annual base, which CONTRADICTS S4's parenthetical "the bases the 2021-2022 events reach are FY2019, FY2020
  and FY2021". They are non-December fiscal-year companies whose latest annual DFP delivered DT_RECEB <= E carries a 2022
  DT_REFER (e.g. a 2022-03-31 fiscal year filed mid-2022). The frozen RULE is "the latest annual delivered on or before
  E"; applying it faithfully (reusing `panel_e8` verbatim, the same machinery the search ran) picks those 2022 bases.
  Excluding FY2022 would force a stale base, a point-in-time error. So the build follows the frozen rule; S4's prose was
  an incomplete enumeration that assumed all-December fiscal years. Disclosed, build is the more-correct read, not a
  deviation.
  Sub-decision (b): the holdout primary keeps the frozen 8-date sample. The 2022-08-25 / 2022-08-29 pair is a 4-day
  near-duplicate (202 roots computable on both, all 202 with identical coverage, both selecting the same FY2021 base) —
  the LESSON 13/14 within-company near-duplicate, more companies than the search's single 2023-12-08 case. I do NOT drop
  2022-08-29 from the primary: AGENTS rule 10 forbids a holdout on a spec changed after the freeze, and S4 lists all 8
  dates as the sample and does not name a date to drop (its "same rules" enumeration is point-in-time base, codes, basis,
  layout guard, decisions A/B/C, winsorize bounds — no date-drop). The company-block null is built for within-company
  persistence (LESSON 3). The score run adds a drop-08-29 report-only sensitivity, mirroring the search's all-10-dates
  sensitivity.
  Open for the score run (decide pre-join, not now): (i) the "same sign in each holdout event year (2021 and 2022)" bar —
  2023-02-09 is a third calendar year; recommend grouping it with 2022, since the frozen bar enumerates only 2021 and
  2022 and the sample is framed the "2021-2022 J9 holdout" (the score run confirms against the dump's reference quarter);
  (ii) confirm the locked parquet covers each event's full 12-month forward window — events without a complete window drop
  (J9 decision 7), which may thin or drop the 2023-02-09 date; this is the right-censoring check (instrument-validity
  item 10), resolved only by reading the parquet, so it belongs to the one-shot run.
  Verified (C-012 / C-050): locked `b2/px_acn_holdout.parquet` mtime 2026-11-05 21:42:55 UNCHANGED; `fishing/ledger.csv`
  still exactly 1 `,E8-` row (no holdout row minted, controls `,E10-`/`,E5-`/`,E1-` each still 1); `e8/characterize_events.py`
  not edited (mtime 2026-11-25 04:12:46). No frozen PREREG / SURVIVORS / ledger row / holdout parquet touched. Next (a NEW
  run): the one-shot `e8/holdout_e8.py` (the holdout_x2.py analog) reads `e8/holdout_events_e8.csv`, joins the 12-month
  total excess return vs BOVA11 from the locked parquet, scores once via `fish.block_p` / `block_p_stratified`, and applies
  the frozen S4 bar (rho > 0; same sign each holdout year; company-block p < 0.0125; rho >= 0.1223).

- D-094 (agent, by delegation) T-022 E8 holdout — built the holdout RETURN LEG as a run of its own, before the score,
  and froze the last pre-join choices. Reason: the one-shot holdout read is the single most irreversible act in the
  harness, and the coverage panel (D-093) was checked while the return leg was still an unchecked surface (the locked
  parquet reads, the Yahoo coverage of 2021-2022 tickers, the right-censoring of the late dates). The canonical holdout
  (holdout_x2.py) already splits a build stage that computes prices and returns "in separate checks, no joint statistic"
  from a score stage that computes the one joint statistic. This applies the same D-023 rationale one level deeper:
  surface every surprise before the irreversible read, not during it. A per-event excess return carries no information
  about the coverage hypothesis until it is paired with the signal rank, so this run joins no coverage, reads no coverage
  panel, and computes no rank. It spends nothing of the one-shot read.
  Did: wrote e8/build_holdout_returns_e8.py, reusing the J9 pipeline return machinery VERBATIM (build_events_j9.Prices
  index calendar, build_events_j9.Yahoo splits and dividends, the H = 252 session window, the right-censoring drop). It
  reads only b2/holdout_events_b2.csv (root, date, ticker — the frozen holdout event list, signal-agnostic) and the
  locked b2/px_acn_holdout.parquet. Output e8/holdout_returns_e8.csv (1,749 rows, excess return or a drop reason per
  (root, date)) + e8/build_holdout_returns_e8_counts.json.
  Result (signal side only, no rho): 1,298 computable excess returns, reconciled = 1,749 - 118 financial-sector -
  135 under-200-hist - 196 window-not-complete - 2 no-price-at-entry. Per holdout event year 2021 = 711, 2022 = 587
  (both far over the 50 floor). Hand-check root 33000167 PETR4 2021-04-19 bit for bit against the raw parquet: entry
  i0 = 2021-04-20, i1 = x = 2022-04-26 (not early), entry open 24.33, exit close 30.06, independent ret_price 0.235512
  and bova -0.101809 both match the stored values exactly.
  Sub-decision (i), right-censoring (the S4 holdout, J9 decision 7, instrument-validity item 10): the locked parquet
  ends 2023-12-28, so a 12-month (252-session) forward window is complete for all dates up to 2022-11-25 (272 sessions
  after E) and NOT for 2023-02-09 (219 sessions after E, and E + 365 = 2024-02-09 is past the data). All 196
  window-not-complete drops are 2023-02-09 events, so the late date censors out entirely. The holdout scores on the 7
  dates 2021-04-19 through 2022-11-25. I confirmed the parquet actually covers 2020-01-02 to 2023-12-28 (the S4 prose
  "COTAHIST 2020-2022" undercounted; the file carries 2023 too), so no COTAHIST download is needed and no operator
  hard stop is hit.
  Sub-decision (ii), the holdout event year for the same-sign bar: group by the PGFN dump's reference year (the dump
  column), so 2023-02-09 (the 2022_trimestre_04 dump) is event year 2022, not a third calendar year. The frozen S4 bar
  names exactly two holdout event years (2021 and 2022) and the dump year gives that split. Moot in the end because
  2023-02-09 censors out, but frozen pre-join to protect the evidence. The scored events fall only in 2021 and 2022
  (verified).
  Sub-decision (iii), Yahoo dividend and split coverage: reuse build_events_j9.Yahoo VERBATIM against j9/yahoo plus
  yahoo_successor.json, with NO new fetch. 239 of the 1,298 scored events (65 tickers, mostly names delisted by 2023:
  ELET6, CESP6, BRML3, BTOW3) have no usable Yahoo record, so their total return is the fatcot-adjusted price plus the
  IPE jump-neutralization, with no dividend reinvestment. Reasons: (a) S4 says the holdout reuses the pipeline functions
  verbatim, and the missing-record path is part of that code; (b) a live fetch of 2026 for delisted tickers is not
  reproducible and some would not resolve, and a holdout must be reproducible; (c) adding records the frozen pipeline did
  not have is a post-freeze input change, the LESSON 21 class; (d) the bias is CONSERVATIVE — a missed dividend
  understates a payer's total return, which can only ATTENUATE a rank correlation and make the confirmation harder, never
  manufacture a false PASS. The exposure is disclosed, and the score run adds a drop-missing-Yahoo report-only
  sensitivity. If the verdict flips when those events drop, that is a material finding and the PASS is not clean; it goes
  to the mandatory post-holdout audit.
  Sub-decision (iv), universe filters: applied the J9 return-leg filters (financial firms out by cad sector, a stock on
  >= 200 of the 252 sessions before entry, a price at entry, a complete forward window, a close after entry, BOVA11
  present). Did NOT apply the J9 signal-construction drops (ITR balance sheet, share count) — they build the J9 DD
  control, not the return, and in the search they dropped 0 events of the E8-computable subset.
  Verified (C-012 / C-050): BEFORE and AFTER the run the locked b2/px_acn_holdout.parquet mtime is 2026-11-05 21:42:55
  UNCHANGED, and fishing/ledger.csv is 154 data lines with exactly 1 ,E8- row (this build mints no ledger row). The
  run reads the parquet, it does not write it. No frozen PREREG / SURVIVORS / ledger row / holdout parquet touched; no
  coverage panel read; no fish.score; no rho. Next (the irreversible run): e8/holdout_e8.py joins the checked coverage
  panel (e8/holdout_events_e8.csv) with this checked return leg (e8/holdout_returns_e8.csv) on (root, date), scores ONCE
  via fish.spearman / fish.block_p / fish.block_p_stratified, and reads the verdict off the frozen S4 bar. It adds the
  drop-missing-Yahoo and drop-2022-08-29 report-only sensitivities. A holdout PASS then goes to a forward spec; a FAIL
  stops E8 at the search PASS.
- D-095 (agent, by delegation) T-022 E8 holdout — ran the one-shot holdout SCORE. VERDICT: PASS, the first survivor of
  the program to confirm out-of-sample.
  Context: E8 is a qualified survivor (search PASS, audit round 1 REAL, frozen SURVIVORS S4, holdout approved D-092), and
  the two input panels were built and checked (D-093 coverage, D-094 return leg). This step was the irreversible read.
  Did: wrote e8/holdout_e8.py (the holdout_x2.py analog, refuses to run twice on fishing/holdout_results_e8.csv). It joins
  the checked coverage panel (e8/holdout_events_e8.csv, signal = +coverage) and the return leg (e8/holdout_returns_e8.csv,
  12-month total excess vs BOVA11) on (root, date), asserts the (root,date) key is unique (LESSON 13), asserts every
  scored date is one of the 8 frozen S4 holdout dates, asserts 2023-02-09 censors out and the event years are exactly
  2021 and 2022, then scores ONCE via fish.spearman / fish.block_p / fish.block_p_stratified. It does NOT call fish.score
  (that is the search scorer: it rejects pre-2023 rows and appends to the ledger; the holdout uses the fish primitives
  directly, the holdout_x2.py precedent). The locked b2/px_acn_holdout.parquet is never opened by this script (the return
  leg had already extracted the excess from it). Snapshotted the SURVIVORS bytes it hashed (LESSON 19; the S4 freeze
  snapshot 0e1c6f6e already existed, not rewritten). Before the run I validated the join shape in a throwaway inspection
  that computed NO rho (panel membership only, already fixed by the builds): 1,236 joinable (root, date) cells, 233
  companies, 7 dates, both event years present.
  Result (PASS, all four frozen S4 conditions): events 1,236, companies 233, 7 dates (2023-02-09 censored). Pooled
  Spearman rho +0.2463 (reproduces the search rho +0.2446 almost exactly, on cross-sections the signal never saw); the
  same sign each event year (2021 +0.2413, 2022 +0.2524); company-block p 0.0005 (bar < 0.0125); stratified block p
  0.0005; rho +0.2463 >= the 0.1223 half-effect bar. Report-only, neither flips the verdict: drop the 239 dividend-missing
  (no-Yahoo) events -> 1,011 rows, rho +0.2137 (still > 0.1223), p 0.0005; drop the 2022-08-29 near-duplicate -> 1,044
  rows, rho +0.2505, p 0.0005.
  Decision: record the holdout PASS and STOP at the one-shot read. Protect-the-evidence rule: (a) the PASS confirms that a
  cross-sectional RANKING (a low interest coverage predicts a lower 12-month total excess return) reproduces out-of-
  sample; it is NOT a timing signal (S4 classifies it as an 85%-between-company trait, within-company rho ~ -0.03, placebo
  as strong as the true rho) and the +31 pp GAP is NOT tradeable (an un-shortable distressed short leg, long-only leg
  -9.2% excess, audit round 1 finding 6); (b) no result is claimed yet — AGENTS rule 6 requires the mandatory
  fresh-context post-holdout audit before any result is claimed and a forward test before any money decision; (c) did NOT
  start a forward spec in the same run that read the holdout (the D-023 one-step-per-run discipline); (d) frozen
  PREREG/SURVIVORS untouched, no ledger row minted (the holdout is not a search try), hard constraint 2 kept.
  Verified (C-012 / C-050): BEFORE and AFTER the run the locked b2/px_acn_holdout.parquet mtime is 2026-11-05 21:42:55
  UNCHANGED; fishing/ledger.csv still has exactly 1 ,E8- row (the search PASS, no holdout row); fishing/SURVIVORS.sha256
  matches the live SURVIVORS.md (shasum -c OK, 0e1c6f6e); fishing/holdout_results_e8.csv written once (did not exist
  before). Files: e8/holdout_e8.py, fishing/holdout_results_e8.csv, e8/HOLDOUT-E8-RESULTS.md, research/INDEX.md (E8 row),
  research/TASKS.md (T-022). Next: the mandatory post-holdout audit (rule 6).
- D-096 (agent, by delegation) T-022 E8 holdout — ran the mandatory POST-HOLDOUT AUDIT (AGENTS rule 6), round 2 of the
  keranos-e8-interestcoverage ledger. VERDICT: the holdout PASS is audit-confirmed a REAL out-of-sample reproduction; the
  E8 forward spec may open.
  Context: the E8 holdout scored PASS (D-095), the first survivor of the program to confirm out-of-sample. Rule 6 requires
  a fresh-context post-holdout audit before any result is claimed. For a holdout PASS the danger is the mirror of a FAIL
  audit: a FALSE PASS that would wrongly open the forward spec (and later a money decision).
  Did: pinned the 17 files the holdout chain depends on by sha256 (audit-e8/r2/SHAS.txt, including the locked parquet
  53d33333, unchanged before and after); wrote audit-e8/r2/THREAT-MODEL.md (the false-PASS model, the three-stage holdout
  chain D-093/D-094/D-095, the two disclosed items); ran four fresh-context auditors on the canonical axes read verbatim
  (correctness from audit-convergence, plus quant-harness/axes/ look-ahead, stats-validity, blind-replication) and a
  false-positive evaluator, each barred from fish.score, from re-running holdout_e8.py, from deleting the one-shot lock, and
  from writing the locked parquet. Recorded `audit-ledger record keranos-e8-interestcoverage 2 --real 3 --latent 2 --fp 0`
  (rounds=2 budget=3 clean_streak=0 latent_total=4 state=CONTINUE).
  Result (real 3 / latent 2 / fp 0, none verdict-changing, none holdout-gating): blind returned ZERO FINDINGS — an
  independent rebuild from the frozen S4 recipe + raw DFP + the locked parquet reproduced rho +0.2463, rho_2021 +0.2413,
  rho_2022 +0.2524, p 0.0005 and the four-conjunct PASS, with its own Spearman and permutation. Look-ahead ZERO (every
  scored event uses a DFP base delivered DT_RECEB <= E, min gap 3 days; the FY2019/FY2020 open-data fetch and all
  restated-latest bases drop rather than leak; the FY2022 December base_ref rows sit only on the right-censored 2023-02-09
  and none score; the 13 scored FY2022-base rows are legitimate non-December fiscal years). Correctness bit-for-bit, and the
  applied bar (0.05/4 = 0.0125, half-effect 0.1223) is the stricter honest-count bar, never more lenient than S4. Stats: the
  PASS survives every valid null (non-strat and same-sample strat both 0.0005; larger draws < 2e-5, clearing a program-wide
  0.05/153 haircut and a two-sided test), every leave-one-company (0.2353-0.2596) and leave-one-sector (min 0.2287) removal,
  and the drop-08-29 near-duplicate (0.2505). The one REAL MEDIUM (verdict-safe), raised by stats and look-ahead: the
  dividend-missing (no-Yahoo) set INFLATES rather than attenuates the rank (those names skew low-coverage, low-return), so
  the honest out-of-sample effect size is the dividend-complete rho +0.2137 (about 0.033 below the headline +0.2463, still >
  the 0.1223 bar). Two LOW doc corrections (the 239 dividend-missing count is 225 in the scored set; the locked parquet spans
  2020-2023 not "2020-2022") and two LATENT future-harness notes (a dead (root,date) dedup assert in holdout_e8.py:129 —
  uniqueness is genuinely enforced upstream; a print-not-raise base-year recon in build_holdout_e8.py:266-268). FP evaluator:
  no false positives, the auditors did not over-claim; the round-1 items (Bonferroni 4, between-company classification,
  non-tradeable +31 pp GAP) raised no holdout-specific reason to revisit.
  Decision: the holdout PASS stands and is audit-confirmed REAL; the E8 forward spec may open (rule 6: a forward test before
  any money decision), carrying the honest holdout effect size +0.2137 (dividend-complete), not the headline +0.2463, plus a
  survivorship caveat (225/1,236 names dividend-unobserved, mostly delisted). Protect-the-evidence: no re-run, no re-score, no
  better number adopted (rule 7); the frozen PREREG-E8 / SURVIVORS S4 / BUILD-E8 / holdout_results_e8.csv / the E8 ledger row
  are untouched; the dividend-missing finding is a documentation correction to e8/HOLDOUT-E8-RESULTS.md only. Closed the audit
  at round 2 (two consecutive clean rounds are unreachable for a frozen one-shot PASS; a budget extension is the operator's
  call, C-097; the D-091/D-003/D-018/D-025/D-040/D-048/D-055/D-071/D-077/D-083 precedent). Did NOT start the forward spec in
  the same run (the D-023 one-step-per-run discipline).
  Verified (C-012/C-050): the locked b2/px_acn_holdout.parquet mtime 2026-11-05 21:42:55 and sha256 53d33333 are UNCHANGED
  across all five auditors; fishing/ledger.csv still holds exactly 1 ,E8- row (155 lines, no holdout row minted); the
  one-shot lock fishing/holdout_results_e8.csv is intact; fishing/SURVIVORS.sha256 matches the live S4 (0e1c6f6e). Files:
  audit-e8/r2/{THREAT-MODEL.md, SHAS.txt, correctness/FINDINGS.md, lookahead/FINDINGS.md, stats/FINDINGS.md,
  blind/FINDINGS.md, fp/EVAL.md}, e8/HOLDOUT-E8-RESULTS.md (dated audit section + the dividend-missing wording correction),
  research/INDEX.md (E8 row), research/TASKS.md (T-022). Next: the E8 forward spec (rule 6).
- D-097 (agent, by delegation) T-022 E8 forward — wrote and FROZE BASE/e8/FORWARD-E8.md (sha256
  8c01afa3713450043181386ef09b3315e0cc28da0b8fdd4df74892a6848c9e6e, signature e8/FORWARD-E8.md.signature with
  signed_at_utc 2026-11-27T03:14:46Z), signed BEFORE any 2026 cross-section is joined with a return (hard constraint 2 /
  rule 1). This is the AGENTS rule-6 forward test for the E8 survivor (search PASS D-091, holdout PASS audit-confirmed REAL
  D-096), the step named in D-096 / HOLDOUT-E8-RESULTS / the S4 next-step.
  Context: E8 is a qualified survivor but its finding is a non-tradeable BETWEEN-company solvency rank (LESSON 10: the +31 pp
  GAP has an un-shortable distressed short leg, the long-only leg is -9.2% excess; coverage is 85% a stable company trait).
  So the forward can only move confidence in the cross-sectional rank, it cannot unlock a trade whatever its sign. The spec
  applies the frozen SURVIVORS S4 recipe (snapshot 0e1c6f6e, PREREG-E8 73912e52, fish.py d5aebe50) verbatim through
  e8/characterize_events.py, with NO signal rule change.
  Did: wrote the spec with (a) the what-this-is / what-this-is-not framing (survivor + rule-6 read, but no trade follows),
  (b) the honest effect size to beat +0.2137 (dividend-complete holdout, D-096), NOT the headline +0.2463, with the
  survivorship caveat (225/1,236 holdout names dividend-unobserved, mostly delisted); (c) the recipe applied verbatim
  (coverage = EBIT 3.05 / abs(finexp 3.06.02), point-in-time annual DFP base delivered <= E, layout guard, decisions A/B/C,
  +coverage sign, 1/99 winsor for the within-demean only, raw for the rank, 12-month total excess vs BOVA11); (d) the 2026
  forward sample = the J9 rebalance cross-sections extended to 2026, four seasonal dates, none scoreable now (12-month
  horizon, earliest completes about 2027-01, matching T-008/T-009); (e) the named operator hard stop (COTAHIST 2026 for
  entry + COTAHIST 2027 for the 12-month exit, re-parsed into the J9 price panel which ends 2025-12-30; the J9 pipeline
  extended to the 2026 PGFN dumps; FY2024/FY2025 DFP already on disk, no fetch needed); (f) the statistic through fish.score
  (ledger rows E8-fwd-*, returns=total, the X2-fwd precedent), the confidence read (rho > 0, same sign each season,
  significant company-block p, near +0.2137), and the limits (small sample => INCONCLUSIVE likely, non-tradeable GAP,
  survivorship, no frozen artifact touched).
  Decision (protect the evidence): the forward is a frozen pre-registered read, signed before any 2026 join; the recipe is
  the frozen S4, not a re-derivation; it reads against the honest +0.2137, not the inflated headline, so a later forward run
  cannot be tuned to clear a softer bar. The forward's remaining work is blocked on a COTAHIST download (operator hard stop,
  hard constraint 5) and on time (the first 2026 season completes about 2027-01-15). T-022 moves to owner: operator, blocked
  until 2027-01-15, with the exact COTAHIST ask; the one-thesis slot frees (the T-005 precedent, where an operator-blocked
  forward freed the slot and a new thesis started). Did NOT start P-001 or any new thesis in the same run (the D-023
  one-step-per-run discipline; one-thesis rule).
  Verified (C-012/C-050): fishing/ledger.csv holds exactly 1 ,E8- row (E8-primary search, 2026-11-26) and 0 E8-fwd rows, so
  no 2026 join preceded the signature; the locked b2/px_acn_holdout.parquet mtime 2026-11-05 21:42:55 is UNCHANGED; the
  one-shot lock fishing/holdout_results_e8.csv is intact (spent, not re-run); fishing/SURVIVORS.sha256 matches the live
  SURVIVORS.md (0e1c6f6e); FY2024 and FY2025 DFP zips present on disk; the on-disk FORWARD-E8.md sha256 re-checks against the
  signature (shasum -c OK). No frozen PREREG / SURVIVORS entry / ledger row / holdout touched; no prior DECISIONS entry
  edited. Files: e8/FORWARD-E8.md, e8/FORWARD-E8.md.signature, research/TASKS.md (T-022), research/DECISIONS-LOG.md (D-097),
  ~/.local/state/quant-harness/THESIS-DRAIN.md. Next (owner: operator): the COTAHIST download, then re-run the forward
  through fish.score as each 2026 season's 12-month window completes.

- D-098 (agent, by delegation) P-001 new-thesis pick: E2 cash-flow accruals. The one-thesis slot is free (E8/T-022
  forward is frozen and parked on the operator, the T-005 precedent), so P-001 is the first ready agent task and this
  step picks one idea from the queue. Rule (AGENTS 10 + P-001): the idea with the clearest economic mechanism and the
  cheapest clean data, protect the evidence.
  Pick: E2 = (net income - cash from operations) / average total assets, the cash-flow-statement form of the accrual
  anomaly (Sloan 1996). Signal = -accruals (low-accrual firms earn higher forward returns), the same one-sided shape E8
  used for +coverage. Why E2 and not the alternatives: (a) mechanism is the most-replicated cross-sectional anomaly in
  the accounting literature; (b) data is a single on-disk source with no text matching and no operator download. E2 is
  NOT a re-run of E1 and NOT rule-7 tuning: E1 (FAIL) used the balance-sheet accrual measure, and Hribar and Collins
  (2002) show that measure is contaminated by non-operating events (M&A, divestitures) while the cash-flow form E2 uses
  is the recommended fix. E2 is a distinct signal with its own pre-registration, motivated before any result, not a
  tweak after seeing E1.
  Alternatives weighed and dropped: E6/E7 (investment anomaly) - strong mechanism but E7 needs free-text matching of
  DFC capex lines (C-068 risk) and E6 is narrow; E9 (net debt / EBITDA) - a leverage trait, the same non-tradeable
  between-company class as E8 (PASS, non-tradeable) and E10 (FAIL), lower expected value; I8/I9 (guidance / rating
  events) - need text classification of FR filings and are sparse; M6 (fund short book) - top-ranked but its data is NOT
  on disk (the explicit P-001 runner-up, deferred until mirrored). K1/J10 are contaminated (PGFN family used up). So E2
  wins on both axes of the rule.
  On-disk signal-side verification this run (C-012, no return joined): DFP at out/deep-research/raw/dfp holds
  dfp_cia_aberta_{2019..2026}.zip; the 2024 zip carries DRE, DFC_MI, DFC_MD and BPA members; NI = DRE 3.11 "Lucro ou
  Prejuizo Liquido Consolidado do Periodo", CFO = DFC_MI 6.01 "Caixa Liquido das Atividades Operacionais", total assets
  = BPA 1 "Ativo Total"; 444 consolidated companies carry all three legs in 2024 against the 217-root J9 universe
  (ample). Average total assets needs the prior-year balance, which the DFP store already serves from the ULTIMO and
  PENULTIMO columns of one filing (no extra file). The reusable panel machinery (e8/characterize_events.py load_store /
  panel / read / root / to_float), the J9 returns panel b1/px_acn.parquet (BOVA11) and the locked 2021-2022 holdout
  b2/px_acn_holdout.parquet are all present.
  Trait caveat carried into the design, not a blocker: accruals are a cross-sectional company trait, and this program
  has seen traits resolve to non-tradeable between-company ranks (LESSONS 10, 12, 15). The harness already requires the
  within-company split and the company-block null, which will diagnose that; the prereg will pin both.
  Protect the evidence: no signal joined a return this run (0 E2 rows in fishing/ledger.csv, 155 total, E8 control = 1),
  no PREREG-E2 signed, no fish.score called, the locked holdout untouched, no frozen artifact / ledger / prior DECISIONS
  entry edited. Added E2 as the new T-023 (one thesis in flight, the one-thesis rule). Did NOT sign the prereg or join in
  the same run as the pick (the D-023 one-step-per-run discipline). Files: research/TASKS.md (T-023, P-001),
  research/DECISIONS-LOG.md (D-098), ~/.local/state/quant-harness/THESIS-DRAIN.md. Next: write e2/characterize_events.py
  and e2/EVENT-SET.md (signal side only), then sign PREREG-E2 before any join.

- D-099 (agent, by delegation) DROP E2 / T-023 at the event-set gate. This reverses the D-098 pick on a
  code-grounded finding, before any data join. No prior DECISIONS entry edited (D-098 stands as the record of the
  pick and of the mistaken premise); this entry appends the correction.
  The finding (C-012 / C-039): the E8 analog verifies its inputs against the nearest prior test's code before any
  build. That read E1's own code, and D-098's distinctness premise is backwards. D-098 claimed "E1 (FAIL) used the
  balance-sheet accrual measure ... the cash-flow form E2 uses is the recommended fix". But E1 ALREADY used the
  Hribar-Collins CASH-FLOW accrual: `e1/characterize_events.py:13-14` "Primary measure = Hribar-Collins total
  accruals from the cash-flow statement: accruals = (net income ni_ttm [DRE 3.11] - operating cash flow cfo_ttm
  [DFC 6.01]) / average total assets"; `e1/build_e1.py:9,145-146` `acc_avg = (ni_ttm - cfo_ttm) / ((assets_b1 +
  assets_b0)/2); signal = -acc_avg`. And `e1/characterize_events.py:16-18` records that the balance-sheet delta
  measure "the on-disk panel cannot compute anyway (no working-capital line items)". So the balance-sheet accrual was
  never computed and is not computable here; E1 is the cash-flow accrual that D-098 called the fix.
  Therefore E2 as specified equals E1 re-measured, differing only in the accounting period of the three legs (annual
  DFP single period instead of E1's ITR trailing-twelve-month figures) plus a direct-method CFO fallback (~16
  consolidated filers). Same construct, same sign (signal = -accruals), same avg-total-assets scaler (BPA 1), same
  217-root J9 universe, same J9 rebalance dates 2023-2025, same returns panel.
  E1 is a settled FAIL on this sample (e1/RESULTS-E1.md, results_e1.json): rho -0.1081 (the anomaly needs rho > 0),
  company-block p 0.987, WRONG sign, audit-confirmed round 1 (correctness / stats / blind all ZERO, reproduced bit
  for bit); the within split (rho_within -0.0412) and the circular-shift placebo (max |rho| 0.1216) agree there is no
  effect in the hypothesized direction. "The accruals anomaly (Sloan 1996; Hribar-Collins 2002) does not reproduce in
  this Brazilian small/mid-cap sample 2023-2025".
  Rule: AGENTS rule 7 / hard constraint 6 — re-measuring the same signal (annual vs TTM) on the same universe and the
  same 2023-2025 search window, after an audit-confirmed FAIL with the wrong sign, is tuning a failed test on the same
  data. A TTM-vs-annual robustness read belongs inside E1's pre-registered report-only sensitivities (E1 already
  carried an assets_b1-only scaler variant), not in a fresh pre-registration that mints a ledger row and becomes
  eligible for the one-shot holdout.
  Decision (AGENTS rule 10, protect the evidence): DROP E2 / T-023 at the gate. Do NOT reframe it into another accrual
  variant (e.g. percent-accruals) in this step — that is a new-thesis pick that must go through the P-001 discipline in
  a later run, and it is still the same accrual family on the same data after a FAIL. Freed the one-thesis slot. The
  next run picks ONE idea from P-001 whose mechanism E1 / E5 / E8 / E10 did not already test (not a cross-sectional
  accrual or leverage ratio).
  Protect the evidence this run: no panel built, no signal joined a return (0 E2 rows in fishing/ledger.csv, verified),
  no PREREG-E2 signed, no fish.score called, the locked b2/px_acn_holdout.parquet untouched, no frozen PREREG /
  SURVIVORS entry / ledger row / prior DECISIONS entry edited. Files: nowcast-spike/e2/DROP-NOTE.md (new),
  research/TASKS.md (T-023 -> dropped, P-001 updated), research/DECISIONS-LOG.md (D-099),
  ~/.local/state/quant-harness/THESIS-DRAIN.md.

- D-100 (agent, by delegation) PICK B1b (within-company insider-buying flow) as the next thesis, T-024. The one-thesis
  slot was free (E2 dropped at the gate, D-099). P-001's rule: when no scored agent task is ready, pick ONE idea with
  the clearest economic mechanism and the cheapest clean data, verify its inputs against the nearest prior test's code
  (D-099), and gate it before any join. This entry records the pick; no data was joined and no pre-registration was
  signed in this step.
  The pick (the two P-001 criteria). Clearest mechanism: insider buying predicting the stock is one of the most
  documented signals in finance, and the WITHIN-company form is a dated timing/flow signal, not a persistent level, so
  by construction it sidesteps the between-company trait confound that the whole arc keeps hitting (B1, B2, J9, X1, E1,
  E5, E10 all failed as cross-sectional levels; E8 passed but is a non-tradeable rank, LESSON 10). This is the exact
  LESSON 12/15 test. Cheapest clean data: the insider event panel is already built, parsed and PDF-cross-checked on disk
  (b1/events_b1.csv, 2,780 company-month rows), the price + BOVA11 panel is on disk (b1/px_acn.parquet), and fish.score
  is on disk; no operator download.
  Distinctness verified at the code/ledger level (D-099, C-050), not from catalog prose. Read B1's own RESULTS and the
  search ledger. B1's RESULTS-B1.md states verbatim: "Any within-company version (demeaned by company, or 'first net buy
  after n months of selling') is a new pre-registration with its own multiple-testing count, not a rescue of this one."
  The 10 B1 ledger rows (fishing/ledger.csv lines 55-64) are all POOLED NPR variants (primary, 5d, 63d, controller,
  board+officers, netvol/adv, buy-only, sell-only, no-spike, late); none demeans by company or uses a reversal/streak
  event. The only "within/demean" ledger hits are J9-within-demeaned (the PGFN signal) and I10 (a "within-company FR
  count" note), both other tests. So B1b's signal has never been joined with a return, and it is a clean fresh
  pre-registration candidate (rule 1 / hard constraint 2). This is NOT a rescue of B1 (which is a settled FAIL and stays
  recorded unchanged): B1 tested the between-company level; B1b tests the within-company flow, an orthogonal claim the
  program's own LESSONS 12/15 name as the correct separate test.
  Rejected alternatives. M6 (fund short book) is the standing best NEW mechanism and is clean, but its CVM FI-CDA data is
  NOT on disk anywhere under keranos (a 96+ monthly-file fetch with the catalog's hardest dating problem), so it fails
  cheapest-clean-data and is a poor fit for the unattended one-step worker; it stays the top runner-up until its data is
  mirrored. I2 (covenant-waiver AGD subset of I1) risks sparsity over the J9 universe (the E13/E14/I6 floor DROP). E6/E7/
  E9 are more cross-sectional forensic ratios, the 0-for-N trait shape. D3/E13/I6/I7 are done or dropped.
  Decision (AGENTS rule 10, protect the evidence): pick B1b, open T-024, fill the one-thesis slot, and STOP at the pick +
  input-verification step (the D-023 one-step-per-run discipline, the T-022 precedent: pick is its own run, the event-set
  gate is the next). The next run writes b1b/characterize_events.py + EVENT-SET.md (signal side only, no join) and
  decides PROCEED or DROP at the >=50-event floor and the degenerate-null check.
  Protect the evidence this run: no panel built, no signal joined a return (0 within-company insider rows in
  fishing/ledger.csv, verified C-050), no PREREG signed, no fish.score called, the locked b2/px_acn_holdout.parquet
  untouched, no frozen PREREG / SURVIVORS entry / ledger row / prior DECISIONS entry edited. Files: research/TASKS.md
  (T-024 added, P-001 slot filled), research/DECISIONS-LOG.md (D-100), ~/.local/state/quant-harness/THESIS-DRAIN.md.

- D-101 (agent, by delegation) PROCEED B1b at the event-set gate (T-024, step 1). Wrote
  nowcast-spike/b1b/characterize_events.py and EVENT-SET.md (output event_set.json), signal side only: read only
  b1/events_b1.csv, joined NO return, opened NO price file, called NO fish.score, signed NO pre-registration.
  What the characterization found. The B1 insider panel is 2,780 forms over 223 roots, delivery dates 2023-2025,
  strongly net-selling (npr median −0.80), so a reversal to buying is the minority, economically meaningful state.
  REVERSAL event (npr > 0 after a run of k observed net-sell forms, the I1/I12 treatment-and-control timing shape):
  k = 1 gives 315 events over 141 companies (by year 73/145/97); k = 2 gives 184/112; k = 3 gives 122/87. The
  ≥50-event floor clears 6.3× at k = 1 and 2.4× even at the strict k = 3, with room for the ~8% B1 liquidity haircut
  (deferred to BUILD, it reads prices). (root, delivery-date) key collisions are ZERO at every k (LESSON 13 safe).
  Degenerate-null / power check (the E13/I6 gate): every treatment company ALSO carries control months (treat+control
  141/112/87, treat-only 0), so the treatment-and-control company-block null is fully powered — the opposite of the
  sparse DROP cases. Concentration is the LOWEST of the program (top-5 11.1% at k = 1 vs I1's 42%, I12's 16%). The
  trait-vs-flow separation holds: the full-sample between/within variance decomposition of npr is between 0.39 /
  WITHIN 0.61, so a MAJORITY of NPR variance is within-company (the E1 structural check, 0.47) — the signal is a
  genuine within-company flow, not pre-doomed to the between-company reading that made B1 FAIL. Within-company lag-1
  autocorrelation is 0.127 (low, unlike the 0.6 of LESSON 3 / the 0.77 of E1), so the near-duplicate-date hazard is
  small.
  Decision (AGENTS rule 10, protect the evidence): PROCEED. Every gate criterion clears with margin — the floor, the
  power / non-degenerate null, the trait-vs-flow separation (the powered estimator and the trap-defense estimator
  coincide, the I12 PROCEED logic), the low concentration. Dropping would waste an abundantly-powered within-company
  timing test that the program's own LESSONS 12/15 name as the correct separate read of the B1 FAIL. One data quirk
  (PETZ3 2024-09 npr 1.196 from a negative sell value) is inert for the reversal form and is carried to the PREREG as
  a clip/refiled pin. STOP at the event-set gate (the D-023 one-step-per-run discipline, the E14/I1/I12 precedent: the
  event-set gate is its own run, signing the PREREG is the next). The next run writes and SIGNS
  PREREG-B1b-within-company-insider-flow.md before any join of the signal with a return, pinning ONE run-length k and
  ONE signal form as primary (reversal treatment-and-control panel vs continuous trailing-demean NPR), the rest
  report-only to hold the B1-note multiple-testing count.
  Infra note (this run): the workstation root volume was full (ENOSPC on every tool write at the start of the run). I
  freed it by removing only regenerable package DOWNLOAD caches (~/.cache/uv, ~/.cache/pip, ~/Library/Caches/pip) — no
  research evidence, no frozen artifact, no keranos data, nothing under the research tree was touched; those caches
  rebuild on next use. About 10 GiB freed, enough to proceed. This is infra repair, not a research decision.
  Protect the evidence this run (verified C-012/C-050): 0 B1b / within-company insider rows in fishing/ledger.csv
  (155 total, unchanged), the locked b2/px_acn_holdout.parquet mtime unchanged (2026-11-05), b1/px_acn.parquet never
  opened, no fish.score called, no PREREG signed, no frozen PREREG / SURVIVORS entry / ledger row / prior DECISIONS
  entry edited. Files: nowcast-spike/b1b/characterize_events.py (new), nowcast-spike/b1b/EVENT-SET.md (new),
  nowcast-spike/b1b/event_set.json (new), research/TASKS.md (T-024 progress + next), research/DECISIONS-LOG.md (D-101),
  ~/.local/state/quant-harness/THESIS-DRAIN.md.

## 2026-11-27 (cont.)

- D-102 (agent, by delegation) SIGN the B1b pre-registration (T-024, step 2). Wrote and froze
  nowcast-spike/PREREG-B1b-within-company-insider-flow.md (sha256
  2e2c17a233ad890dd47d470197a69a194c32ff9e04917ac1897652ad8109c07d), stored the exact bytes behind the hash in
  nowcast-spike/prereg_snapshots/2e2c...c07d.md (LESSON 19), and wrote the signature file
  PREREG-B1b-within-company-insider-flow.md.signature (signed_at_utc 2026-11-27T09:12:30Z). Signed before any join of
  the signal with a return.
  The two design choices pinned at this step, by the rule "protect the evidence" (the event-set gate D-101 left the
  signal-form and run-length picks to the prereg): (1) the PRIMARY signal form is the REVERSAL event (Form A), a
  within-company treatment-and-control monthly panel, the I1 / I12 estimator verbatim — treatment is a reversal to net
  buying (npr > 0 after a prior net-sell form), control is the company's own non-reversal insider-form months; the
  continuous trailing-demean net-purchase ratio (Form B) stays report-only. (2) the PRIMARY run length is k = 1, the most
  powered (315 events / 141 companies, floor cleared 6.3x) and the literal "first net buy after a run of selling"; k = 2
  and k = 3 are report-only, the run-length robustness gradient. One survivor-eligible primary (B1b-primary,
  price-only, one-sided positive, company-block null via fish.score), FM report-only (sparse monthly cross-sections, the
  J9 / X1 / E14 / I1 / I12 precedent). PASS bar: company-block p < 0.01, rho > 0, same sign 2023/2024/2025, holds without
  the top company, >= 50 kept treatment-months. Multiplicity: the ledger holds 154 logged tries before this test (155
  lines, one header), one primary added.
  The signal-side facts verified first (C-012): the fish.score / block_p / block_p_stratified API (fishing/fish.py) and
  the b1 liquidity constants (b1/score_b1.py: MIN_PRESENCE 0.80, MIN_VOL 200k, LOOKBACK 21, SPIKE 0.15), reused through
  the prereg, not re-invented.
  Disclosed limit pinned in the prereg (not silently resolved): the control confound. The control set includes net-sell
  months, so if insider selling carries its own negative drift the primary partly reads "buying beats selling within the
  same company" rather than "the reversal specifically predicts". The within-company null is valid for the pinned claim
  (the reversal timing predicts the return vs the company's own baseline trading month), the confound biases toward a
  larger effect (so a FAIL is conservative), and a report-only net-buy control probe (reversal-months vs the company's
  own other net-buy months) separates the reversal information from the plain net-buying level for the reader. Also
  pinned: the npr == 0 tie rule (balanced form counts as not-buying), the PETZ3 2024-09 out-of-range clip (inert for the
  reversal, clipped for the continuous demean), the version-1 point-in-time npr (not the refiled npr_final; a refiled
  sensitivity is report-only), and the B1 version-1 source gap inherited, not changed (rule 7).
  Protect the evidence this run (verified C-012/C-050 at signing time): 0 B1b rows in fishing/ledger.csv (155 total,
  unchanged), the locked b2/px_acn_holdout.parquet mtime unchanged (2026-11-05), no fish.score called, no return joined,
  no price file opened for a join, the snapshot byte-for-byte identical to the signed file (both sha256
  2e2c...c07d), no frozen PREREG / SURVIVORS entry / ledger row / prior DECISIONS entry edited. STOP at the signature
  (the D-023 one-step-per-run discipline, the E14 / I1 / I12 precedent: signing the PREREG is its own run, writing
  BUILD-B1b is the next). The next run writes and dates nowcast-spike/b1b/BUILD-B1b.md (the construction doc, before any
  join, LESSON 21), then builds the panel, then scores once. Files: nowcast-spike/PREREG-B1b-within-company-insider-flow.md
  (new, frozen), nowcast-spike/PREREG-B1b-within-company-insider-flow.md.signature (new),
  nowcast-spike/prereg_snapshots/2e2c...c07d.md (new snapshot), research/TASKS.md (T-024 progress + next),
  research/DECISIONS-LOG.md (D-102), ~/.local/state/quant-harness/THESIS-DRAIN.md.

- D-103 (agent, by delegation) DATE the B1b construction doc (T-024, step 3), before any code and before any join of the
  signal with a return (LESSON 21, rule 7). Wrote nowcast-spike/b1b/BUILD-B1b.md, the i1/BUILD-I1.md, i12/BUILD-I12.md,
  e14/BUILD-E14.md, x1/BUILD-X1.md and j9/DECISIONS.md analog. It fills the construction below the frozen PREREG-B1b
  (sha256 2e2c...c07d, re-verified intact this run): the reuse map (b1/score_b1.py Prices/window_return/adv/in_universe/
  start_idx and the b1 constants SPIKE 0.15 / MIN_PRESENCE 0.80 / MIN_VOL 200k / LOOKBACK 21, reused not re-invented,
  C-006); the panel source (the already-built b1/events_b1.csv form-months, no VLMO re-parse, stored ticker reused);
  the 141 reversal-root universe fixed before the return filters; the ordered-sequence k = 1 prior-run lookup; the
  npr > 0 / npr <= 0 tie rule; the positive 1/0 signal encoding (NOT I1's negation, because the reversal is bullish, so
  rho > 0 already supports); the entry at the open of the first trading day after entrega for BOTH treatment and control
  (removes the I12 within-month entry-day asymmetry); the fixed filter order with named counters; the end-of-calendar
  truncation (prices end 2025-12-30); and the build-then-score split (D-023).
  One construction detail resolved by the rule "protect the evidence", dated now before any join, not after a result:
  the frozen null period key is the reference month ref, and fish.score raises on any period before 2023-01 (its
  holdout-leak guard). Exactly ONE of the 2,780 forms carries a pre-2023 reference month (2022-03, delivered 2023-05-22,
  a CONTROL), so BUILD-B1b drops it with the named counter "reference month before the 2023-01 search window". It trades
  on 2023 prices, its 2022-03 period has no same-month peer to permute, and it is a control, so 0 treatments and the
  50-floor and the verdict are untouched. This is a mechanical consequence of two frozen choices meeting, written down
  before the join, not a post-result filter (contrast LESSON 21).
  Also pinned in BUILD: the liquidity re-check is defensive (every events_b1.csv row already passed b1 in_universe, so
  expect ~0 further drops), so the material haircut from the 315 raw k = 1 treatments is the spike guard plus the
  December-2025 end-of-calendar truncation, NOT the ~8% liquidity estimate the event-set note carried; the kept
  treatment count is confirmed at the build step, not assumed. Exactly one new ledger row (B1b-primary through
  fish.score); the report-only breakdowns (k = 2 / k = 3 panels, the continuous demean Form B, the npr_final sensitivity,
  the event study + 120-day placebo, the within-company split, the net-buy control probe, the 63-day horizon, the
  large-cap drop) are computed with the pure fish functions and written only to b1b/RESULTS-B1b.md, so the PREREG
  multiplicity count (one survivor-eligible primary added) stays honest.
  Protect the evidence this run (verified C-012/C-050): 0 B1b rows in fishing/ledger.csv (155 lines total, unchanged),
  the locked b2/px_acn_holdout.parquet mtime unchanged (2026-11-05 21:42), no fish.score called, no signal joined with a
  return, the PREREG sha256 and snapshot byte-for-byte intact, no frozen PREREG / SURVIVORS entry / ledger row / prior
  DECISIONS entry edited. The on-disk facts the doc cites were verified first (C-012): events_b1.csv 2,780 rows / 223
  roots / 0 roots with >1 CNPJ / 0 (root,ref) collisions; 315 k = 1 treatments (0 pre-2023 ref) + 2,048 controls over
  141 roots, 0 panel key collisions; px_acn.parquet 2023-01-02..2025-12-30 (749 days), BOVA11 749 rows. STOP after
  dating the doc (the D-023 one-step-per-run discipline; the next run builds and verifies the panel, the run after scores
  once). Files: nowcast-spike/b1b/BUILD-B1b.md (new), research/TASKS.md (T-024 progress + next), research/DECISIONS-LOG.md
  (D-103), ~/.local/state/quant-harness/THESIS-DRAIN.md.

- D-104 (agent, by delegation) BUILD and VERIFY the B1b treatment-and-control panel (T-024, step 4), then STOP before
  scoring (the D-023 build-then-score split). Wrote nowcast-spike/b1b/build_b1b.py (BUILD-B1b sections B, C, D) and ran
  it: it joined the signal with the 21-day abnormal return but called NO fish.score and read NO holdout. Reused (C-006)
  b1/score_b1.py Prices/window_return/adv/in_universe/start_idx and the b1 constants (SPIKE 0.15 / MIN_PRESENCE 0.80 /
  MIN_VOL 200k / LOOKBACK 21), plus b1b/characterize_events.py root/company_sequences/reversal_events/load_forms/in_window
  (the frozen reversal rule), imported not re-invented.
  Reconciliation against event_set.json all pass (C-012): 315 k = 1 treatments, 141 reversal roots, 2,048 controls, so
  the raw panel is 2,363 rows. The three zero-expected counters are all zero (no "no trading day after delivery", no
  "ticker absent from the price panel", no "liquidity filter" drop), which confirms every events_b1.csv row already
  passed the b1 entry and liquidity rules. Return drops: 104 on a >15% spike or a missing price, 70 on the December-2025
  end-of-calendar truncation (prices end 2025-12-30), and 1 the single pre-2023 reference-month control (GFSA3, ref
  2022-03, delivered 2023-05-22) that BUILD-B1b item 13 predicted. Kept panel = 2,188 rows = 292 kept treatments +
  1,896 kept controls. The 50 kept-treatment floor clears 5.8x (292). (root, ref) is unique over the kept rows (0
  collisions), so fish.block_p will not raise (LESSON 13). Hand-checks end to end: the treatment PRNR3 ref 2023-02
  enters 2023-03-08, the open of the first trading day after entrega 2023-03-07 (the D+1 rule), abnormal -0.0398; a
  control of the same root (ref 2023-01) enters 2023-02-09, abnormal +0.0158; the dropped 2022-03 GFSA3 control carries
  the exact named drop reason.
  Protect the evidence (verified C-012/C-050): 0 B1b rows in fishing/ledger.csv (155 lines, unchanged), the locked
  b2/px_acn_holdout.parquet mtime unchanged (2026-11-05 21:42), no fish.score called, no signal promoted to a survivor,
  the frozen PREREG-B1b sha256 (2e2c...c07d) and snapshot intact, no frozen PREREG / SURVIVORS entry / ledger row /
  prior DECISIONS entry edited. STOP after the build (the D-023 one-step-per-run discipline: the score is a one-shot
  irreversible ledger write and runs in a fresh context after the panel is verified). The next run writes
  b1b/score_b1b.py and calls fish.score once for B1b-primary, then the mandatory fresh-context audit (AGENTS rule 6).
  Files: nowcast-spike/b1b/build_b1b.py (new), nowcast-spike/b1b/events_b1b.csv (new),
  nowcast-spike/b1b/build_b1b_counts.json (new), research/TASKS.md (T-024 progress + next), research/DECISIONS-LOG.md
  (D-104), ~/.local/state/quant-harness/THESIS-DRAIN.md.

- D-105 (agent, by delegation) SCORE B1b-primary once (T-024, step 5), apply the frozen PREREG verdict, and record a
  FAIL. Wrote nowcast-spike/b1b/score_b1b.py and ran it once. It read the kept panel from b1b/events_b1b.csv (the 2,188
  rows with drop_reason empty), built rows = [(root, ref, signal, abnormal)], and called fish.score(name="B1b-primary",
  family="B1b", returns="price-only") exactly once (one new ledger row, program try 155). The option that protects the
  evidence: the one irreversible ledger write runs LAST, after the pure-function preview, the build cross-check and
  every report-only breakdown succeed, so a bug could never force a second row. The script records the preview-equals-
  logged check as a boolean instead of an assert, so no post-write crash can strand the row.
  VERDICT FAIL (BUILD-B1b item 22), pending the mandatory fresh-context audit. The pre-registered primary reads near
  zero: rho -0.0042 (not > 0), company-block p 0.5692 (not < 0.01), stratified p 1.0, by-year signs not in agreement,
  rho without the top company 0.0006, FM p 0.6078 (report-only). 292 kept treatment-months clear the 50-floor 5.8x, so
  FAIL fires on rho <= 0.02 and p >= 0.05. Every report-only cut agrees it is near zero: k=2 rho -0.033, k=3 rho -0.024,
  63-day rho +0.009 (p 0.32), large-cap drop rho -0.009, net-buy control probe rho -0.047 (no reversal-specific info
  above plain net buying). The continuous demean (Form B) is the only positive read (rho +0.036) but p 0.28, report-only,
  never survivor-eligible (LESSON 21). The event-study mean abnormal is -0.0075, but the 120-day placebo matches it
  (-0.0110), so the slight negative tilt is a baseline property of these small and mid names, not an event drift
  (LESSONS 4, 15). This closes the within-company escape that B1's RESULTS named: the B-arc now has a FAIL on the pooled
  level (B1), the federal-debt level (B2) and the within-company reversal flow (B1b). The build cross-check reproduced
  the frozen events_b1b.csv bit for bit (2,188 kept rows, identical keys, max abnormal diff 0.0).
  Protect the evidence (verified C-012/C-050): exactly ONE B1b row in fishing/ledger.csv (156 lines now, was 155), the
  locked b2/px_acn_holdout.parquet mtime unchanged (2026-11-05 21:42) and never read, no survivor minted (a FAIL mints
  none), the frozen PREREG-B1b sha256 (2e2c...c07d) and snapshot intact, no frozen PREREG / SURVIVORS entry / prior
  ledger row / prior DECISIONS entry edited. The research/INDEX.md B1b row is deferred to the audit run (the E14/X2
  precedent: a result enters INDEX only after the mandatory audit, AGENTS rule 6 / LESSON 8).
  Files: nowcast-spike/b1b/score_b1b.py (new), nowcast-spike/b1b/results_b1b.json (new),
  nowcast-spike/b1b/RESULTS-B1b.md (new), fishing/ledger.csv (one B1b-primary row appended), research/TASKS.md (T-024
  progress + next), research/DECISIONS-LOG.md (D-105), ~/.local/state/quant-harness/THESIS-DRAIN.md.

- D-106 (agent, by delegation) RUN and CLOSE at round 1 the mandatory fresh-context audit of the B1b scored FAIL
  (T-024, step 6, AGENTS rule 6), fold it into RESULTS and INDEX, and keep the holdout locked.
  The option that protects the evidence. Four fresh-context auditors ran on the canonical axes read verbatim
  (correctness from audit-convergence; look-ahead, stats-validity, blind-replication from quant-harness/axes/) plus a
  false-positive evaluator, each barred from the locked holdout and from any pre-2023 month. Audited files pinned by
  sha256 in nowcast-spike/audit-b1b/r1/SHAS.txt; threat model in audit-b1b/r1/THREAT-MODEL.md. Recorded `audit-ledger
  record keranos-b1b-insider-flow 1 --real 3 --latent 0 --fp 0 --budget 3` (rounds=1 budget=3 clean_streak=0
  state=CONTINUE).
  The FAIL is audit-confirmed. Verdict-affecting findings ZERO: correctness, look-ahead, stats and blind each
  reproduced the FAIL bit for bit (independent rho -0.0042, company-block p 0.5692; 0 ordering inversions and entry
  strictly after Data_Entrega; the null is well-centred at obs -0.14 sd and 0 of 141 leave-one-company removals cross
  the 0.02 bar; the blind rebuild from the PREREG reproduces the panel and the result to the digit, max abnormal diff
  5e-7). The false-positive evaluator returned REAL=3 LATENT=0 PLAUSIBLE=0 FALSE-POSITIVE=0, all three
  documentation-class and none verdict-affecting: (1) the frozen PREREG "Universe" line (line 75) calls the reused
  B1/B2 filter "financial firms out" but that filter is liquidity-only, so the panel holds large-cap financials
  (ITUB4/BBAS3/BBDC4/ITSA4); the large-cap drop F32 already bounds it (rho stays -0.0092) and the PREREG is frozen, so
  it is NOT edited; (2) the stratified null fish.block_p_stratified returned 1.0 by construction, because every one of
  the 141 roots has a unique set of reference months (CVM VLMO forms file irregularly), so every stratum is a singleton
  and all 2,000 draws reproduce the observed statistic — this contradicts the frozen PREREG/BUILD "near-balanced panel
  ... the two nulls almost agree" claim and voids the documented near-bar tie-breaker for this irregular-filing panel
  shape (harmless here: the FAIL rests on the primary block_p 0.5692 and rho -0.0042); (3) this write-up listed the
  63-day cut "at or below zero" but F31 reads a negligible +0.0093. Findings 1 and 2 are recorded in RESULTS-B1b.md as a
  dated audit note, NOT back-written into the frozen spec (hard constraint 2); finding 3 is fixed in RESULTS prose.
  Close at round 1: the verdict is already FAIL / no survivor, the three findings are documentation-only and change no
  number, and two consecutive clean rounds are unreachable within budget 3 for a frozen FAIL (the E14 D-025 / X2 D-003
  precedent). A budget extension past round 1 is the operator's call (C-097). A candidate future harness change (not a
  patch to this frozen run): a lesson beside LESSON 14 that a company-block stratified null collapses to p=1.0 when every
  company has a unique period-set, plus a guard in fish.block_p_stratified that flags all-singleton strata.
  Protect the evidence (verified C-012/C-050): the locked b2/px_acn_holdout.parquet mtime unchanged (2026-11-05 21:42)
  and never read, fishing/ledger.csv still 156 lines (the audit mints no row), the frozen PREREG-B1b sha256
  (2e2c...c07d) and snapshot intact, no frozen PREREG / SURVIVORS entry / ledger row / prior DECISIONS entry edited.
  Files: nowcast-spike/audit-b1b/r1/ (SHAS.txt, THREAT-MODEL.md, correctness/FINDINGS.md, lookahead/FINDINGS.md,
  stats/FINDINGS.md, blind/FINDINGS.md, fp/EVAL.md + the per-axis recompute scripts), nowcast-spike/b1b/RESULTS-B1b.md
  (audit fold + the F2 and stratified-row corrections), quant-harness/research/INDEX.md (B1b row),
  research/TASKS.md (T-024 done + next), research/DECISIONS-LOG.md (D-106),
  ~/.local/state/quant-harness/THESIS-DRAIN.md.

- D-107 (agent, by delegation) PICK the next thesis from the P-001 idea queue, now that the one-thesis slot is free
  (T-024 B1b closed 2026-11-28, D-106), and register it as T-025. No other agent task is ready: T-005 and T-022 wait on
  the operator, T-008 and T-009 are blocked until 2027-01-15. So P-001 is the ready task, and its next step is to pick
  one idea, add it as a new T-NNN, and verify its inputs on disk before any join.
  Pick: E7 - the investment anomaly (catalog "Capex / depreciation", family E). The signal is the rate of fixed-asset
  investment. A firm that invests far above its asset base earns a lower forward return (the investment factor: Titman,
  Wei and Xie 2004; Cooper, Gulen and Schill 2008; the Fama-French CMA factor).
  Why this idea, by the rule "clearest economic mechanism and cheapest clean data, best protects the evidence":
  1. New factor family. The program has probed accruals (E1, E5, both FAIL), coverage (E8, PASS but a between-company
     trait), debt maturity (E10, FAIL) and insider flow (B1, B1b, FAIL). The investment factor is distinct from all of
     them, so a result adds new evidence whichever way it lands.
  2. Dense, so no I6 density trap. Every firm reports the asset lines every year, so the signal fills the whole J9 grid
     (E8 and E10 each scored about 1,600 rows). A rare event (I5, I8, I9) would repeat the I6 drop (21 cells, below the
     50-event floor in the 217-root priced universe).
  3. Cheapest clean data, on disk. The three account lines live in the annual DFP base the E8 and E10 pipelines already
     read: Ativo Total (code 1), Imobilizado (1.02.03), Intangivel (1.02.04) in dfp_cia_aberta_BPA_{con,ind}_{year}.csv
     inside deep-research/raw/dfp/dfp_cia_aberta_{year}.zip. Verified this run (C-012): the 2024 consolidated file holds
     938 Ativo Total, 904 Imobilizado and 904 Intangivel rows. The bank and insurer layout reuses the 1.02.03/1.02.04
     codes for financial assets (20 and 14 rows); the E10 layout guard already drops that layout.
  Measure (design intent, pinned exactly in the PREREG next step, not now): net fixed-asset investment = the
  year-over-year change in (Imobilizado 1.02.03 + Intangivel 1.02.04) over lagged Ativo Total (code 1), on the annual
  DFP base, dated at DT_RECEB, scored against the J9 12-month total excess return. Primary sign: high investment, lower
  return. The catalog capex-over-depreciation measure stays a report-only companion, because capex needs a text match on
  the DFC lines (the C-068/C-069 keyword-match hazard), so it does not belong in the clean primary.
  Honest tradeoffs on record (C-018):
  (a) E7 runs on the same annual J9 grid as the characterized E-family, so a PASS would most likely be a between-company
     rank like E8, which LESSON 10 found non-tradeable for a long-only operator who cannot short the expensive end.
     Counter: an "avoid the high-investment names" rank is still actionable as an avoid-filter and feeds the dossier
     work, and a FAIL or a within-company timing read each add new evidence.
  (b) Distinctness from E1 is the one real risk and is the mandatory check for the next step (D-099). E1 is Sloan
     balance-sheet accruals, whose non-current-accrual term can include the change in fixed assets. Read e1/build_e1.py
     against the E7 measure before the event set is built. If E1 already absorbs the change in PP&E and intangibles so
     that E7 re-measures it, DROP E7 at the event-set gate (the I6 / E2 precedent), never score a re-measurement
     (rule 7). E5 (current-asset growth vs sales) and E8/E10 (coverage, maturity) are clearly different constructs.
  Protect the evidence (verified C-012/C-050): no join of any E7 signal with a return, no fish.score call, no PREREG
  signed. E7 is untouched before this pick, no e7/ dir, no PREREG-E7, no E7 ledger row (the one "e7" substring in
  fishing/ledger.csv is inside the E5-primary row timestamp, line 151). fishing/ledger.csv stays 156 lines. The locked
  b2/px_acn_holdout.parquet mtime is unchanged (2026-11-05 21:42) and was not read. No frozen PREREG / SURVIVORS entry /
  ledger row / prior DECISIONS entry edited.
  Files: research/TASKS.md (new T-025 + P-001 in-flight update), research/DECISIONS-LOG.md (D-107),
  ~/.local/state/quant-harness/THESIS-DRAIN.md.

- D-108 (agent, by delegation) PASS the mandatory distinctness check against E1 and PROCEED E7 at the event-set gate
  (T-025, step 1). This is the delegated call that best protects the evidence: the distinctness gate (D-099) clears,
  the test is dense and well-powered with the correct null, and dropping would leave a mechanically distinct hypothesis
  untested. No prereg was signed, no return joined, no fish.score ran, the holdout was not read (the next step, a
  separate run, signs the PREREG before any join).
  Distinctness (D-099), the one real risk D-107 flagged: PASS, and cleaner than D-107 assumed. D-107 described E1 as
  "Sloan balance-sheet accruals whose non-current-accrual term can include the change in fixed assets". The implemented
  E1 is NOT the balance-sheet Sloan form. Read from e1/build_e1.py:145 and e1/BUILD-E1.md §B item 8 (line 17-18: "the
  scored measure is the cash-flow (E2) accruals form, the Hribar-Collins preferred primary"), E1 scores
  acc_avg = (ni_ttm − cfo_ttm) / avg_assets, signal = −acc_avg. Its inputs are ni_ttm (DRE 3.11), cfo_ttm (DFC 6.01),
  assets_b1, assets_b0. The numerator NEVER reads Imobilizado (1.02.03) or Intangível (1.02.04). (The intang_b1/b0
  columns in x1/fundamentals.csv feed only the point-in-time has_102 flag, not the score.) The cash-flow operating
  accrual excludes investing cash flows (capex sits in the investing section, not CFO), so the overlap D-107 feared (a
  balance-sheet non-current-accrual term) does not even arise; the only shared channel is depreciation/amortization, a
  partial indirect one. The data confirms it: E7 invest vs E1 acc_avg is Pearson 0.106, Spearman 0.065 (n 1,825) —
  near-orthogonal; also distinct from E5 (Spearman 0.038) and E10 (−0.171). E2 was dropped at this gate for BEING the
  E1 accrual re-measured (D-099); E7 is the Fama-French CMA investment factor off a different balance-sheet line, so it
  is not a re-measurement. Verified C-012 (grep of e1/build_e1.py + e1/BUILD-E1.md for imobiliz/intang/capex/fixed-asset:
  no fixed-asset line in the accrual numerator) and C-050 (the near-zero correlation is computed over 1,825 real paired
  cells, not an empty join).
  Event-set facts the PREREG must pin (full in e7/EVENT-SET.md): dense panel 1,862 of 1,879 J9 events, 216 companies,
  177-199 per date, floor-50 cleared 3.5x, unique (lr, e) key (LESSON 13 safe). LESSON 16 does NOT bite: year t and t-1
  both come from the same annual filing (ÚLTIMO vs PENÚLTIMO), the E10-delta precedent, and the same-filing comparative
  is more point-in-time faithful than a separate prior filing; a first-year filer with no prior comparative drops
  cleanly (root 02421421, 3 events, ativo_tm1 = 0). Layout guard mandatory (a bank relabels 1.02.03/1.02.04 as financial
  assets — confirmed on disk for Banco do Brasil, root 00000000, the LESSON 18 sentinel — 0 J9 drops). A winsorize is
  mandatory: the rate is positive-skewed with a real right tail (p99 0.69, max 2.27, 35 rows |invest| > 0.5), all real
  acquisition events, 0 tiny-denominator rows (smallest lagged base ~R$ 58 mi). Within-company 45% between (a genuine
  time-varying flow, less trait-like than E10's 78% level; lag-1 0.84 is mostly the 77.7% same-annual-base reuse, the
  LESSON 3 near-duplicate-date structure). Capex/depreciation stays report-only (C-068/C-069 text-match risk);
  total-asset growth is a report-only diagnostic (Spearman 0.636 vs invest). Prior of a PASS is modest (6 prior
  cross-sectional traits found no tradeable rank in this universe, ~3 annual cycles), INCONCLUSIVE or FAIL plausible,
  but the test yields a crisp honest verdict either way and risks nothing on the one-shot holdout.
  Hand-reconcile (C-012): root 91333666, 2024-05-16, con, base_ref 2023-12-31: invest = ((11,509,000 + 3,965,000) −
  (10,483,000 + 3,949,000)) / 58,155,000 = 0.0179, matching event_set.json bit for bit.
  Protect the evidence (verified C-012/C-050): 0 E7 rows in fishing/ledger.csv (the one "e7" substring is inside the
  E5-primary PREREG hash c48e7f25), the locked b2/px_acn_holdout.parquet mtime is unchanged (2026-11-05 21:42) and was
  not read, e7/ holds only characterize_events.py and event_set.json (no PREREG-E7, no score, no BUILD-E7). No frozen
  PREREG / SURVIVORS entry / ledger row / prior DECISIONS entry edited.
  Files: e7/characterize_events.py, e7/event_set.json, e7/EVENT-SET.md, research/TASKS.md (T-025 status + next),
  research/DECISIONS-LOG.md (D-108), ~/.local/state/quant-harness/THESIS-DRAIN.md.

- D-109 (agent, by delegation) WRITE and SIGN PREREG-E7 (the fixed-asset investment-rate thesis, T-025) before any
  join of the signal with a return. This is the mandatory pre-registration gate (AGENTS rule 1, hard constraint 2):
  the event-set gate PASSED distinctness and said PROCEED (D-108), and the one-step cadence (D-023) is sign-the-prereg
  now, then BUILD-E7, then build-and-score in a later run — never sign and score in the same run. The signed file is
  PREREG-E7-investment-anomaly.md (sha256 590f5e28c5f18b25c7cbc74c40e24245b6dc459c3fce49db618cf592dd5ce94c), the bytes
  copied to prereg_snapshots/590f5e28...e94c.md (LESSON 19: freeze means store, not hash), signature with
  signed_at_utc 2026-11-28T09:14:08Z.
  Two design choices are pinned now, pre-join and pre-result, each the option that best protects the evidence, so
  neither is a spec change after a result (LESSON 21, rule 7):
  (1) TOTAL returns in the search, not price-only. e7/EVENT-SET.md item 7 pre-suggested price-only (borrowed from the
  21-day event tests E14/I1/I12, where the dividend omission over 21 trading days is small and roughly symmetric). At
  the 12-month horizon the price-only-versus-total-return bias is large and asymmetric across names (LESSON 6, which
  moved a p from 0.008 to 0.013 at a shorter horizon), and the direct 12-month analogs X1/E1/E5/E10 all scored total
  returns. Using returns="total" removes a known bias and matches the precedent (mirrors D-051 for E1 and D-058 for E5
  and the E10 decision), so it is strictly more conservative.
  (2) DROP the 2023-12-08 near-duplicate rebalance date, keeping 9 effective dates. E7 reads only the annual DFP base,
  and 2023-11-30 and 2023-12-08 are 8 days apart with no new annual DFP between them, so both select the identical
  FY2022 cross-section (event_set.json confirms: both min -0.447537, both max 2.270033) with ~97% forward-window
  overlap. Scoring the identical ranking twice would double-weight it and fake a second 2023 observation. This is the
  E1 (D-051) / E5 (D-058) / E10 precedent. The all-10-dates version is a report-only sensitivity.
  The mandatory WINSORIZE (e7/EVENT-SET.md Finding 1): the rate is positive-skewed with a real right tail (p99 0.693,
  max 2.270, 35 rows |invest| > 0.5, 0 tiny-denominator rows), so the primary scores the rate winsorized at its
  1st/99th percentile, the investment-literature standard, pinned pre-join on literature grounds. Because the verdict
  is a rank statistic (pooled Spearman + company-block p on ranks), the winsorize moves the rho only through the ties
  it makes at the two caps (~2 names/tail/date), so the raw-rate rho is a report-only sensitivity expected
  near-identical; the winsorize is load-bearing only for the report-only mean GAP. The bar is PREREG-E1/E5/E10/E14/J9
  verbatim: p_block < 0.01, rho > 0 (one-sided, signal -invest), same sign 2023/2024/2025, holds without the top
  company, >= 50 events. Null is the company-block permutation through fish.score keyed one row per (root, date), the
  stratified variant reported; FM is report-only (invalid on overlapping dates). The within-company split and
  circular-shift placebo are MANDATORY and pre-registered (LESSONS 12, 15); E7 is only 45% between-company, so the
  within split carries real content here (unlike E10's 78% trait).
  Protect the evidence (verified C-012/C-050): 0 E7 rows in fishing/ledger.csv — the one "e7" substring match is
  inside the E5-primary PREREG hash c48e7f25, not an E7 test row; the locked b2/px_acn_holdout.parquet mtime is
  unchanged (2026-11-05 21:42:55) and was not read; shasum -a 256 reproduces E10's recorded hash (method confirmed) and
  the snapshot is byte-identical to the signed file. No join of the signal with a return, no fish.score, no frozen
  PREREG / SURVIVORS entry / ledger row / prior DECISIONS entry edited.
  Files: PREREG-E7-investment-anomaly.md, PREREG-E7-investment-anomaly.md.signature,
  prereg_snapshots/590f5e28...e94c.md, research/TASKS.md (T-025 progress + next), research/DECISIONS-LOG.md (D-109),
  ~/.local/state/quant-harness/THESIS-DRAIN.md.

- D-110 (agent, by delegation, on the operator's request 2026-11-28) FREEZE a long-only forward read of E8 instead of
  scoring the long-only filter on the search or the holdout. The operator asked to test "excluding the lowest interest
  coverage" as a filter and to stack more filters on it. The option that protects the evidence: the in-sample
  quintile means were already seen in this session (the book without Q1 beat the universe on 16 of 16 dates), so any
  score on 2021-2025 is a test designed after its result (rule 7, LESSON 21), and the E8 holdout is spent. Only the
  2026 cross-sections are clean. Wrote and signed BASE/e8/FORWARD-E8-LONGONLY.md (sha256 c1524179...a2b4, snapshot per
  LESSON 19) before any 2026 join: P1 (the avoidance book vs the full universe, PASS on >= 3 of 4 dates and mean gain
  >= +1.5 pp) and S1 (one stacked filter, the highest J9 debt quintile dropped inside the P1 book, PASS on >= 3 of 4
  dates and mean gain >= +1.0 pp, a 50% kept-share floor from the X1 lesson). J9 was picked for its different source
  and its shared grid, and its E8-conditional result was not computed. Two reads only. This is a forward read of an
  existing survivor (the FORWARD-E8 shape, D-097), so it does not take the one-thesis slot held by T-025 E7.
  Protect the evidence (verified C-012/C-050): 0 E8L rows in fishing/ledger.csv (control: 1 E8-primary row), the
  locked b2/px_acn_holdout.parquet mtime unchanged (2026-11-05 21:42:55), FORWARD-E8 sha256 still 8c01afa3, no frozen
  PREREG / SURVIVORS entry / ledger row / prior DECISIONS entry edited. Files: BASE/e8/FORWARD-E8-LONGONLY.md (new),
  its .signature, prereg_snapshots/c1524179...a2b4.md, research/TASKS.md (T-026), research/DECISIONS-LOG.md (D-110).

- D-111 (agent, by delegation, on the operator's request 2026-11-28 "faça tudo isso") ADOPT four method gates and
  record two data facts, T-027. No thesis scored, no signal joined with a new return, no frozen artifact edited.
  (1) lib/power.py: the minimum detectable effect from the signal panel, before a PREREG is signed. Its statistic
  equals fishing/fish.py block_p on the same permutations (self-check max difference 0). On the real J9-grid panels
  (E8, E10, J9) the MDE at 80% power and the 0.01 bar is 0.15 to 0.20; the observed rho of E10 (0.085) and J9 (0.049)
  sat below it, E8 (0.245) above it. I10 on 21-day windows: MDE 0.10. Synthetic panels with the same noise: 30 dates
  on the 12-month grid 0.12, 36 monthly dates on 21 days with a flow signal 0.05 (research/power/). A fresh-context
  review found 6 real issues in the first version (199 permutations, tie variance, two LESSON claims, a hidden
  truncated flag, three LOW items); all fixed and rerun before these numbers.
  (2) lib/return_state.py: a missing dividend or price is a state, never a zero. J9 search panel 167 of 1,879 scored
  rows (8.9%, 82 of them also truncated) and E8 holdout 239 of 1,298 (18.4%) are dividends_unknown. LESSON 22.
  (3) templates/PREREG.md: power, missing-input, operational long-only read, global bar and horizon sections.
  (4) lib/ledger_bar.py: 155 tries in 16 families; the next one-try family needs p_block < 0.0029 (alpha 0.05 / 17);
  BH across families leaves only X1 and E8 at q <= 0.05.
  AGENTS rule 11 makes (1), (2) and (4) mandatory before signing; LESSON 23 records the power result.
  Data facts: (a) Yahoo Terms of Service 2(d)(ix) forbid automated collection without prior permission, so Yahoo is
  not a forward price source, and the existing J9 dividend fetch used it before this check (registered in
  keranos/docs/blocked-sources.md; the dividend source is an open operator decision). (b) No raw COTAHIST file is on
  disk; the parsed j9 panel ends 2026-11-04 and the b1 21-day panel 2025-12-30 (lib/price_status.py). T-028 makes the
  monthly manual download an operator routine. The search-history split is the operator's call:
  research/DECISION-SEARCH-HISTORY.md (AGUARDA-OP, recommendation B). T-029 queues the combined avoidance book;
  research/PRACTICAL-RULES.md records F1 and E8 as avoidance rules only. T-025 E7 was signed before rule 11 and stays
  as frozen; on the same J9 grid its MDE is about 0.15 to 0.20, so INCONCLUSIVE is the likely outcome unless the effect is large.
  Files: lib/power.py, lib/return_state.py, lib/ledger_bar.py, lib/price_status.py, templates/PREREG.md, AGENTS.md
  (rule 11, where-things-live), LESSONS.md (22, 23), research/power/, research/PRACTICAL-RULES.md,
  research/DECISION-SEARCH-HISTORY.md, research/TASKS.md (T-027, T-028, T-029).

- D-112 (agent, by delegation, 2026-11-28) VET debenture price sources for the credit hypothesis, and STOP at the terms
  question (T-030). A research agent read terms pages, documentation and small samples only
  (research/sources/DEBENTURES-FACTS.md). ANBIMA free rates hold 5 business days and clause 2.4 of its terms bans
  automated tools even for own use; the ANBIMA Feed is paid (hard stop). debentures.com.br (SND) has daily trade prices
  and %PU da Curva since 1992 plus the issuer CNPJ, but no terms page, ANBIMA ownership, B3 (Cetip) trade rights
  UNVERIFIED and an announced shutdown with no date. CVM offer datasets (ODbL) give the issuer link only. Collection is
  an operator decision (ask ANBIMA in writing / a slow one-time backfill under the literal terms / stop), so nothing was
  collected. Process note: the agent made one 2.37 MB request (over its 2 MB cap) to quote the clause, and two pairs of
  CVM page reads ran under the 10 s crawl-delay; no B3 or Yahoo host was contacted. Both sources are now in
  keranos/docs/blocked-sources.md.


- D-113 (agent, by delegation, 2026-11-28) WRITE e7/BUILD-E7.md, the E7 construction-decisions doc, dated before any
  code and before any join of the invest rate with a return (LESSON 21, AGENTS rule 7). T-025, one step. It fills the
  construction gaps the frozen PREREG-E7 (sha256 590f5e28...e94c, signed_at_utc 2026-11-28T09:14:08Z) leaves open, the
  e10/BUILD-E10.md analog. Every rule is grounded in the frozen PREREG and the event-set facts; nothing in the signed
  numbers is changed. The two choices worth recording, both read straight off the PREREG and the event set, not invented
  here: (1) the signal winsorize is pooled over the scored panel (p1/p99 of the scored invest, the PREREG "over the
  scored panel"), recomputed for any panel scored on its own (the 9-date primary, the 10-date sensitivity, the holdout),
  so a search-panel percentile never leaks into the holdout; this is the one element where E7 inverts E5, the winsorized
  rate is the PRIMARY and the raw rate is report-only. (2) NO minimum-base floor (the E10 debt floor has no analog, the
  invest denominator is lagged total assets and the event-set gate measured 0 tiny-denominator rows, smallest base about
  R$ 58 mi), so the heavy right tail is handled by the winsorize, not a drop. The capex companion stays report-only and
  is dropped if its DFC free-text match fails a hand-reconcile (C-068 / C-069). Verified first (C-012 / C-050): 0 E7
  ledger rows (anchor ,E7-, positive controls ,E10- and ,E1- each 1 over 155 data tries), holdout
  b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55, event-set numbers read from e7/event_set.json. No
  fish.score ran, no return joined, no frozen PREREG / SURVIVORS / ledger row / prior DECISIONS entry edited. The build
  (e7/build_e7.py) and the scored run (e7/score_e7.py) are later runs, never the same run as this doc (D-023, the
  one-step cadence). Files: e7/BUILD-E7.md, research/TASKS.md (T-025), research/DECISIONS-LOG.md (D-113).


- D-114 (agent, by delegation, 2026-11-29) BUILD the E7 scored panel. Ran e7/build_e7.py (BUILD-E7 section J step 1).
  T-025, one step. It reconstructs the net fixed-asset investment rate per J9 event from the annual DFP via the frozen
  e7/characterize_events.py functions (root, read, pick, to_float, load_store, panel_e7), applies the layout guard,
  joins the J9 12-month total excess return (ret_total - bova), drops the 2023-12-08 near-duplicate date and the
  non-computable rows, computes the pooled winsorize over the scored panel, asserts the (lr, e) key uniqueness and the
  no-j9-event count, and writes e7/events_e7.csv and e7/build_e7_counts.json. It calls NO fish.score and reads NO
  holdout. The join was allowed because the PREREG-E7 was signed before it (2026-11-28T09:14:08Z); the build code is
  pure extraction under the frozen PREREG (sha256 590f5e28...e94c) and BUILD-E7, so no number in the signed spec is
  changed. The signed test runs its steps one per run across runs and days by design (build and score are separate
  runs, D-023), so the elapsed time since the signature is not a bar; running the frozen build is the option that
  protects the evidence. Verified (C-012): the panel reconciles with e7/event_set.json bit for bit. 1,879 J9 events =
  17 non-computable (14 lagged Ativo Total missing or <= 0, 3 no DFP delivered <= E; events_no_cnpj 0, individual 0,
  bank/insurer layout 0) + 199 on the dropped 2023-12-08 date + 0 no-return + 1,663 scored. The 9 effective dates carry
  198/193/188/184/185/177/182/177/179 scored names (thinnest 177, about 3.5x the 50-floor), matching per_date_counts
  exactly. The winsorize is near-inert: p1 -0.18452, p99 0.66621 (near the event-set 0.692849 of the 10-date panel; the
  scored 9-date panel caps 13 rows at the low tail and 17 at the high tail). The max invest 2.270033 (root 05197443,
  2023-11-30) clips to 0.66621 and signal -0.66621; a mid row is untouched; signal == -invest_w on every scored row.
  The smallest-base row (root 91333666, 2024-05-16) hand-checks: ativo_tm1 58,155,000, fixed_t 15,474,000, fixed_tm1
  14,432,000, invest 0.0179, equal to event_set.json. Every scored (lr, e) key unique (fish.block_p will not raise,
  LESSON 13), no orphan invest row. Verified first (C-050): 0 E7 ledger rows (anchor ,E7-, positive controls ,E10- and
  ,E1- each 1), holdout b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55. No fish.score ran, no frozen
  PREREG / SURVIVORS / ledger row / prior DECISIONS entry edited. The scored run (e7/score_e7.py, the one fish.score
  call) is the next run, never the same run as this build (D-023, the one-step cadence), then the mandatory
  fresh-context audit before any result claim. Files: e7/build_e7.py, e7/events_e7.csv, e7/build_e7_counts.json,
  research/TASKS.md (T-025), research/DECISIONS-LOG.md (D-114).


- D-115 (agent, by delegation, 2026-11-30) SCORE the E7 investment anomaly once. Ran e7/score_e7.py (BUILD-E7 section J
  step 2), the one fish.score call (E7-primary, family E7, returns total, n_perm 2000, seed 11) over the 1,663 scored
  rows of e7/events_e7.csv. T-025, one step. The join of the signal with a return was already frozen into
  events_e7.csv at the build (D-114); this run only scores it. Reading the verdict off the returned dict per BUILD-E7
  items 14/16 (the PREREG-E1/E5/E10/E14/J9 bar verbatim, Fama-MacBeth dropped): VERDICT FAIL. rho 0.0042 (<= 0.02) and
  company-block p 0.4508 (>= 0.05) both trip the FAIL rule; years_same_sign False, rho_without_top -0.0038 (top company
  00242184), stratified block p 0.2129, FM report-only mean 0.0038 / NW2 p 0.4816, events 1663 over 214 companies and 9
  dates. The fixed-asset investment anomaly does not reproduce in this universe; no survivor at the 0.01 bar. The
  report-only reads point the same way (no edge, mostly wrong sign): the quintile GAP (low-invest minus high-invest
  excess) is -13.53 pp, so the low-invest firms did WORSE, the opposite of the anomaly; the winsorized GAP is similar;
  the within-company split rho_within 0.0701 sits BELOW the circular-shift placebo max |rho| 0.0863 (a placebo as
  strong as the truth means no within-company timing signal); and the asset-growth companion (item 30) rho -0.0529 is
  wrong-sign too. The capex-over-depreciation companion (item 31) is DROPPED: the build step recovered no reliable DFC
  free-text line (the C-068/C-069 keyword-match hazard, LESSON 9), and the PREREG "Report only" allows the drop with a
  note. The result matches the modest prior: six prior cross-sectional traits produced no tradeable rank in this
  universe, and the power check warned the MDE on the 12-month grid is about 0.15 to 0.20, far above the observed
  0.0042 (LESSON 23). Decision rule (protect the evidence): a FAIL mints no survivor, so no tuning and no holdout -- I
  did NOT re-run to read a better number (rule 7, LESSON 21), did NOT open the locked 2021-2022 holdout (hard
  constraint 1), and did NOT edit fish.py or any frozen artifact. Verified (C-050): exactly one new E7 ledger row
  appended (anchor ,E7-, logged 2026-11-30T00:15:05; positive controls ,E10- and ,E1- each still 1), holdout
  b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55 before and after. The one ledger row is the only write
  to a protected file and it is an append by fish.score, not an edit; no frozen PREREG / SURVIVORS / prior DECISIONS
  entry was edited. The mandatory fresh-context audit (AGENTS rule 6) is the NEXT run, before any result claim and
  before the research/INDEX.md row, never the same run as this scored run (D-023, the one-step cadence). Files:
  e7/score_e7.py, e7/results_e7.json, e7/RESULTS-E7.md, fishing/ledger.csv (+1 E7 row), research/TASKS.md (T-025),
  research/DECISIONS-LOG.md (D-115).

- D-116 (agent, by delegation, 2026-11-30) RUN and CLOSE at round 1 the mandatory fresh-context audit of the E7 scored
  FAIL (T-025, AGENTS rule 6), in a LATER run than the scored run (D-023 one-step cadence, a fresh invocation).
  Pinned the 10 audited files by sha256 (audit-e7/r1/SHAS.txt, all verified intact; PREREG-E7 and its snapshot both
  590f5e28...e94c), wrote audit-e7/r1/THREAT-MODEL.md (closed first-party pipeline, no untrusted input, FAIL-flip
  verdict rule), and ran four fresh-context auditors on the canonical axes read verbatim (correctness from
  audit-convergence, plus quant-harness/axes/ look-ahead, stats-validity, blind-replication) and a false-positive
  evaluator, each barred from the locked 2021-2022 holdout and from fish.score / score_e7.py (both append to the
  ledger). Recorded `audit-ledger record keranos-e7-investment 1 --real 1 --latent 0 --fp 0 --repo .../e7
  --threat-model .../THREAT-MODEL.md --paths <7 e7 files> --budget 3` (rounds=1 budget=3 clean_streak=0 state=CONTINUE).
  correctness / stats / look-ahead ZERO: each reproduced the FAIL bit for bit (rho 0.0042, company-block p 0.4508,
  stratified 0.2129, 1663/214/9; excess joins events_j9.csv 0 mismatches over 1663 rows; null well-centred mean
  -0.00206 and variable-n conservative; no leave-one-company/sector removal crosses the bar, max LOO rho 0.0192 p
  0.3238; GAP block-bootstrap 95% CI [-24.17,-1.27] pp fully negative; within rho 0.0701 inside the placebo band
  0.0863). The one REAL finding (blind, MEDIUM, verdict-preserving, FP-confirmed REAL / not verdict-affecting): the
  shared point-in-time primitive locks the consolidated-else-individual basis ONCE per company
  (e7/characterize_events.py:229 `basis = "con" if store.get((cnpj,"con")) else "ind"`) then picks base_ref only among
  that one basis, whereas PREREG-E7 pins a PER-FILING "latest annual DFP delivered on or before E, consolidated else
  individual". 3 J9 companies hit it (00242184 the top_company, 4 dates, stale FY2022-con invest 0.3215 vs
  point-in-time-correct FY2023-ind 0.0876; 03847461 negligible; 43776517 2 primary events wrongly dropped), the
  pre-registered coverage fact "0 rows on the individual basis" is an output of the bug (should be 9). The bug is STALE
  not look-ahead, and it INFLATED the apparent edge: a full from-scratch rebuild over all 216 J9 companies (exactly 3
  affected, no fourth) reprices rho DOWN to 0.0014 and p UP to 0.4713, so fixing it makes the FAIL more robust; no
  reading (0.0014 / raw 0.0015 / all-10-dates 0.0083 / LOO max 0.0192) reaches rho > 0.02 and years_same_sign fails
  independently. Decision rule (protect the evidence): a FAIL mints no survivor, so no re-run to adopt the 0.0014
  number (rule 7, LESSON 21), no edit to the pinned e7/characterize_events.py (it is the frozen record of what E7
  scored), no holdout opened (hard constraint 1; b2/px_acn_holdout.parquet mtime unchanged 2026-11-05 21:42:55 before
  and after), and the audit closes at round 1 (two clean rounds are unreachable for a frozen FAIL and mint nothing; a
  budget extension is the operator's call, C-097). The E7 verdict is unchanged and now audit-confirmed: FAIL / no
  survivor / near-zero rank. Cross-test: the same per-company basis lock lives in the PRODUCTION code of x1
  (build_fundamentals.py:122), e5 (characterize_events.py:216), e8 (characterize_events.py:254) and e10
  (characterize_events.py:224) — grep-confirmed; E8 is the material one (the arc's only search+holdout PASS). Queued
  T-031 (method work, not a new thesis) to fix the per-filing basis primitive going forward and re-check each prior
  test's SEARCH side under the correction; the E8 one-shot holdout is spent and cannot be re-run, so a material change
  to E8's standing is surfaced to the operator, never acted on. Folded the audit into e7/RESULTS-E7.md, added the E7
  row to research/INDEX.md (D-107..D-116), and recorded the E7 row. This FAIL closes the one-thesis slot once the audit
  and the INDEX row land. Files: audit-e7/r1/{correctness,stats,lookahead,blind}/FINDINGS.md, audit-e7/r1/fp/EVAL.md,
  audit-e7/r1/SHAS.txt, audit-e7/r1/THREAT-MODEL.md, e7/RESULTS-E7.md, research/INDEX.md, research/TASKS.md (T-025,
  T-031), research/DECISIONS-LOG.md (D-116).


- D-117 (agent, by delegation, 2026-11-30) FIX the shared point-in-time basis primitive (per-filing, not
  per-company) and prove it with a unit check. T-031, one step (the first half of its `next`, the re-checks are later
  runs under the one-step cadence). Wrote BASE/lib/pit_basis.py with `pick_base_filing(store, cnpj, e_iso) ->
  (basis, base_ref, rows)`: the latest annual DFP reference year delivered on or before E across BOTH bases, then
  consolidated else individual for THAT reference year — the exact PREREG wording. It corrects the per-company lock
  `basis = "con" if store.get((cnpj,"con")) else "ind"` (D-116) that chose the basis once and then looked for base_ref
  only inside it, so a company whose latest filing delivered on or before E is individual-only got a stale consolidated
  base or was dropped. Wrote BASE/lib/test_pit_basis.py (6 checks, all PASS on system python3, stdlib only, no venv/no
  data). The load-bearing check reproduces the D-116 case (company 00242184): the corrected primitive returns the
  point-in-time-correct FY2023 individual filing, and the test asserts the reproduced lock would instead have used the
  stale FY2022 consolidated base. Confirmed first (C-012) that e7/e8/e10 share the identical selection block and the
  `{receb, rows}` slot shape, and x1 factors the same lock into basis_of(), so the one pure function is a genuine
  drop-in across all four — it reads only `receb` and the opaque `rows` list, so the row-tuple shape stays irrelevant
  (x1 5-tuple, E-family 6-tuple). Decision rule (protect the evidence): the fix is FORWARD-only. The frozen per-test
  characterize_events.py / build_fundamentals.py copies stay as the pinned record of what each test scored and were NOT
  edited; the new primitive is a separate module that future tests and the T-031 search-side re-checks import. No
  fish.score ran, no return joined, no ledger row minted, no holdout opened (b2/px_acn_holdout.parquet untouched). Files:
  BASE/lib/pit_basis.py, BASE/lib/test_pit_basis.py, research/TASKS.md (T-031), research/DECISIONS-LOG.md (D-117).


- D-118 (agent, by delegation, 2026-11-30) RE-CHECK E8's search side under the corrected per-filing basis (T-031,
  the second half of its `next`, the highest-value re-check first). Wrote BASE/e8/t031-recheck/recheck_e8_basis.py in a
  fresh scratch dir. It rebuilds the E8 scored panel under two basis rules and compares: LOCK (the frozen
  characterize_events.panel_e8, full store) vs CORRECTED (lib/pit_basis.pick_base_filing fed to the SAME frozen panel_e8
  via a one-filing mini-store, so every downstream step is frozen code, nothing re-implemented). Primary statistics
  reproduce fish.score inline (pooled Spearman, fish.block_p N=2000 seed=11, by-year sign, leave-top-company-out);
  fish.score is NEVER called. Three sanity ties hold first (C-012): the LOCK rebuild reproduces the frozen events_e8.csv
  scored set bit for bit (1624 rows, identical keys, max |signal diff| 0.0) and the frozen results_e8.json fish_score
  (rho 0.2446, p_block 0.0005, same True, rho_wo_top 0.2336), and the frozen csv scored directly matches. RESULT: the
  corrected basis changes 10 events across 3 companies (00242184 and 03847461 move con->ind to later, point-in-time
  base_refs; 43776517 had 3 early events the lock wrongly dropped as "no-dfp" while it was individual-only delivered,
  2 of which the correction recovers as scored). Under the correction E8 is events 1626 (was 1624), rho 0.2453 (was
  0.2446), company-block p 0.0005 (unchanged), same-sign True, rho_wo_top 0.2342 (was 0.2336), verdict PASS -> PASS.
  Decision rule (protect the evidence): E8's search standing is NOT materially changed -- verdict identical, null p
  identical, rho +0.0007 toward a STRONGER edge (the opposite of E7, where the lock INFLATED a near-zero edge 0.0042 ->
  0.0014). So the AGENTS rule 10 hard stop does NOT fire, no operator escalation, the spent holdout is not re-run (it
  cannot be), nothing public. The E8 PASS does not rest on the basis defect. No fish.score, no ledger row, no return
  joined for a new scored run, no holdout opened (b2/px_acn_holdout.parquet untouched), no frozen e8 artifact edited.
  Files: BASE/e8/t031-recheck/recheck_e8_basis.py, RECHECK-E8-basis.json, RECHECK-E8-basis.md, research/TASKS.md
  (T-031), research/DECISIONS-LOG.md (D-118).


- D-119 (agent, by delegation, 2026-11-30) RE-CHECK X1's search side under the corrected per-filing basis (T-031,
  the next re-check after E8; X1 is first in the `next` list because it has the different 5-tuple row shape and factors
  the lock into basis_of()). Wrote BASE/x1/t031-recheck/recheck_x1_basis.py in a fresh scratch dir. It rebuilds the
  WHOLE X1 pipeline (fundamentals -> the seven red flags -> the scored GAP + company-block p + item-23 verdict) under
  two basis rules: LOCK (the frozen build_fundamentals.panel, full store) vs CORRECTED (lib/pit_basis.pick_base_filing
  fed to the SAME frozen panel through a one-basis mini-store, so every downstream step -- base_ref, TTM, the later-ITR
  b1 leg, the b0 balance, and all four basis-sensitive flags F2/F3/F4/F7 -- is frozen code). X1's store holds BOTH DFP
  and ITR filings (unlike the DFP-only E-family store), so the corrected basis is picked from a DFP-only VIEW of the
  store; the frozen panel detects annual filings the same way (kind == "dfp"), so the view agrees with the frozen code.
  F2 and F7 are per-date quintiles, so the whole pipeline is rebuilt, not only the changed events. The scored stage
  reproduces fish.score inline (pooled Spearman, fish.block_p N=2000 seed=11, by-year sign, leave-top-company-out) and
  the frozen score_x1.gap + item-23 verdict; fish.score is NEVER called. Three sanity ties hold first (C-012), each bit
  for bit: (1) LOCK fundamentals rebuild == frozen x1/fundamentals.csv (1879 rows, 0 field diffs); (2) LOCK flags
  rebuild == frozen x1/flags.csv (1879 rows, 0 field diffs); (3) LOCK score == frozen results_x1.json (rho 0.1479,
  p_block 0.0005, GAP +4.987 pp, gap_year +1.583/+9.433/+2.242 pp, min_share 0.3352, verdict INCONCLUSIVE). RESULT:
  the corrected basis flips 10 events over 3 companies con->ind (00242184 the E7 top company, 4 events, stale FY2022-con
  -> point-in-time FY2023-ind, 2 of them recovered from a lock drop; 03847461, 3 events; 43776517, 3 early events the
  lock dropped as "no DFP delivered <= E" while individual was delivered, all recovered -- the E8 recovery class), and
  11 events change a flag or n_flags (3 on the changed-basis companies, 8 others via the F2/F7 per-date quintile
  boundary shifting). Under the correction X1 is rho 0.1465 (was 0.1479), p_block 0.0005 (unchanged), GAP +4.896 pp
  (was +4.987), gap_year all still > 0, min_share 0.3352 (unchanged), verdict INCONCLUSIVE -> INCONCLUSIVE. Decision
  rule (protect the evidence): X1's search standing is NOT materially changed -- the verdict is identical and the
  correction slightly DEFLATES the headline edge (the E7 direction: the lock inflated the apparent edge), the opposite
  of a result that would need defending. X1 is INCONCLUSIVE because min kept share 0.335 < the 0.50 PASS floor, a
  structural property of the F1+F2+F7 per-date quintiles that the correction does not move. X1 is not a search+holdout
  PASS (the holdout was never opened), so the E8 money hard stop does not apply, and the corrected basis flips no
  FAIL/boundary verdict, so nothing escalates to the operator. No fish.score, no ledger row (X1-primary stays 1), no
  return joined for a new scored run, no holdout opened (b2/px_acn_holdout.parquet mtime stays 2026-11-05T21:42:55), no
  frozen x1 artifact edited (fundamentals.csv/flags.csv/results_x1.json mtimes stay 2026-11-15). Files:
  BASE/x1/t031-recheck/recheck_x1_basis.py, RECHECK-X1-basis.json, RECHECK-X1-basis.md, research/TASKS.md (T-031),
  research/DECISIONS-LOG.md (D-119).


- D-120 (agent, by delegation, 2026-11-30) RE-CHECK E1's search side under the corrected per-filing basis (T-031,
  the next re-check after E8 and X1; E1 is first in the `next` list of E-family names). Wrote
  BASE/e1/t031-recheck/recheck_e1_basis.py in a fresh scratch dir. KEY FACT about E1 (confirmed first, C-012, by
  reading build_e1.py line 17-18 and characterize_events.py line 48): E1 does NOT run its own load_store or basis
  lock. Its point-in-time basis is INHERITED from x1/fundamentals.csv. The defect lives one level up in
  x1/build_fundamentals.basis_of, which the X1 re-check (D-119) already corrected into fundamentals_corrected.csv. So
  the E1 re-check is a clean swap of the fundamentals source: LOCK rebuilds the E1 accruals scored panel from the
  frozen x1/fundamentals.csv; CORRECTED rebuilds it from x1/t031-recheck/fundamentals_corrected.csv. The build loop is
  build_e1.main replicated verbatim (it reads a fixed path and writes the frozen events_e1.csv, so it cannot be called
  without clobbering the record); the item-14 bar and the fish.score math (pooled Spearman, fish.block_p N=2000 seed=11,
  by-year sign, leave-top-company-out) are reproduced inline, fish.score NEVER called. Four sanity ties hold first
  (C-012), each bit for bit: (1) the LOCK rebuild from frozen x1/fundamentals.csv == frozen events_e1.csv scored set
  (1633 rows, keys equal, max |signal diff| 0.0, max |excess diff| 0.0) -- this proves the replicated build loop is
  faithful; (2) the LOCK rebuild from fundamentals_lock.csv reproduces the same scored set; (3) frozen
  x1/fundamentals.csv and fundamentals_lock.csv are byte-identical (the join bridge, re-verified independently, not
  trusted from D-119); (4) the LOCK statistics == frozen results_e1.json fish_score (events 1633, companies 215, rho
  -0.1081, p_block 0.987, years_same_sign False, rho_without_top -0.0944, top_company 01599101). RESULT: the corrected
  basis changes the same 10 events over 3 companies the X1 re-check found (00242184 4 events con->ind stale FY2022 ->
  FY2023, 2 recovered from a lock drop; 03847461 3 events FY2023 -> FY2024; 43776517 3 events the lock dropped as "no
  DFP delivered <= E", recovered on the individual FY2022 DFP). Net in E1: 4 events recovered into the scored set
  (one 43776517 recovery lands on the pre-registered DROP_DATE 2023-12-08 and stays unscored), and the 5 already-scored
  changed events shrink in signal magnitude. Under the correction E1 is events 1633 -> 1637, rho -0.1081 -> -0.1067,
  p_block 0.987 -> 0.9855 (still ~1), years_same_sign False, rho_without_top -0.0944 -> -0.093, verdict FAIL -> FAIL.
  Decision rule (protect the evidence): E1's search standing is NOT materially changed -- the verdict is identical and
  decisive (the signal has the WRONG sign and the company-block p sits near 1; both FAIL legs rho<=0.02 and p>=0.05
  fire before and after). The correction deflates the already strongly-negative edge toward zero by 0.0014, the E7/X1
  direction (the lock inflated the apparent edge), the opposite of a result that would need defending. E1 is not a
  search+holdout PASS (the holdout was never opened, E1 is a FAIL), so the E8 money hard stop does not apply, and the
  corrected basis flips no FAIL/boundary verdict, so nothing escalates to the operator. No fish.score, no ledger row
  (E1 rows stay 1), no return joined for a new scored run, no holdout opened (b2/px_acn_holdout.parquet mtime stays
  2026-11-05T21:42:55), no frozen e1 artifact edited (events_e1.csv/results_e1.json/build_e1.py/score_e1.py/
  characterize_events.py mtimes stay 2026-11-20). Files: BASE/e1/t031-recheck/recheck_e1_basis.py, RECHECK-E1-basis.json,
  RECHECK-E1-basis.md, research/TASKS.md (T-031), research/DECISIONS-LOG.md (D-120).

- D-121 (agent, by delegation, 2026-11-30) RE-CHECK E5's search side under the corrected per-filing basis (T-031,
  the next re-check after E8, X1 and E1; E5 is first in the `next` list of the remaining E-family names). Wrote
  BASE/e5/t031-recheck/recheck_e5_basis.py in a fresh scratch dir, the E8 template (6-tuple rows, the frozen
  characterize_events.panel_e5 fed a one-filing mini-store). Confirmed first (C-012): E5 runs its OWN load_store +
  per-company lock in characterize_events.panel_e5 line 216 (unlike E1, which inherits from x1/fundamentals.csv), and
  the E5 store is DFP-only (its load_store reads only the dfp_cia_aberta_<year>.zip files), so pick_base_filing is a
  direct fit with no DFP-only view step (unlike X1). The build loop replicates build_e5.main exactly, scored signal =
  -divergence; the item-14 bar and the fish.score math (pooled Spearman, fish.block_p N=2000 seed=11, by-year sign,
  leave-top-company-out) are reproduced inline, fish.score NEVER called. Three sanity ties hold first, each bit for
  bit (C-012): (1) the LOCK rebuild from the raw store == frozen events_e5.csv scored set (1654 rows, keys equal, max
  |signal diff| 0.0); (2) the LOCK statistics == frozen results_e5.json fish_score (events 1654, companies 213, rho
  -0.0302, p_block 0.8166, years_same_sign True, rho_without_top -0.0231, top_company 12528708); (3) the frozen
  events_e5.csv scored directly gives the same numbers. RESULT: the corrected basis changes the same 10 events over 3
  companies the X1 (D-119) and E1 (D-120) re-checks found (00242184 4 scored events con->ind, base_ref 2022->2023,
  signal 1.0490 -> 0.0590 stale FY2022 consolidated -> point-in-time-correct FY2023 individual; 03847461 3 events
  con->ind base_ref 2023->2024 that stay non-computable both ways; 43776517 3 early events the lock dropped as "no DFP
  delivered <= E", recovered on the FY2022 individual DFP, 2 newly scored and 1 on the DROP_DATE 2023-12-08 stays
  unscored). Net in E5: scored events 1654 -> 1656, and the corrected events_on_individual_basis count is 10 against 0
  under the lock. Under the correction E5 is rho -0.0302 -> -0.0267, p_block 0.8166 -> 0.7891, years_same_sign True,
  rho_without_top -0.0231 -> -0.0196, verdict FAIL -> FAIL. Decision rule (protect the evidence): E5's search standing
  is NOT materially changed -- the verdict is identical and decisive (the signal has the WRONG sign, rho < 0 while the
  anomaly predicts rho > 0, and the company-block p sits near 1; both FAIL legs rho<=0.02 and p>=0.05 fire before and
  after). The correction deflates the already-negative edge toward zero by 0.0035 in rho, the E7/X1/E1 direction (the
  lock inflated the apparent edge magnitude), the opposite of a result that would need defending. E5 is not a
  search+holdout PASS (no holdout was ever opened, E5 is a FAIL), so the E8 money hard stop does not apply, and the
  corrected basis flips no FAIL/boundary verdict, so nothing escalates to the operator. No fish.score, no ledger row
  (E5 rows stay 1), no return joined for a new scored run, no holdout opened (b2/px_acn_holdout.parquet mtime stays
  2026-11-05T21:42), no frozen e5 artifact edited (events_e5.csv/results_e5.json/build_e5.py/score_e5.py/
  characterize_events.py mtimes stay 2026-11-21). Files: BASE/e5/t031-recheck/recheck_e5_basis.py, RECHECK-E5-basis.json,
  RECHECK-E5-basis.md, research/TASKS.md (T-031), research/DECISIONS-LOG.md (D-121).

- D-122 (agent, by delegation, 2026-12-01) RE-CHECK E10's search side under the corrected per-filing basis (T-031,
  the LAST remaining basis-lock user; with it checked, T-031 is done). Wrote BASE/e10/t031-recheck/recheck_e10_basis.py
  in a fresh scratch dir, the E5/E8 template (6-tuple rows, the frozen characterize_events.panel_e10 fed a one-filing
  mini-store). Confirmed first (C-012): E10 runs its OWN load_store + per-company lock in characterize_events.panel_e10
  line 224 (like E5 and E8, unlike E1 which inherits from x1/fundamentals.csv), and the E10 store is DFP-only (its
  load_store reads only the dfp_cia_aberta_<year>.zip BPP members), so pick_base_filing is a direct fit with no
  DFP-only view step (unlike X1). The build loop replicates build_e10.main exactly, including the R$ 10 mi minimum-debt
  floor and the drop precedence (no-cnpj/non-computable -> date-2023-12-08 -> below-debt-floor -> no-return -> scored),
  scored signal = -share; the item-15 bar and the fish.score math (pooled Spearman, fish.block_p N=2000 seed=11,
  by-year sign, leave-top-company-out) are reproduced inline, fish.score NEVER called. Three sanity ties hold first,
  each bit for bit (C-012): (1) the LOCK rebuild from the raw store == frozen events_e10.csv scored set (1592 rows, keys
  equal, max |signal diff| 0.0); (2) the LOCK statistics == frozen results_e10.json fish_score (events 1592, companies
  203, rho 0.0848, p_block 0.0265, years_same_sign False, rho_without_top 0.0721, top_company 38456921); (3) the frozen
  events_e10.csv scored directly gives the same numbers. RESULT: the corrected basis changes the same 10 events over 3
  companies the X1 (D-119), E1 (D-120) and E5 (D-121) re-checks found (00242184 4 scored events con->ind, base_ref
  2022->2023, short-term share 0.0288 -> 0.1263 stale FY2022 consolidated -> point-in-time-correct FY2023 individual;
  03847461 3 events con->ind base_ref 2023->2024 that stay non-computable both ways, total loans+debentures <= 0;
  43776517 3 early events the lock dropped as "no DFP delivered <= E", recovered on the FY2022 individual DFP, 2 newly
  scored and 1 on the DROP_DATE 2023-12-08 stays unscored). Net in E10: scored events 1592 -> 1594, and the corrected
  events_on_individual_basis count is 10 against 0 under the lock. Under the correction E10 is rho 0.0848 -> 0.0885,
  p_block 0.0265 -> 0.0215, years_same_sign False, rho_without_top 0.0721 -> 0.0759, verdict INCONCLUSIVE ->
  INCONCLUSIVE. Decision rule (protect the evidence): E10's search standing is NOT materially changed -- the verdict is
  identical. The correction STRENGTHENS the edge slightly (the E8 direction, opposite of E5/E1/X1 where the same lock
  inflated a near-zero edge), but the strengthened p_block 0.0215 is still above the 0.01 PASS bar AND years_same_sign
  stays False, so E10 cannot become a PASS under the correction no matter how far p_block moves; it is also far from the
  FAIL legs (rho > 0.02, p_block < 0.05). E10 is not a search+holdout PASS (no holdout was ever opened, E10 is
  INCONCLUSIVE), so the E8 money hard stop does not apply, and the corrected basis flips no FAIL/boundary verdict, so
  nothing escalates to the operator. No fish.score, no ledger row (E10 rows stay 1, logged 2026-11-23), no return
  joined for a new scored run, no holdout opened (b2/px_acn_holdout.parquet mtime stays 2026-11-05), no frozen e10
  artifact edited (events_e10.csv/build_e10.py mtime 2026-11-22, results_e10.json/RESULTS-E10.md/score_e10.py/
  characterize_events.py mtime 2026-11-22/23). With E8 (D-118), X1 (D-119), E1 (D-120), E5 (D-121) and E10 (D-122) all
  re-checked, T-031 is DONE: the shared per-filing basis primitive is corrected going forward (lib/pit_basis.py,
  D-117), and no prior test's verdict moves under the correction. Files: BASE/e10/t031-recheck/recheck_e10_basis.py,
  RECHECK-E10-basis.json, RECHECK-E10-basis.md, research/TASKS.md (T-031), research/DECISIONS-LOG.md (D-122).

- D-123 (agent, by delegation, 2026-12-01) PICK the next P-001 thesis for the now-free one-thesis slot (T-031
  closed the same day; it is method work, not a thesis, so the slot was free). No scored agent task is ready: T-008,
  T-009 and T-026 are blocked until 2027-01-15; T-005, T-022, T-028 and T-030 are owner:operator; T-029 is queued and
  waits on the same parked 2026 forward data. So the ready agent task is P-001: pick ONE new idea, add it as a new
  T-NNN, verify its inputs against the nearest prior test's code, then sign a pre-registration before any join.
  Candidate first picked by mechanism: E11 (supplier finance / risco sacado, catalog top-15 rank 7), the clearest
  forensic story (hidden leverage via reverse factoring, the Americanas 2023 case). ELIMINATED on data (the D-099
  lesson: read the data, not the catalog prose). Enumerated the structured DFP BPP liability tree on disk
  (dfp_cia_aberta_BPP_{con,ind}_2024.csv). "Fornecedores - Risco Sacado" is a free-text detail line (CD_CONTA
  2.01.02.01.0x), carried by about 10 filings in 2024, not a standard chart-of-accounts code. The risco-sacado
  balance lives in the explanatory notes for almost every firm, so a clean structured signal is not on disk. It fails
  "cheapest clean data" and would need notes parsing (the LESSON 11 trap). Recorded E11 as a notes-only idea, deferred
  like M6, not dropped. CHOSEN: J6 (catalog J-family), the change in judicial/tax/labor/civil provisions
  (contingencies) over total assets, as a cross-sectional distress rank at each J9 rebalance date. It is the only
  J-family id whose data is the on-disk DFP/ITR (J1-J5, J7, J8, J11, J12 need court mirrors that are not on disk; J9
  and J10 are PGFN, used up). Confirmed on disk and full-universe (C-012): the provisions subtree 2.01.06 (current)
  and 2.02.04 (non-current) carries "Provisões Fiscais", "Provisões Previdenciárias e Trabalhistas" and "Provisões
  Cíveis" for about 900 filings each in the 2024 BPP member, and the total-assets denominator (BPA member, account 1)
  and the J9 grid (j9/events_j9.csv, 1879 events) are present. The same point-in-time machinery as E10 reads it (DFP
  annual, BPP member, DT_RECEB <= E, latest annual base_ref); only the account set and the assets denominator change,
  and the shared corrected per-filing basis primitive (lib/pit_basis.py, D-117) applies. Decision rule (protect the
  evidence): J6 is a genuinely new dimension, distinct from every characterized one (accruals E1/E5, investment E7,
  coverage E8, short-term-debt share E10), so it is not a rule-7 re-measurement. One overlap to measure, not assume:
  the change in CURRENT provisions (2.01.06) is part of E1's working-capital accrual, so the characterize step must
  report the redundancy of J6 against E1 (the E10-vs-E1/E5 precedent); the non-current litigation/tax contingencies
  (2.02.04) are not in the accrual and carry the distinct economic story. Value to the operator: a clean new distress
  signal can stack into the T-029 combined avoidance book (its fixed set is E8 coverage, J9 PGFN debt, the X1 flags).
  Known risk, deferred to the mandatory power check, not pre-judged: provisions are sticky, so a slow level/change
  rank on the 12-month grid may sit below the MDE (LESSON 23). lib/power.py runs on the signal panel BEFORE any PREREG
  is signed (AGENTS rule 11); if the plausible effect is below the MDE, J6 drops at the power gate or moves to a
  faster design (a large provision increase is a discrete loss-recognition event on a shorter horizon). Added T-032
  (status: ready, owner: agent). This is a pick only: no data joined, no fish.score, no ledger row, no holdout opened,
  no frozen artifact edited. Files: research/TASKS.md (T-032 added, P-001 slot now filled), research/DECISIONS-LOG.md
  (D-123).


- D-124 (agent, by delegation, 2026-12-01) WRITE and run the J6 signal-side characterization (T-032 next step).
  Wrote BASE/j6/characterize_events.py (sha256 49d0f851), the e10 template, point-in-time provisions-change panel.
  It uses the corrected per-filing basis primitive (lib/pit_basis.pick_base_filing, D-117) directly, not the old
  per-company lock; the store carries BPP provisions (2.01.06 current + 2.02.04 non-current) and BPA total assets
  (account 1) of the SAME filing, so one base filing gives both the numerator and the denominator. Ran it clean
  (exit 0, no return column read, no fish.score, no PREREG). Output j6/event_set.json, record j6/EVENT-SET.md.
  DESIGN CHOICE logged under rule 10 (protect the evidence): the task named the measure as the top-level total
  provisions 2.01.06 + 2.02.04, but on disk that top-level "Provisoes" label bundles the thesis's litigation/tax/
  labor/civil contingencies (the FPTC leaves .01.01 Fiscais, .01.02 Prev/Trab, .01.04 Civeis) together with pension
  (.01.03 Beneficios a Empregados), guarantees, restructuring and environmental provisions. So the characterize
  measures BOTH the broad top-level total AND the narrow FPTC contingencies subtotal, and reports how far they
  diverge (narrow is a median 12% of the top-level total, p75 87%). This does not freeze any measure (no PREREG
  signed) and protects the evidence: it hands the PREREG author the signal-shape facts to pin broad-vs-narrow to the
  thesis on purpose, instead of defaulting to a label that is not the litigation story. Confirmed on disk first
  (C-012): the layout trap is real (2.02.04 reads "Outras Captacoes" for 10 bank filings, 2.01.06 a held-for-sale
  block for 4), so the guard requires DS "Provisoes" on both top-level codes; it fires 0 on the J9 grid (the grid
  holds no financials). Signal-shape findings (feed the mandatory power check, next step): (1) the LEVEL is a
  near-pure company trait (between-company variance share 0.927, lag-1 0.986, 77.6% of consecutive date pairs reuse
  the same annual filing), the X2/B2/E5 shape, so a level test is the slow 12-month-grid trait LESSON 23 says cannot
  clear the MDE. (2) the CHANGE (delta_scaled = (prov_t - prov_tm1)/assets_t) is the only version with within-company
  variation (between-share 0.348, lag-1 0.775) and is distinct from the failed E1 acc_avg (Spearman -0.03) and from
  leverage (Spearman 0.05); the disclosed overlap (current-provisions change is part of E1's working-capital accrual)
  does NOT materialize at the panel level. But the change is piecewise-constant across the 2-3 J9 dates inside one
  filing year (77.6% same-base), so the effective sample is near 217 companies x a few filing years, and the
  magnitude is small (stdev 0.0157). (3) one extreme outlier (root 02950811, construction, provisions above total
  assets, level up to 1.574) is real, a negative-equity distress case, surfaced in largest_level_rows for the later
  concentration-robustness check. NEXT: run lib/power.py on BOTH the level and the change before any PREREG; the
  level is very likely below the MDE already, the change is the only live candidate, and if it too is below the MDE
  J6 drops at the power gate or moves to a faster discrete-event design. Step stays signal-side only: no return
  joined, no fish.score, no ledger row (J6 has none), no holdout opened, no frozen artifact edited. Files:
  BASE/j6/characterize_events.py, BASE/j6/event_set.json, BASE/j6/EVENT-SET.md, research/TASKS.md (T-032),
  research/DECISIONS-LOG.md (D-124).


- D-125 (agent, by delegation, 2026-12-01) J6 POWER GATE result and design pivot (T-032 next step,
  AGENTS rule 11, LESSON 23). Built the J6 per-row signal panel (j6/build_power_panel.py, reusing the frozen
  characterize_events.panel_j6 measure, D-124; it reproduces the event_set.json coverage exactly, 1879 computable
  level / 217 companies, asserted before writing, C-012) and ran lib/power.py on all three candidates (12-month grid,
  bar 0.01, 100 sims, 999 perms). MDE at 80% power: level 0.20, change (delta_scaled) 0.12, narrow change
  (delta_narrow_scaled) 0.12. DECISION (protect the evidence): do NOT sign a 12-month-grid PREREG for J6. Reasons:
  (1) the LEVEL fails outright -- MDE 0.20 is the grid's highest (equal to E8, which only passed on an observed 0.245),
  and a sticky provisions ratio (between-company share 0.927, lag-1 0.986) has no plausible effect near 0.20; it is a
  cross-sectional company ranking, not an event (LESSONS 12, 15). (2) The CHANGE does not clear the gate either -- MDE
  0.12 sits above the 0.03-0.08 band of published factor effects, and 0.12 is OPTIMISTIC because the change is
  piecewise-constant across the 2-3 J9 dates inside one filing year (77.6% same-base pairs) and the 12-month return
  windows overlap heavily, so the effective sample is near 217 companies x a few filing years and the true MDE sits
  toward the 0.15 of the same-shape J9/E10 panels; the change magnitude is also small (stdev 0.0157). (3) The narrow
  contingencies change has the same MDE and half its rows are flat zero. Signing anyway would burn the one-thesis slot
  on a near-certain INCONCLUSIVE regardless of truth, which is exactly what rule 11 forbids. The thesis is NOT dropped:
  LESSON 23 and the T-032 next-line pre-authorize moving to a faster design, and a large provisions increase as a
  discrete loss-recognition DISCLOSURE (dated at the DFP delivery, tested on a short horizon) is the economically
  cleaner read of the same thesis -- a big new provision IS the bad-news disclosure the market underweights. The 21-day
  grid reached MDE 0.10 and a monthly event grid 0.05 (README), inside the real-effect band. This stays ONE thesis in
  flight (J6, a design pivot, not a new thesis; constraint 4 holds) and is not tuning after a result (rule 7): no return
  was joined, the power check is a pre-registration gate that redirects the design before any data join. NEXT: characterize
  the discrete-event J6 (large-increase events, delivery-date timing from DT_RECEB, per-event short-horizon panel) and run
  the power check on THAT panel before any PREREG. Step stays signal-side only: no return joined, no fish.score, no ledger
  row (J6 has none), no holdout opened, no frozen artifact edited (characterize_events.py mtime unchanged, sha256 49d0f851
  stands). Files: BASE/j6/build_power_panel.py, BASE/j6/power_panel.csv, BASE/j6/POWER-GATE.md,
  quant-harness/research/power/J6_level.{txt,json}, J6_change.{txt,json}, J6_change_narrow.{txt,json},
  research/power/README.md (J6 addendum), research/TASKS.md (T-032), research/DECISIONS-LOG.md (D-125).


- D-126 (agent, by delegation, 2026-12-01) J6 DISCRETE-EVENT power gate and the decision to advance to a
  pre-registration (T-032 next step, AGENTS rule 11, LESSON 23, the D-125 pivot). Characterized the discrete-event J6
  signal side (j6/characterize_discrete_events.py, record j6/discrete_event_set.json): one delivery per (root, DFP
  reference year), the frozen panel_j6 change measure, dated at the DFP DT_RECEB, 644 scoreable deliveries in
  2023-01..2025-11 (where a 21-day forward window fits the b1 price coverage). The change is small and near-symmetric
  (median +0.0002, stdev 0.0251, 349 up / 263 down), and the deliveries cluster hard in the filing season (418 of 644
  in March). Candidate large-increase thresholds clear the 50-event floor only at 0.005 (123 treated) and 0.01 (79
  treated); the threshold is NOT frozen. Built the treatment-and-control company-month power panel at the 0.01
  candidate (the I1/D3/B1b shape, every root in every month so the company-block permutation is fully populated, 64
  roots x 36 months, 79 treated) and ran lib/power.py profile 21d: MDE 0.06 (binary treated), 0.08 (continuous
  magnitude). DECISION (protect the evidence): ADVANCE J6 to the pre-registration step; do NOT drop and do NOT sign
  this run. Reasons: (1) the discrete-event design clears the power gate far better than the 12-month version (0.06-0.08
  vs 0.12-0.20) and is the strongest 21-day design of the arc (prior best signable was I10 at 0.10); LESSON 23
  pre-authorized exactly this short-horizon pivot. (2) The MDE sits at the TOP edge of the 0.03-0.08 published-effect
  band and is OPTIMISTIC: the March clustering makes the 21-day windows overlap, violating power.py's per-period
  independence, so the honest MDE is toward 0.08-0.10; only ~6-9 of the 36 months carry a treated cell. (3) The
  harness's own 21-day event studies (I1, I12, D3, E14, B1, B1b) realized |rho| 0.01-0.05 and ended FAIL/INCONCLUSIVE,
  a prior that sits below this MDE -- but those were ambiguous or routine disclosures, while a large new provision is
  unambiguous bad news (a booked future cash outflow), so J6's plausible effect is not clearly below the MDE. (4)
  Advancing to a PREREG + search run does NOT open the one-shot holdout (it opens only for a survivor), so the scarcest
  evidence stays locked; the only cost is one future ledger try. Not a new thesis (constraint 4 holds): this is J6's
  design finalization. Not tuning after a result (rule 7): no return joined, the power check is a pre-registration gate
  that shapes the design before any data join. The sign/drop call is RE-GATED at the PREREG step by rule 11: rerun
  lib/power.py on the final frozen panel, run lib/ledger_bar.py, and state the realized-21-day-effect prior (0.01-0.05)
  in the PREREG before the signature. Step stays signal-side only: no return joined, no fish.score, no ledger row (J6
  has none), no holdout opened, no frozen artifact edited (characterize_events.py mtime unchanged, sha256 49d0f851
  stands). Files: BASE/j6/characterize_discrete_events.py, BASE/j6/discrete_event_set.json,
  BASE/j6/power_panel_discrete.csv, BASE/j6/DISCRETE-POWER-GATE.md,
  quant-harness/research/power/J6_discrete_treated_thr010.{txt,json}, J6_discrete_mag_thr010.{txt,json},
  research/power/README.md (J6 discrete addendum), research/TASKS.md (T-032), research/DECISIONS-LOG.md (D-126).


- D-127 (agent, by delegation, 2026-12-01) DRAFT the discrete-event J6 pre-registration (T-032 next step, the
  D-126 advance). Wrote BASE/PREREG-J6-provisions-increase-event.DRAFT.md from templates/PREREG.md, modeled on the
  D3 discrete-event PREREG (the closest sibling: binary treated-and-control company-month panel, 21-day horizon,
  negated signal). DECISION (protect the evidence): produce an UNSIGNED draft and do not sign this run. Reasons:
  (1) rule 11 requires a re-gate before the signature (rebuild the final frozen panel at the pinned threshold,
  rerun lib/power.py on it, run lib/ledger_bar.py, state the realized 21-day prior), and that re-gate has not run.
  (2) The file name carries the .DRAFT.md suffix and a STATUS block, so a reader cannot mistake it for a frozen
  sibling. The signing step renames it to the canonical PREREG-J6-provisions-increase-event.md and writes the
  .signature only after the re-gate. (3) The step stays signal-side, so no return was joined, fish.score did not
  run, the ledger gained no J6 row, and the holdout stayed locked. Deferred the three pins in the draft, as D-126
  mandated: the large-increase threshold (0.005 vs 0.01), the sign (one-sided negated vs two-sided), and broad
  total 2.01.06+2.02.04 vs narrow FPTC contingencies. Fixed the operational long-only read as an AVOIDANCE book
  (hold the effective universe minus the just-disclosed treated names, compared with the equal-weight universe and
  BOVA11, net of a 1% round trip and the tax on a gain, LESSON 10). J6 is the first PREREG to carry the
  post-2026-11-28 Operational-read section of the template. Verified every signal-side spec claim against the code
  before writing (characterize_discrete_events.py sha256 be47d8c9, the frozen panel_j6 measure it imports from
  characterize_events, the bank/insurer layout guard, assets>0, the 2 invalid-assets drops, and the referenced
  input paths j9/events_j9.csv, j9/20261109_cad_cia_aberta.csv, b1/px_acn.parquet, b2/px_acn_holdout.parquet,
  b1/score_b1.py, and the fish.score signature). This is not a new thesis (constraint 4 holds). It is the J6 design
  finalization. This is not tuning after a result (rule 7), because no return was joined. No frozen artifact was
  edited (characterize_discrete_events.py mtime unchanged, sha256 be47d8c9 stands; no .signature written). Files:
  BASE/PREREG-J6-provisions-increase-event.DRAFT.md, research/TASKS.md (T-032), research/DECISIONS-LOG.md (D-127),
  ~/.local/state/quant-harness/THESIS-DRAIN.md.

- D-128 (agent, by delegation, 2026-12-01) J6 rule-11 power RE-GATE and the decision to DROP, not sign (T-032
  next step, AGENTS rule 11, LESSON 23). The D-127 draft left the threshold open between 0.005 and 0.01. The
  re-gate pins it to the design's MOST POWERFUL admissible value (0.005: 123 treated, 90 roots), so the call rests
  on the best case, and re-runs lib/power.py there. Built the 0.005 panel with j6/build_power_panel_thr.py (reuses
  the frozen characterize_discrete_events measure and delivery enumeration, does not edit it; 90 roots x 36 months
  = 3240 cells, 123 treated, 0 folds, reproduces the discrete_event_set.json 0.005 line). Power at 0.005 (profile
  21d, bar 0.01, 100 sims, 999 perms, seed 11): MDE 0.06 (treated), 0.06 (mag). Against the D-126 0.01 panel (MDE
  0.06 treated, 0.08 mag), lowering the threshold added 44 treated events and 26 roots but did NOT lower the
  binary-event MDE below 0.06, because the extra deliveries pile into the same filing-season weeks: at 0.005, 28
  of 123 treated fall inside one 21-calendar-day window (21 of 79 at 0.01), so they add almost no effective
  independent periods. lib/ledger_bar.py on fishing/ledger.csv: 156 tries in 17 families, so the real PASS bar is
  p_block < 0.0028 (alpha 0.05 / 18), stricter than the 0.01 the power ran on; a stricter bar pushes the MDE above
  0.06. The honest MDE is therefore 0.06 optimistic, 0.08-0.10 after the clustering, higher at the 0.0028 bar. The
  plausible effect sits at or below 0.05: no 21-day test in the arc (I1, I12, D3, E14, B1, B1b) produced a
  correctly-signed |rho| above about 0.05, and the draft's own benign-outcome-ambiguity limit biases a single
  provisions increase toward the null even when it is large. DECISION (protect the evidence): DROP J6 at the power
  re-gate; do NOT sign. Reasons: (1) rule 11 blocks signing a thesis whose plausible effect is below the MDE, and
  it is below at every admissible configuration; (2) LESSON 23's design levers are exhausted (the discrete
  short-horizon pivot was already the fix for the 12-month level trait; a lower threshold adds only clustered,
  non-independent events; the horizon cannot shorten cleanly; dates and universe are fixed by the 2023-2025 DFP
  seasons of the J9 universe); (3) signing would spend the one-thesis slot and a future ledger try on a test that
  ends INCONCLUSIVE/FAIL whatever the truth, and a knife-edge p near the 0.0028 bar would invite the LESSON 21
  post-freeze-filter trap. Both J6 designs now fail the power gate: the 12-month level (D-125) and the
  discrete-event increase (this). No return was joined (not tuning after a result, rule 7), no fish.score ran, the
  ledger gained no J6 row, the one-shot holdout stayed locked, and no frozen artifact was edited
  (characterize_discrete_events.py sha256 be47d8c9 and characterize_events.py sha256 49d0f851 stand; no .signature
  written). The draft is marked DROPPED and keeps its .DRAFT.md name (never renamed to the canonical PREREG). The
  one-thesis slot is now FREE; the next worker may pick a new P-001 thesis. Following the E2/E13/I6 convention, a
  thesis dropped before any search gets no research/INDEX.md row. Files: BASE/j6/REGATE.md,
  BASE/j6/build_power_panel_thr.py, BASE/j6/power_panel_discrete_thr005.csv,
  BASE/PREREG-J6-provisions-increase-event.DRAFT.md (STATUS -> DROPPED),
  research/power/J6_discrete_treated_thr005.{txt,json}, J6_discrete_mag_thr005.{txt,json}, J6_ledger_bar.json,
  research/TASKS.md (T-032), research/DECISIONS-LOG.md (D-128), ~/.local/state/quant-harness/THESIS-DRAIN.md.

## 2026-12-02

- D-129 (agent, by delegation, 2026-12-02) P-001 next-thesis pick: M6, the fund short book, opened as T-033 to fill
  the one-thesis slot freed when T-032 (J6) was DROPPED at the rule-11 power re-gate on 2026-12-01 (D-128). No scored
  agent task is ready: T-005 and T-030 are owner operator; T-028 is owner operator; T-008, T-009 and T-026 are
  blocked until 2027-01-15; T-029 is queued behind the slot. So P-001 is the ready task, and its rule is to pick one
  new idea when the slot is free.
  The pick, by the two P-001 criteria (clearest mechanism, cheapest clean data) read against the arc's accumulated
  failure modes:
  1. The cheap-data ideas are no longer viable. Every untested on-disk idea is a slow 12-month cross-sectional trait
     (E3, E4, E6, E9, the FRE-* ratios). LESSON 23 / rule 11 now BLOCK signing any such trait: the 12-month J9 grid
     MDE is 0.15-0.20, above the 0.03-0.08 plausible band, and J6 just died there twice this week (the level at MDE
     0.20, D-125; the discrete DFP-delivery increase at 0.06-0.10 after March filing-season clustering collapsed the
     effective sample, D-126/D-128). The dense, non-clustered on-disk EVENTS are exhausted (E14, I1, I10, I12, D3,
     B1b). So a cheap-data pick would be a certain power-gate drop that protects no evidence and wastes the slot.
  2. M6 is the clearest remaining mechanism (the catalog's named best new mechanism, top-15 rank 4, D-085) AND the
     only remaining idea with a power profile that could clear rule 11: it is a within-issuer positioning FLOW that
     reveals on its own ~90-day-lagged date, not a slow persistent level and not a March-clustered filing event.
     Economic story: a rising aggregate fund short book (shares funds owe under "Obrigações por ações e outros TVM
     recebidos em empréstimo", over shares outstanding) is informed negative positioning the market underweights, so
     the issuer earns a lower forward total return. Honest central risk, to pin in the PREREG: staleness at the
     90-day reveal.
  3. The only blocker was ever "data not on disk", and that blocker is NOT an operator hard stop. Verified this run
     (C-012): the data is open CVM data (cda_fi_YYYYMM.zip under dados.cvm.gov.br/dados/FI/DOC/CDA/DADOS/ plus HIST/,
     ~8-23 MB per month), no login, captcha or terms, so hard constraint 5 does not route it to the operator. The
     agent mirrors open CVM data the same way DFP/ITR/IPE/VLMO got on disk. The CKAN API is robots-disallowed
     (binding, keranos/docs/blocked-sources.md), so the mirror must enumerate through the directory-listing HTML.
  4. The catalog's "hardest dating problem" is evidenced tractable, not disqualifying. On-disk archive proof
     (keranos/out/cvm-audit/archive-probe/FINDINGS.md): cda_fi_202508.zip (reference month 2025-08) was FIRST
     published 2025-11-18, ref-month-end + ~79 days, which confirms the real ~90-day confidentiality lag from archive
     evidence (LESSON 2: the on-server Last-Modified is a later bulk rewrite and must NOT be trusted). Date the
     signal at ref-month-end + ~90 days and confirm each entry against the Internet Archive first-capture. The lag
     makes the signal conservative on look-ahead (you trade well after the reference date); it does not make it
     infeasible.
  Why not the alternatives. The slow forensic ratios (E3/E4/E6) are the 0-for-N trait shape and die at the power
  gate (item 1). E9 (net debt/EBITDA) overlaps the done E8/E10 leverage family and has LESSON 9's unbounded
  denominator (D-064). E12/E13 (auditor opinion, going concern) are sparse-null over the 217-root priced universe
  and die at the sub-50 floor (D-063/D-064). The remaining I/J/K/P/R rows are either company-trait families, or need
  a free-text/PDF match (C-068), or need data not on disk; K1 and J10 are CONTAMINATED (already joined with returns,
  so rule 1 / hard constraint 2 forbids a clean prereg). E11 (risco sacado) is a notes disclosure not carried as a
  reliable structured line (D-123).
  Alternative weighed and rejected: surface M6's data mirror to the operator as a hard stop. Rejected because an
  open-data mirror is explicitly NOT in the hard-stop set (paid data, COTAHIST, captcha/login/terms, public writes),
  and AGENTS rule 10 forbids parking a mechanizable decision; the delegation is to decide and continue.
  Scope and one-step cadence: this run does the PICK plus input-verification only, and STOPS (the D-039/D-023
  one-step-per-run discipline, the T-022/B1b "the pick is its own run" precedent). No data was fetched, no return was
  joined, no fish.score ran, the ledger gained no row, the one-shot holdout stayed locked, and no frozen artifact was
  edited. This puts exactly one new thesis in flight (T-033), so the one-thesis rule holds. The next step is a
  bounded CVM FI-CDA probe (mirror one recent month through the directory-list HTML, confirm the short-book BLC
  member is populated for listed issuers on the J9 grid, vet the real publication date), signal side only, on a
  later run. Files: research/TASKS.md (T-033 opened, P-001 and T-032 history updated),
  research/DECISIONS-LOG.md (D-129), ~/.local/state/quant-harness/THESIS-DRAIN.md.

- D-130 (agent, by delegation, 2026-12-02) T-033 feasibility gate: PROCEED. The bounded CVM FI-CDA probe cleared the
  density bar the T-033 next-step set. Evidence (signal side only, no return joined, no fish.score, no PREREG, holdout
  locked): fetched one month `cda_fi_202508.zip` (24.6 MB) through the directory-listing HTML at
  dados.cvm.gov.br/dados/FI/DOC/CDA/DADOS/ (robots read first: Crawl-Delay 10, /api/ disallowed, CDA dir allowed;
  paced at 10 s). The thesis line item exists verbatim: member cda_fi_BLC_4, TP_APLIC = "Obrigações por ações e
  outros TVM recebidos em empréstimo" (shares a fund owes on a borrow = a short), 14,158 rows, 692 funds,
  R$70.0bn total, identified by the CD_ATIVO ticker. It is distinct from the mirror-image "cedidos em empréstimo"
  (shares lent out, still long). Coverage over the J9 grid in this single month: 176 of 217 roots (81%), far above
  the sub-50-event floor the sparse theses (E12/E13) died at. Top short books are PETR4/VALE3/ABEV3/ELET3/VIVT3/BRFS3,
  verified against the J9 ticker map — the largest, most-shorted large caps, so the ranking is sane.
  Decision rule (protect the evidence): PROCEED does not join returns, does not open the one-shot holdout, and does
  not sign a PREREG; it only continues the signal-side build. DROP would discard a viable thesis on no evidence of
  sparsity — the data is dense, not sparse. So the gate's own rule ("if dense enough, proceed; if sparse, DROP")
  returns PROCEED. The dating caveat (LESSON 2) is evidenced tractable, not disqualifying: the served Last-Modified
  (2026-08-29) is the bulk rewrite, and the real first-pub 2025-11-18 (archive-probe) stands. Still ONE thesis in
  flight (T-033 feasibility advance, not a new thesis). Scope / one-step cadence: this run did the probe plus the
  verdict and STOPS; the full per-month mirror + characterize + power gate is the next run. Record:
  keranos/out/nowcast-spike/m6/FEASIBILITY.md (+ probe_cda.py, density_exact.py, PROBE-RESULT.json,
  DENSITY-EXACT.json, cda-cache/cda_fi_202508.zip). Files: research/TASKS.md (T-033 progress + next),
  research/DECISIONS-LOG.md (D-130), ~/.local/state/quant-harness/THESIS-DRAIN.md.


- D-131 (agent, by delegation, 2026-12-02) T-033 step 1: the full CDA monthly mirror over the J9 search window
  (the T-033 next-step, D-130 PROCEED). Signal side only: no return joined, no fish.score, no PREREG, the one-shot
  holdout stayed locked, no frozen artifact edited. Mirrored 43 monthly CVM fund-portfolio (CDA) zips, 2023-01 ..
  2026-07 (42 downloaded this run + 2025-08 cached from the probe), through the directory-listing HTML at
  dados.cvm.gov.br/dados/FI/DOC/CDA/DADOS/ (robots read first: Crawl-Delay 10, /api/ disallowed, CDA dir allowed;
  every request paced at 10 s), into BASE/m6/cda-cache/ (1.0 GB). Each file opens as a zip and carries its
  cda_fi_BLC_4_YYYYMM.csv short-book member (a success-path check, C-050): 0 missing, 0 bad zips.
  DECISION (what range to mirror, protect the evidence): mirror every reference month whose archive-dated
  availability (ref-end + 90 d) falls inside the J9 price window, plus the 3-month-change lookback, and NOTHING
  beyond it. The J9 grid (j9/events_j9.csv) rebalances on 10 dates 2023-11-30 .. 2025-10-17 with 12-month forward
  windows (exits to 2026-10). Lower bound 2023-01: the earliest monthly file in DADOS/, which gives the 3-month
  lookback before the earliest usable short book (reference month 2023-08, availability 2023-11-29, the one the
  first rebalance can read). Upper bound 2026-07: its reveal is 2026-10-29, the last reference month whose forward
  window still fits the b1 prices; the listing's 2026-08 .. 2026-11 (reveal 2026-11-29 .. 2027-03-02) are after the
  prices end and are excluded on purpose, not fetched. HIST/ (pre-2023 yearly merged files) is NOT fetched: it is
  the holdout-window source (control card: holdout prices 2015-2022), and it is deferred until the survivors are
  frozen and the holdout is built. Fetching it now is signal-side and allowed, but it is out of scope for the J9
  search window this step targets, and mirroring it early buys nothing a non-survivor would use.
  DATING (LESSON 2): the mirror records the served Last-Modified and the listing time only to show they are LATER
  bulk-rewrite dates, never the publication date. The evidence is clean across the whole set: a single bulk-rewrite
  day, 2026-02-18, stamped the entire 2024 block, and the latest weekly rewrite, 2026-11-28, re-stamped every recent
  month. The availability column is reference-month-end + 90 days, not the archive-observed 79 days (the one anchor:
  cda_fi_202508.zip first published 2025-11-18, ref-end + 79 d, first-pub 13.8 MB vs today's 24.6 MB rewrite). 90 is
  the conservative choice: it dates availability LATER than the proof, so the later build never claims a short book
  earlier than it existed. The PREREG dating section must confirm each used month against the Internet Archive
  first-capture and take the LATEST observed lag before any join.
  Not a new thesis (constraint 4 holds): this is T-033's signal-side build, step 1 of the one already in flight.
  Not tuning after a result (rule 7): no return was joined. The mirror is an agent task, not an operator hard stop:
  open CVM data, no login, captcha, terms page or paid/COTAHIST download (hard constraint 5 does not apply), decided
  at D-129/D-130. Scope / one-step cadence: this run did step 1 (the mirror) and STOPS; step 2 (parse + per-issuer
  aggregate + 3-month change) is the next run. Files: keranos/out/nowcast-spike/m6/MIRROR.md, mirror_cda.py,
  MIRROR-RESULT.json, cda-cache/cda_fi_{202301..202607}.zip (43 files), research/TASKS.md (T-033 run-3 progress +
  advanced next), research/DECISIONS-LOG.md (D-131), ~/.local/state/quant-harness/THESIS-DRAIN.md.


- D-132 (agent, by delegation, 2026-12-02) T-033 step 2: parse the BLC_4 short-book member of every mirrored
  month and build the per-issuer short-book aggregate + its 3-month change (the T-033 next-step, after D-131).
  Signal side only: no return joined, no fish.score, no PREREG, the one-shot holdout stayed locked, no frozen
  artifact edited. Script build_shortbook.py, panel shortbook_panel.csv (9,331 rows = 217 J9 roots x 43 months),
  record BUILD-SHORTBOOK.json + SHORTBOOK.md. Summed, per listed issuer (J9 root), the short position
  TP_APLIC = "Obrigações por ações e outros TVM recebidos em empréstimo" over all funds and all equity share
  classes, normalized over shares outstanding, keyed by availability = ref-end + 90 d.
  DECISION (the exact construction; protect the evidence by reusing the J9 primitives, not re-deriving):
  (1) aggregate over ALL share classes of the root (CYRE3 + CYRE4 into one CYRE root), because the thesis is
  "summed over all funds per listed issuer"; the ticker->root map is the J9 grid map union the FCA 2026
  valores-mobiliarios equity classes (272 tickers; 36 roots multi-class; 16 roots absent from FCA fall back to
  the grid ticker). (2) Normalize over shares outstanding, the thesis primary, using FRE capital_social
  Quantidade_Total_Acoes (units) via the SAME selection build_events_j9.load_fre_counts trusts as the unit
  ground truth (all 217 roots covered); the market-cap-normalized value is the named FALLBACK and is NOT built
  this step, because a clean point-in-time monthly market cap needs a corporate-action-adjusted monthly price and
  building it in a hurry risks a look-ahead error (LESSON 2 / 6) — the primary is full, so the fallback is a real
  backup, deferred to the build the PREREG fixes. (3) Point-in-time denominator = the latest FRE count whose
  reference date is on or before the availability date, never a future-referenced count. (4) A J9 root with no
  short rows in a month is an observed zero short book (1,497 root-months), not missing. (5) The 3-month change is
  short_frac(M) - short_frac(M-3) by calendar reference month, starting 2023-04. (6) The scored primary (level vs
  3-month change), its sign, and the broad-vs-narrow decision stay DEFERRED to the PREREG (the J6 / E-family
  precedent): this step builds the candidate measures, it does not pick the one that joins a return.
  DATA-QUALITY (flag, do not fix, no result in view): 9,288 of 9,331 rows are frac_quality=ok. 39 rows are
  no_denominator (3 roots whose earliest FRE reference is after early-2023 availability), left blank not zero
  (LESSON 22). 4 rows are impossible_gt_1 (short shares above shares outstanding), all the short book and the FRE
  count split across a corporate action (LESSON 6): the clear case is BHIA (33041260), a ~17:1 reverse split in
  2023 (FRE 1.60 bn -> 95 M shares), short_frac 1.46 in 2023-10/11. The PREREG must pin the split-aligned share
  basis and a concentration axis must check the measure does not rest on these. The 2023-12 fund-"classe" reform
  renamed the fund-id column (CNPJ_FUNDO -> CNPJ_FUNDO_CLASSE); the parser reads whichever header is present, so
  n_funds is correct across the whole set (578-747 reporting funds, a roughly flat universe, so the growing-
  reporting-universe confound is mild but still a characterize-step check). Unmapped short value is about a third
  each month, correctly short interest on non-J9 issuers.
  Not a new thesis (constraint 4 holds): T-033's signal-side build, step 2 of the one already in flight. Not
  tuning after a result (rule 7): no return joined. Scope / one-step cadence: this run did step 2 and STOPS; step
  3 (characterize between- vs within-issuer variance + overlap with B1/B1b insider flow and the M5 fund long book,
  LESSONS 12/15, D-099) is the next run, then step 4 (lib/power.py at the 0.01 bar before any PREREG, rule 11).
  Files: keranos/out/nowcast-spike/m6/SHORTBOOK.md, build_shortbook.py, shortbook_panel.csv, BUILD-SHORTBOOK.json,
  research/TASKS.md (T-033 run-4 progress + advanced next), research/DECISIONS-LOG.md (D-132),
  ~/.local/state/quant-harness/THESIS-DRAIN.md.


- D-133 (agent, by delegation, 2026-12-02) T-033 step 3: characterize the fund short-book signal shape (the
  T-033 next-step, after D-132). Signal side only: no return joined, no fish.score, no PREREG, the one-shot
  holdout stayed locked, no frozen artifact edited. Script characterize_shortbook.py, record
  characterize_shortbook.json + CHARACTERIZE.md. It reuses build_shortbook.py (universe, ticker->root map,
  shares-outstanding selection, 90-day lag) and reads only the signal: the panel, a fund long book built from
  the same CDA files, and the B1 npr / B1b flag SIGNAL columns. The B1b return columns (r_stock, r_bova,
  abnormal) are never read.
  DECISION (the characterization design; protect the evidence by measuring the panel structure before any join,
  never after): (1) the 12-month-grid-trait death test (LESSONS 12/15) runs as a one-way ANOVA grouping each
  measure by issuer root: short_frac LEVEL between-company share 0.305, short_frac_3mchg 0.0007. (2) the ~90-day
  staleness read (the thesis's named central risk) runs as the lag-1/2/3/6-month autocorrelation of the level
  (0.877 / 0.811 / 0.688 / 0.384). (3) the D-099 distinctness read is MEASURED on shared (root, month) keys
  against a fund long book (M5 proxy = TP_APLIC "Ações" from the same BLC_4 files, since M5 is not built as a
  test) and the B1 / B1b insider signal, not assumed from the catalog. (4) the fund long book is computed in
  house from the already-mirrored files rather than deferred, because it is the same parse and the cheapest way
  to answer the M5-overlap question this step owes. (5) the share-class suspect JBSS32 is verified, not assumed
  (C-012): DS_ATIVO "JBS N.V. DR2" / ISIN BRJBSSBDR002 proves it is a BDR of the foreign JBS N.V. holding, a
  different issuer from the J9 JBS S.A. root, so correctly unmapped and flagged, not folded in.
  FINDINGS (signal side, no result in view): the level is not a pure company trait (70% within-company variance,
  against the dead E-family's ~78% BETWEEN-company) and is persistent (a 90-day-old book predicts the current one
  at lag-3 0.69), so the staleness risk is mild and the company-block null is the right null (LESSON 3). The
  3-month change is an almost pure within-company flow (0.0007 between), the timing-signal candidate. The signal
  is distinct from the fund long book (Spearman 0.107), the B1 insider ratio (-0.027) and the B1b insider flag
  (point-biserial -0.002). NEW HAZARD, flag not fix (rule 7): the aggregate level is flat (not inflated by the
  growing reporting universe), but per root the 3-month change in short_frac is rank-correlated 0.428 with the
  3-month change in the number of reporting funds, so the change is partly a reporting-coverage artifact; the
  PREREG must neutralize it (a fixed reporting-fund panel, a per-fund normalization, or a control), never after a
  join. This joins the known step-2 hazard (the corporate-action share basis, the 4 impossible_gt_1 rows).
  Not a new thesis (constraint 4 holds): T-033's signal-side build, step 3 of the one already in flight. Not
  tuning after a result (rule 7): no return joined. Scope / one-step cadence: this run did step 3 and STOPS; step
  4 (lib/power.py at the 0.01 bar before any PREREG, rule 11, on the reveal-aligned panel for both the level and
  the change) is the next run. If the plausible effect clears the MDE the PREREG gets written with both hazards
  pinned; if not, the thesis is dropped at the power gate (the J6 precedent, D-128), the bar is never lowered.
  Files: keranos/out/nowcast-spike/m6/CHARACTERIZE.md, characterize_shortbook.py, characterize_shortbook.json,
  research/TASKS.md (T-033 run-5 progress + advanced next), research/DECISIONS-LOG.md (D-133),
  ~/.local/state/quant-harness/THESIS-DRAIN.md.


- D-134 (agent, by delegation, 2026-12-02) T-033 step 4: the fund short-book power gate, and the DROP of M6
  (the T-033 next-step after D-133). Signal side only: no return joined, no fish.score, no PREREG signed, the
  one-shot holdout stayed locked, no frozen artifact edited. Panel m6/power_panel.csv built by
  m6/build_power_panel.py: the short-book signal scored AS IT WOULD BE SCORED on the J9 grid, each (root, J9
  rebalance date) cell taking the root's latest reading whose availability date (ref-end + ~90 days) is on or
  before that date, reveal-aligned point-in-time. 1879 grid rows (217 roots x 10 J9 dates), 1877 cells carry a
  signal. Tool lib/power.py, profile 12m, bar 0.01, 100 sims, 999 perms, rho grid 0.03..0.25. Output
  research/power/M6_level.* and M6_change.*.
  DECISION (protect the evidence: apply the pre-registered power rule, do not lower the bar, do not extend the
  test after the result): run power on BOTH candidates the step-4 plan named, the short_frac level and the
  short_frac_3mchg change. MDE at 80% power: level 0.20, change 0.10. One hygiene choice fixed BEFORE the power
  read (not after a result): a cell contributes a signal only when frac_quality == "ok", so the 4
  impossible_gt_1 corporate-action rows (LESSON 6, the BHIA reverse split) and the no_denominator rows are
  unknown not zero (LESSON 22); this matches the step-2/3 hazard flags and is pinned the same way a PREREG would.
  VERDICT: neither candidate clears rule 11 on the 12-month grid. The level 0.20 is the grid ceiling (E8,
  J6-level), a near-pure company ranking with lag-1 persistence 0.877, no plausible effect near 0.20. The change
  0.10 is the lowest change-MDE of any thesis so far (J6 was 0.12, helped because the short book updates monthly
  so the reveal-aligned change is genuinely different at each of the 10 dates, not piecewise-constant), but 0.10
  still sits above the 0.03-0.08 band of published factor effects (research/power/README), and it is optimistic:
  the ten 12-month forward windows overlap heavily, so the effective independent sample is near 217 names by 2
  to 3 non-overlapping years and the true MDE sits higher. The drop is not a knife-edge. Do NOT sign a 12-month
  PREREG. This is the E10 / J9 / J6-level pattern (LESSON 23).
  DROP M6 at the power gate. The frozen step-4 plan (D-133) pre-committed to the drop before the number was
  seen, so this honours a pre-registered rule, not a reaction to a disappointing result (rule 7). The one-shot
  holdout never opened (hard constraint 1). The reveal-timing short-horizon reading M6 was picked for (D-129) is
  NOT pursued: it would need daily prices on ~40 monthly reveal dates for 217 names (a short-horizon panel not on
  disk, likely an operator COTAHIST download), and the mechanism is thin because the book reveals ~90 days after
  it was formed, so a short-horizon reaction is to 90-day-old information; extending M6 to a new grid and price
  panel after seeing the 12-month result is the post-hoc test extension rule 7 guards against.
  Not tuning after a result (rule 7): no return was ever joined; the power read uses only earlier panels' return
  noise. The one-thesis slot (constraint 4) is now FREE. The slow 12-month cross-sectional avenue is exhausted:
  D-129 recorded M6 as the last catalog idea with a power profile that could clear rule 11, and it did not. The
  next ready agent task is the P-001 idea queue; a next run must confront the D-129 exhaustion finding, and if no
  remaining idea has a clearing power profile that is a strategic finding for the operator (logged, not a silent
  halt), never a lowered bar.
  Files: keranos/out/nowcast-spike/m6/POWER-GATE.md, build_power_panel.py, power_panel.csv,
  research/power/M6_level.{json,txt}, research/power/M6_change.{json,txt},
  research/TASKS.md (T-033 run-6 progress + status dropped), research/DECISIONS-LOG.md (D-134),
  ~/.local/state/quant-harness/THESIS-DRAIN.md.


- D-135 (operator decision, recorded by agent, 2026-12-04) APPROVE Option B in `research/DECISION-SEARCH-HISTORY.md`:
  expand the search sample for NEW theses to `2015-01..2020-12` plus `2023-01..2025-12` (~27 rebalance dates on the
  12-month grid, MDE ~0.12) while keeping `2021-01..2022-12` locked as the one-shot holdout. Driven by D-134
  (exhaustion of the slow 12-month catalog on the 9-date 2023-2025 grid at the rule-11 power gate). Updated
  `protocol/SEARCH-PROTOCOL.md`, `AGENTS.md`, `LESSONS.md` (LESSON 24), `research/DECISION-SEARCH-HISTORY.md`, and
  `lib/fish.py` (enforcing `SEARCH_FIRST_MONTH = "2015-01"` and rejecting `2021-01..2022-12`). No frozen PREREG,
  ledger row, or prior holdout read changes. Because the `keranos/out/nowcast-spike/` data tree lives on the primary
  worker Mac (not this secondary Mac), the file-level split (re-hashing `2021-2022` MANIFEST and rebuilding the J9
  grid back to 2015) is queued as `T-034` (`status: ready | owner: agent`).

- D-136 (operator decision, recorded by agent, 2026-12-04) ADOPT AGENTS rule 12 for unstructured-text / LLM-extracted
  CVM signals and queue `T-035` (method/infra, signal-side only, no return join). Any LLM reading historical CVM
  documents (AGDEB convocação/ata, Fato Relevante, DFP footnotes) must receive entity- and date-masked text (company
  name, ticker, CNPJ, subsidiary names, and calendar dates stripped) under a pre-join frozen model ID + prompt + schema
  (`sha256` snapshot), verified by a 20-sample prompt leak audit in `axes/lookahead.md`. Updated `AGENTS.md` (rule 12),
  `templates/PREREG.md`, `axes/lookahead.md`, and `research/TASKS.md` (`T-035` + updated `P-001` slot status).
  Hard stops preserved untouched: `T-028` (manual B3 COTAHIST download with CAPTCHA) and `T-030` (debenture prices:
  paid ANBIMA Feed or unverified `debentures.com.br` terms) remain on `owner: operator`.
