# Decision for the operator: the search window is too short (2026-11-28)

Status: DECIDED — Option B approved by operator (2026-12-04, DECISIONS-LOG D-135). Protocol, AGENTS.md, LESSONS.md (24) and lib/fish.py updated; data-machine execution (re-hashing 2021-2022 MANIFEST and rebuilding the J9 grid back to 2015) queued as T-034.

## The problem

Search prices cover 2023-2025 (9 to 10 rebalance dates on the 12-month grid). Prices for 2015-2022 sit in the locked
holdout (`fishing/holdout-data/`, sha256 in MANIFEST.txt). With 9 dates the minimum detectable effect is a
correlation of about 0.15 to 0.20 (research/power/README.md), so almost every slow-trait thesis ends INCONCLUSIVE. The
holdout was already opened four times, each for its own signal: F1 (2017-2022), B2, X2 and E8 (2021-2022, D-095)
(fishing/holdout_results*.csv).

## Options

| Option | What changes | MDE on the 12-month grid | Cost |
|---|---|---|---|
| A. Keep as is | nothing | about 0.15 to 0.20 | most slow-trait theses stay untestable; only short-horizon theses gain |
| B. Split the holdout: search 2015-2020, holdout 2021-2022, forward 2026+ | new theses search on 2015-2025 minus 2021-2022; 2021-2022 stays the one-shot holdout | about 0.12 (about 27 dates; measured 0.12 at 30 dates, power 0.78 at 0.10) | 2015-2020 stops being out-of-sample for every future thesis; E8 and F1 keep their past reads |
| C. Open all of 2015-2022 to search, forward 2026+ only | the holdout becomes the 2026+ forward | a little below 0.12 (about 33 dates; estimate, not run) | no holdout at all before a forward read, which takes a year on the 12-month grid |

## Recommendation: B

B triples the dates and keeps a holdout the new theses never saw. Every past holdout read used its own signal, so
2021-2022 is still unseen for a new signal, though the agents have seen how four other signals behaved there. C loses the holdout, and A keeps the grid that cannot pass.
Short-horizon theses with a fast signal (21 days on a monthly grid, MDE about 0.05 on 2023-2025 alone) do not need this change.

## What the agent does after a decision

1. Write the new split into protocol/SEARCH-PROTOCOL.md and AGENTS.md "Where things live", with a LESSON entry.
2. Re-hash the 2021-2022 holdout files into a new MANIFEST and leave 2015-2020 readable for search.
3. Rebuild the J9 grid back to 2015 for new theses only. No frozen PREREG, ledger row or survivor changes.
