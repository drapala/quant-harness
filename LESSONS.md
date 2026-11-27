# Lessons (2026-11-04 onward)

Each lesson names the evidence and the rule in AGENTS.md that enforces it.

## 1. A public series about volume is already in the price (rule 7)

CCEE electricity per plant tracks reported industrial volume well (A2 gate 1, Spearman 0.64, 18 companies). The
surprise at the results date does not move the stock (A2b and pooled gate 2, rho -0.004 over 129 events). The market
learns volume from production reports and previews first. Single series that analysts can read (ANATEL, ANS, ANAC,
ANP) are in the same class.

## 2. A schedule is not a publication date (rule 2)

A2c used P = month end + 33 days, taken from the 2024-25 CKAN schedule. In 2023 the same CCEE table was only in the
InfoMercado files, 37 to 59 days after month end (Internet Archive captures, xlsx and PDF dates). The trade bought
before the data existed in 19 of 22 dated months. At the evidenced dates, the PASS became a FAIL (rho 0.116 to 0.082).
A blind replication matched the code bit for bit, so only a dating check could find this.

## 3. A persistent signal breaks the usual permutation test (rule 3)

A YoY growth rate has a lag-1 autocorrelation near 0.6 inside a company. Shuffling it inside each month treats 439
company-months as 439 independent draws. The valid company-block p was 0.011, not 0.008, and the firm means carried
most of the correlation (19 points, rho 0.64 between firm means). Test the within-company part on its own.

## 4. An effect that does not depend on the event date is not an event effect (rule 2)

A2c gave the same correlation when the window ended 60 days before the data existed. Always plot the result against
the event date. A real reaction peaks at the real date.

## 5. The first companies extracted are the easy ones (rule 7)

A1 read Spearman 0.41 on the first 7 homebuilders and 0.265 on all 15 (bar 0.30). Extraction effort selects the
cleanest reporters, and they had the strongest links. Score only the full pre-registered universe.

## 6. Price-only stock returns against a total-return benchmark bias the result (rule 4)

85 of 439 A2c windows held an ex-dividend day or a bonus issue. Two bonus issues (GGBR4 2023-03-22, KLBN11
2024-05-07) stayed under the 15% gap filter. The adjusted result moved from p 0.008 to p 0.013.

## 7. A search is valid only with a holdout it never saw (rule 5)

Checking a search result on the same data always "works". The search route logs every try, freezes survivors, and runs
each survivor once on a locked sample.

## 8. Fresh-context audits find what self-checks miss (rule 6)

The A2c result passed every self-check. Four parallel auditors (code, look-ahead, statistics, blind replication)
and a false-positive evaluator found 9 real issues in one round, 2 of them blocking.

## 9. Check what a "change" in a report field really is (rule 2)

F1 read quota splits as 90% payout cuts, because the CVM yield field is relative to the previous month's NAV per quota.
CVM also reports DY 0 for funds that paid (27-29% of 2025 reports). Together they were 29% of the strongest search
alerts. Before trusting a signal built from a reported ratio, find its base and look at the 20 most extreme values.

## 10. A real effect can still be worth nothing to you (rule 6)

F1 passed search, holdout and audit, and the effect is about 0.5 points over 21 days. Selling after a cut loses money
after the bid-ask spread and the 20% tax on FII capital gains. Price the practical use (costs, taxes, how the operator
really trades) before calling a result alpha.

## 11. Enumerate the regulator's open-data datasets before you download documents (rule 8)

B1 started as a download of 18,836 PDFs from RAD (1.5 s each, two restarts) plus a pdftotext parser. CVM publishes
the same form as open data (`cia_aberta-doc-vlmo`, 2018 onward, weekly, every movement as CSV with the delivery date).
A 27-form cross-check matched the parser row for row. The PDF route cost a day and bought nothing. Before any document
download, list `dados.cvm.gov.br` (and the equivalent portal of the regulator) and open the META file of the dataset.

## 12. When the company-block null and Fama-MacBeth disagree, the signal is a company trait (rule 3)

B1 (insider net buying) and A2c (CCEE YoY) both gave FM p < 0.01 with company-block p > 0.05. In both, some companies
sit at one end of the signal for years and at one end of the return distribution. The cross-section is real, the
event is not. Test the within-company part on its own, and treat a FM-only pass as a company-ranking result, not a
timing signal.

## 13. Two events of one company inside one period collide in a (company, period) key (rule 3)

B2's holdout had two PGFN dumps published four days apart. Rows were keyed by month, `fish.block_p` built dicts on
(company, month), and 207 events vanished from the permutation while the pooled rho kept them: the reported p
belonged to another statistic. Three fresh-context auditors found it; the self-check did not. Key rows by the event
date, and let the scorer refuse duplicate keys (`fish.block_p` now raises).

