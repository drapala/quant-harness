"""Price coverage for forward reads: the last session in each price panel, the raw COTAHIST files on disk, and the
forward reads each date unblocks.

A forward read can be scored only when the price panel reaches the end of its last window. The panels are parsed
from COTAHIST files that the operator downloads by hand (B3 terms: no automated collection, personal use). This
script reads only local files.

Usage: uv run -q --with duckdb python lib/price_status.py [--json out.json]
"""

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

BASE = Path.home() / "projects/personal/keranos/out/nowcast-spike"
PANELS = {
    "j9 (12-month grid, E8/E10/E7/J9 forward)": BASE / "j9/px.parquet",
    "b1 (21-day event grid, I10/I12/B1b)": BASE / "b1/px_acn.parquet",
}
RAW = [Path.home() / f"Downloads/COTAHIST_A{y}.TXT" for y in range(2023, 2028)]
RAW.append(BASE / "fishing/forward-data/COTAHIST_A2026.TXT")
FORWARDS = [
    ("T-008 J9 forward, first 2026 window", dt.date(2027, 1, 15)),
    ("T-009 F1 forward, full 2026", dt.date(2027, 1, 15)),
    ("FORWARD-E8 window 1 (2026-Q1)", dt.date(2027, 1, 31)),
    ("T-026 E8 long-only P1/S1, window 1", dt.date(2027, 1, 31)),
]


def last_session(path):
    import duckdb

    col = "d"
    names = [r[0] for r in duckdb.sql(f"describe select * from '{path}'").fetchall()]
    if col not in names:
        col = next(
            n for n in names if "date" in n.lower() or n.lower() in ("dt", "day")
        )
    return duckdb.sql(f"select max({col}) from '{path}'").fetchall()[0][0]


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    out = {"panels": {}, "raw": {}, "forwards": []}
    for name, p in PANELS.items():
        out["panels"][name] = str(last_session(p)) if p.exists() else "missing"
    for p in RAW:
        out["raw"][str(p)] = (
            "present" if p.exists() else ("broken link" if p.is_symlink() else "absent")
        )
    newest = max(
        (
            dt.date.fromisoformat(v[:10])
            for v in out["panels"].values()
            if v != "missing"
        ),
        default=None,
    )
    for name, need in FORWARDS:
        out["forwards"].append(
            {
                "read": name,
                "needs_prices_through": str(need),
                "ready": bool(newest and newest >= need),
            }
        )
    print("Price panels (last session):")
    for k, v in out["panels"].items():
        print(f"  {v:>12}  {k}")
    print("Raw COTAHIST files:")
    for k, v in out["raw"].items():
        print(f"  {v:>12}  {k}")
    print("Forward reads:")
    for f in out["forwards"]:
        print(
            f"  {'READY' if f['ready'] else 'waits':>12}  {f['read']} (prices through {f['needs_prices_through']})"
        )
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main(sys.argv[1:])
