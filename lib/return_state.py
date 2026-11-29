"""Return state for each scored row: a missing input is "unknown", never a zero.

States:
  complete           price path and dividend source both present for the whole window.
  truncated          the name left the price panel inside the window (early exit); the return stops at the
                     last price. Known, but shorter than the frozen horizon.
  dividends_unknown  no dividend source for the name (no_yahoo). The total return then equals the price return,
                     which reads "no dividend paid" where the truth is "dividends not observed".
  truncated+dividends_unknown  both flags; neither hides the other.
  missing            no return value, or a value that is not a finite number.

A pre-registration names what each non-complete state does in the primary (drop with a counter, or keep in a
marked branch) and reports the read with and without it. The audit below fails when a scored row is
dividends_unknown and the run did not declare a handling.

Usage: return_state.py EVENTS.csv [--return-col ret_total] [--declared drop|branch]
"""

import argparse
import csv
import math
import sys
from collections import Counter


def truthy(v):
    return str(v).strip().lower() in ("true", "1", "yes")


def classify(row, return_col):
    """One state per row. A row with both flags is "truncated+dividends_unknown", so neither flag hides the other."""
    try:
        x = float(row.get(return_col) or "")
    except (TypeError, ValueError):
        return "missing"
    if not math.isfinite(x):
        return "missing"
    flags = [f for f, col in (("truncated", "early_exit"), ("dividends_unknown", "no_yahoo"))
             if truthy(row.get(col, ""))]
    return "+".join(flags) if flags else "complete"


def audit(path, return_col):
    counts = Counter()
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            if row.get("drop_reason"):
                continue
            counts[classify(row, return_col)] += 1
    return counts


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("events")
    ap.add_argument("--return-col", default="ret_total")
    ap.add_argument("--declared", choices=["drop", "branch"])
    a = ap.parse_args(argv)
    counts = audit(a.events, a.return_col)
    total = sum(counts.values())
    print(f"{a.events}: {total} scored rows")
    for state in ("complete", "truncated", "dividends_unknown", "truncated+dividends_unknown", "missing"):
        n = counts.get(state, 0)
        print(
            f"  {state:18} {n:>6}  {n / total:6.1%}"
            if total
            else f"  {state:18} {n:>6}"
        )
    if any("dividends_unknown" in k and n for k, n in counts.items()) and not a.declared:
        print(
            "FAIL: scored rows with unknown dividends and no declared handling (--declared drop|branch)"
        )
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
