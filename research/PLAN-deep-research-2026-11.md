# Plan: deep research on a few small listed companies (decided 2026-11-10)

## Decision

After J9 came back INCONCLUSIVE, the owner chose the path that the literature gives a solo investor (2026-11-10,
"ok entao vamos por esse caminho"): low cost and tax with discipline, niches too small for funds, and deep research
on a few names. This changes the gate of 2026-11-09, which opened agent reading of filings only after a J9 PASS.
The J9 forward read in 2027-01 and the F1 re-run in 2027-01 stay as they are.

Evidence behind the choice (metaxon scout 2026-11-10, secondary): most individual stock pickers lose to the index
(Barber and Odean 2000). Concentrated individuals with an information edge in local, non-index stocks do better, with
more risk (Ivkovic, Sialm and Weisbenner 2008). Fund managers' best ideas beat the market by about 3-4.5% a year, more
in illiquid names (Anton, Cohen and Polk). A realistic target for this path is a few points a year over the index on
the money it covers.

## Structure

1. **Core (most of the money):** a low-cost index or Treasury position. No research. The owner sets the split.
2. **Satellite:** at most 5 positions at a time, from the research below. Long or avoid only: B3 puts are short-dated
   and borrow is expensive, so no short positions.

## The research loop

1. **Universe.** Listed non-financial companies with a market value of R$ 100 mi to R$ 3 bi and a mean daily traded
   value of R$ 200 mil to R$ 5 mi over the last 63 sessions. Too small for most funds, large enough for one person.
2. **Exclude (keranos joins, the part bureaus do not sell per group).** Drop a company when any of these holds:
   top quintile of J9 (group federal tax debt in collection over assets), a CEIS or CNEP sanction on any group root,
   a group company in judicial recovery, a qualified or going-concern audit opinion, a private capital increase or a
   reverse split in the last 12 months.
3. **Shortlist by a frozen rule.** Rank the rest by a plain value-and-quality score (earnings yield on enterprise
   value, free cash flow, leverage), written down before the ranking runs. Take the top 15.
4. **Read.** An agent reads the filings of the shortlist (DFP/ITR notes, FRE related parties and controller, fatos
   relevantes, atas) together with the keranos data (PGFN, public contracts, sanctions, court records). One dossier
   per company, in a fixed template: business, five years of numbers, group map, red flags, a value range, three
   claims that would make the thesis wrong, the catalyst, the downside.
5. **Decide and record.** Each dossier ends in BUY, AVOID or WATCH, with the date, the price and the expected 12-month
   range. The record is hashed before any outcome exists (the thesis ledger).
6. **Score after 12 months.** BUY names against SMAL11, and against a control: the whole shortlist held equally
   weighted (what the screen alone would buy), plus the AVOID names. The question is whether the reading adds value
   over the screen alone. After 20 to 30 recorded theses, the ledger answers it.

## Limits fixed now

- Personal use only. Habitual publication of analysis on listed companies needs CNPI (Resolucao CVM 20).
- No result exists before 12 months. A few theses cannot separate skill from luck. The ledger counts, it does not
  prove.
- The owner decides any money: the core/satellite split, position sizes, and each trade.

## First step

Build the universe and the exclusion flags as of the latest data on disk (prices to 2026-11-04, ITR 2026, FRE 2026,
PGFN 2026_trimestre_03, CVM CAD 2026-11-09). Output: one table with size, liquidity, each exclusion flag and its
source, in `keranos/out/deep-research/`.