## 14. A permutation null that changes the sample is off-centre (rule 3)

`fish.block_p` kept a pair only when the donor company had a signal in that period, so permuted samples were smaller
than the observed one and the null mean sat at -0.02 to -0.05. On an unbalanced panel, permute inside strata of
companies that share the same period set (`fish.block_p_stratified`), so every draw scores the same rows. Report
both; the pre-registered rule keeps the one it named.

## 15. Demean by company before you call anything an event (rule 3)

B2 search: pooled Spearman 0.08 with company-block p 0.002, and within-company correlation -0.001. Rotating the
signal in time by any k = 1..10 periods stayed "significant". The whole effect was between companies: groups that
register federal tax debt are the groups that fall. A company-block null is valid for that claim and says nothing
about timing. Run the within-company split and a signal-shift placebo in the search, not only in the audit.

## 16. The first dump of a period needs the prior year's scale file; a "latest X before E" rule has no year (rule 1)

B2 built its ITR asset table from the event years only, so the first dump of the search lost half its events and the
first holdout dump had none. A point-in-time "latest report before the event" always reaches into the year before
the sample. Build scale and group tables from one year earlier than the first event.

## 17. The open-data copy of a form may hold only its last version (rule 2)

The CVM `participacao_sociedade_<year>` file carries one document per company, the last re-presentation, dated at
the re-presentation. 933 of 2,205 B2 search events used a group map dated after the event. The content is the
version held and the date is right for that version, but the flag over-counts and the composition may be later.
A point-in-time group map needs the FRE version history, not the yearly open-data file.


## 18. A sentinel value in open data is a real key for someone (rule 2)

The CVM FRE participacao file writes CNPJ 00000000000000 for a foreign subsidiary (769 rows in 2024). Root 00000000 is
Banco do Brasil. The B2 group map took the first 8 digits, so BB sat in 158 listed groups and its new federal debt,
divided by each group's own assets, ranked the groups by size. That rank "survived" the search (rho 0.08, block p
0.002) and was sent to the holdout. Without it: rho 0.04, block p 0.06, no survivor. Before a join on an identifier,
list the values that are not a valid identifier (repeated digits, bad check digits, a root that belongs to a known
entity) and drop them with a named counter. A pre-registration that says "foreign ones drop out" is a claim to test,
not a fact.

## 19. A hash of a frozen text is worthless without the text (rule 5)

The holdout run stored the sha256 of SURVIVORS.md and the file was edited afterwards, so the text behind the hash was
unrecoverable. The run now copies the bytes it hashed to survivors_snapshots/<sha>.md. Freeze means store, not hash.
## 20. A restated filing has many delivery dates and the first one is the publication date (rule 2)

X2's first code timed entry by the latest version of each ITR. A filing restated after the formation date then set the
entry by a delivery date in the future. The fix times entry by the first delivery date (the minimum DT_RECEB over a
filing's versions) and keeps the latest values. Whether the restated filings stay at all moves the verdict. With the 64
filings restated after F-2 kept at their first delivery date, the corrected primary is company-block p 0.0115, not a
survivor. Dropped, it is 0.0035. This is not LESSON 17. There the open-data file holds only the last version, so the
first date is lost. The CVM ITR index lists every version, so the first delivery date is recoverable. For any event
study on filings that can be restated, date the event from the first delivery and report a sensitivity that drops the
ones restated after the event.

## 21. A filter added to a search test after its result is a spec change after the freeze (rules 1 and 7)

X2's round-1 correction (FIXES-r1.md, finding X-N) added two event-dropping filters to the search code: `|surprise| > 0.5`
and an assets ratio outside [1/20, 20]. Neither is in the frozen DESIGN (sha256 e6e8fa64). Both were written after the
round-1 result. The assets-ratio filter is inert here (0 drops). The `|surprise| > 0.5` filter drops 7 in-sample events,
all quartile tails that the ranking is most sensitive to. The primary p is knife-edge, 0.0115 against a 0.01 bar, so the
verdict rests within the width of a post-freeze filter. A data-hygiene filter is defensible, but adding one after you see
the result is tuning on the same data (rule 7) and a change to a frozen spec (rule 1). Record the filter as a post-freeze
deviation. Keep the DESIGN-literal result unquantified rather than re-run and adopt the better p. Lean on a verdict that
does not rest on the filter (here the X-A company trait, robust to the 7 events). Round 2 of the X2 audit found this
(blind replication). The self-check and FIXES-r1 recorded the filter as a neutral fix, not a deviation.
