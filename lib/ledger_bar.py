"""Global multiple-testing bar from the search ledger: every try counts, not only the try of the current thesis.

Unit of correction: the family (ledger column `family`, one thesis or one data family). Inside a family the best
try is a selected minimum, so its p is multiplied by the number of tries in the family (Bonferroni inside the
family). Across families the adjusted p-values get Benjamini-Hochberg q-values. The bar for the NEXT family with one
try is Bonferroni across all families including it: alpha / (families + 1).

Usage: ledger_bar.py [LEDGER.csv] [--alpha 0.05] [--json out.json]
"""

import argparse
import csv
import math
import json
import sys
from collections import defaultdict
from pathlib import Path

DEFAULT_LEDGER = (
    Path.home() / "projects/personal/keranos/out/nowcast-spike/fishing/ledger.csv"
)


def family_table(rows):
    fam = defaultdict(list)
    for r in rows:
        try:
            p = float(r["p_block"])
        except (KeyError, ValueError):
            continue
        fam[r["family"]].append((p, r["name"]))
    out = []
    for f, tries in fam.items():
        p_min, best = min(tries)
        out.append(
            {
                "family": f,
                "tries": len(tries),
                "best_try": best,
                "p_min": p_min,
                "p_family": min(1.0, p_min * len(tries)),
            }
        )
    return out


def bh(table):
    m = len(table)
    order = sorted(range(m), key=lambda i: table[i]["p_family"])
    q = [0.0] * m
    running = 1.0
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        running = min(running, table[i]["p_family"] * m / rank)
        q[i] = running
    for i, row in enumerate(table):
        row["q_bh"] = q[i]


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("ledger", nargs="?", default=str(DEFAULT_LEDGER))
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    with open(a.ledger, newline="") as f:
        rows = list(csv.DictReader(f))
    table = family_table(rows)
    bh(table)
    next_bar = a.alpha / (len(table) + 1)
    min_perm = math.floor(1 / next_bar - 1) + 1
    print(
        f"{len(rows)} tries in {len(table)} families. Next family with one try: p_block < {next_bar:.4f} "
        f"(alpha {a.alpha} / {len(table) + 1}); fish.score n_perm >= {min_perm} to resolve it."
    )
    print(
        f"{'family':10} {'tries':>5} {'p_min':>8} {'p_family':>9} {'q_bh':>7}  best try"
    )
    for r in sorted(table, key=lambda r: r["p_family"]):
        flag = " <= alpha" if r["q_bh"] <= a.alpha else ""
        print(
            f"{r['family']:10} {r['tries']:>5} {r['p_min']:>8.4f} {r['p_family']:>9.4f} {r['q_bh']:>7.4f}  "
            f"{r['best_try']}{flag}"
        )
    if a.json:
        with open(a.json, "w") as f:
            json.dump(
                {
                    "tries": len(rows),
                    "families": len(table),
                    "alpha": a.alpha,
                    "next_bar": next_bar,
                    "min_perm": min_perm,
                    "table": table,
                },
                f,
                indent=2,
            )


if __name__ == "__main__":
    main(sys.argv[1:])
