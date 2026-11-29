"""Power check for a cross-sectional rank test, run on the signal side only (before any join with a return).

It answers one question before a pre-registration is signed: with this panel of (company, period, signal), how
large must the true rank correlation be for the company-block permutation test to pass the bar most of the time?
The smallest such correlation is the minimum detectable effect (MDE). A thesis whose plausible effect is below the
MDE cannot PASS, so it ends INCONCLUSIVE or FAIL whatever the truth is.

Simulated return = b * z(signal) + date effect + company effect + noise. z is the normal score of the signal rank
inside each period. The grid value rho is the true correlation of z with the return (b is scaled by the variance of
z, which ties lower). The test reads a Spearman correlation, which is a little lower; each curve row also prints the
median observed Spearman. Power is the share of runs with p_block < bar and rho > 0, the block-test leg only: the
other PASS legs of a PREREG (same sign each year, without the top company) lower it further. Use at least 999
permutations: with 199, a 0.01 bar allows zero permuted hits and the test is near 0.005. The variance shares of the date and company effects come from the return panels of earlier
tests on the same grid (profile "12m": E8, E10, E5, J9 search panels, date share 0.02-0.03, company share of the
within-date residual 0.39-0.43; profile "21d": I10, date 0.02, company 0.28). Only earlier tests' returns feed the
profiles, so the thesis under design never meets a return.

The permutation statistic is the one in fishing/fish.py block_p: company signal series are reassigned to other
companies, and only (company, period) cells that hold both a return and a permuted signal enter the Spearman
correlation. `--self-check` compares this vectorized version with fish.block_p's statistic on the same permutations.

Usage (needs numpy and scipy: uv run -q --with numpy --with scipy python lib/power.py ...):
  power.py PANEL.csv --company lr --period e --signal signal [--profile 12m|21d] [--bar 0.01] [--sims 100]
           [--perm 999] [--rhos 0.02,0.04,...] [--json out.json] [--self-check FISH_PY]
"""

import argparse
import csv
import json
import math
import sys

import numpy as np
from scipy.stats import norm, rankdata

PROFILES = {
    "12m": {"date_share": 0.03, "company_share": 0.40},
    "21d": {"date_share": 0.02, "company_share": 0.28},
}
DEFAULT_RHOS = [0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.15, 0.20, 0.25, 0.30]
TARGET_POWER = 0.80


def load_panel(path, company, period, signal):
    rows, seen = [], set()
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            if r.get("drop_reason"):
                continue
            s = r.get(signal, "")
            try:
                v = float(s)
            except ValueError:
                continue
            if math.isnan(v):
                continue
            key = (r[company], r[period])
            if key in seen:
                raise ValueError(
                    f"two rows share the key {key}: one event per company and period (LESSON 13)"
                )
            seen.add(key)
            rows.append((r[company], r[period], v))
    return rows


def to_matrix(rows):
    comps = sorted({c for c, _, _ in rows})
    periods = sorted({p for _, p, _ in rows})
    ci = {c: i for i, c in enumerate(comps)}
    pi = {p: j for j, p in enumerate(periods)}
    s = np.full((len(comps), len(periods)), np.nan)
    for c, p, v in rows:
        s[ci[c], pi[p]] = v
    return comps, periods, s


def normal_scores(s):
    z = np.full_like(s, np.nan)
    for j in range(s.shape[1]):
        col = s[:, j]
        ok = ~np.isnan(col)
        n = ok.sum()
        if n > 1:
            z[ok, j] = norm.ppf((rankdata(col[ok]) - 0.5) / n)
    return z


def spearman(a, b):
    if len(a) < 3:
        return float("nan")
    ra, rb = rankdata(a), rankdata(b)
    ra -= ra.mean()
    rb -= rb.mean()
    den = math.sqrt((ra * ra).sum() * (rb * rb).sum())
    return float((ra * rb).sum() / den) if den else float("nan")


def perm_stat(s, r, perm):
    a = s[perm, :]
    ok = ~np.isnan(a) & ~np.isnan(r)
    return spearman(a[ok], r[ok])


def block_p(s, r, n_perm, rng, bar=None):
    """With `bar`, stop as soon as the p-value can no longer fall below it (the returned p is then a lower bound)."""
    n = s.shape[0]
    obs = perm_stat(s, r, np.arange(n))
    limit = bar * (n_perm + 1) - 1 if bar else None
    hits = 0
    for _ in range(n_perm):
        hits += perm_stat(s, r, rng.permutation(n)) >= obs
        if limit is not None and hits >= limit:
            break
    return obs, (hits + 1) / (n_perm + 1)


def simulate_returns(z, rho, profile, rng):
    n_c, n_p = z.shape
    noise_var = 1.0
    date = rng.normal(0, math.sqrt(profile["date_share"] * noise_var), n_p)[None, :]
    resid_var = (1 - profile["date_share"]) * noise_var
    comp = rng.normal(0, math.sqrt(profile["company_share"] * resid_var), n_c)[:, None]
    eps = rng.normal(
        0, math.sqrt((1 - profile["company_share"]) * resid_var), (n_c, n_p)
    )
    var_z = float(np.nanvar(z))
    b = rho / math.sqrt((1 - rho * rho) * var_z) if rho else 0.0
    r = b * np.nan_to_num(z) + date + comp + eps
    r[np.isnan(z)] = np.nan
    return r


def power_curve(s, profile, rhos, bar, sims, n_perm, seed):
    z = normal_scores(s)
    rng = np.random.default_rng(seed)
    out = []
    for rho in rhos:
        passes, obs_rhos = 0, []
        for _ in range(sims):
            r = simulate_returns(z, rho, profile, rng)
            obs, p = block_p(s, r, n_perm, rng, bar)
            obs_rhos.append(obs)
            passes += (p < bar) and (obs > 0)
        out.append(
            {
                "rho": rho,
                "power": passes / sims,
                "median_observed_rho": float(np.median(obs_rhos)),
            }
        )
    return out


def mde(curve):
    for row in curve:
        if row["power"] >= TARGET_POWER:
            return row["rho"]
    return None


def self_check(rows, fish_path):
    """The vectorized statistic must equal fish.block_p's statistic for the same permutation."""
    import importlib.util
    import random

    spec = importlib.util.spec_from_file_location("fish", fish_path)
    fish = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fish)
    comps, periods, s = to_matrix(rows)
    rng = np.random.default_rng(5)
    r = simulate_returns(normal_scores(s), 0.1, PROFILES["12m"], rng)
    ci = {c: i for i, c in enumerate(comps)}
    pi = {p: j for j, p in enumerate(periods)}
    frows = [(c, p, v, float(r[ci[c], pi[p]])) for c, p, v in rows]
    sig = {(c, m): v for c, m, v, _ in frows}
    ret = {(c, m): x for c, m, _, x in frows}
    worst = 0.0
    prng = random.Random(3)
    for _ in range(5):
        perm = comps[:]
        prng.shuffle(perm)
        a, b = [], []
        for c, g in zip(comps, perm, strict=True):
            for m in periods:
                if (c, m) in ret and (g, m) in sig:
                    a.append(sig[(g, m)])
                    b.append(ret[(c, m)])
        ref = fish.spearman(a, b)
        mine = perm_stat(s, r, np.array([ci[g] for g in perm]))
        d = abs(ref - mine)
        worst = math.inf if math.isnan(d) else max(worst, d)
    return worst


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("panel")
    ap.add_argument("--company", required=True)
    ap.add_argument("--period", required=True)
    ap.add_argument("--signal", required=True)
    ap.add_argument("--profile", choices=sorted(PROFILES), default="12m")
    ap.add_argument("--bar", type=float, default=0.01)
    ap.add_argument("--sims", type=int, default=100)
    ap.add_argument("--perm", type=int, default=999)
    ap.add_argument("--rhos", default=",".join(str(x) for x in DEFAULT_RHOS))
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--json")
    ap.add_argument("--self-check", metavar="FISH_PY")
    a = ap.parse_args(argv)

    rows = load_panel(a.panel, a.company, a.period, a.signal)
    comps, periods, s = to_matrix(rows)
    if a.self_check:
        diff = self_check(rows, a.self_check)
        print(f"self-check: max |fish - vectorized| = {diff:.2e}")
        if diff > 1e-9:
            sys.exit(1)
    if (1 / (a.perm + 1)) >= a.bar:
        sys.exit(
            f"--perm {a.perm} cannot resolve the bar {a.bar}: the smallest p is {1 / (a.perm + 1):.4f}"
        )
    curve = power_curve(
        s,
        PROFILES[a.profile],
        [float(x) for x in a.rhos.split(",")],
        a.bar,
        a.sims,
        a.perm,
        a.seed,
    )
    res = {
        "panel": a.panel,
        "signal": a.signal,
        "profile": a.profile,
        "bar": a.bar,
        "events": len(rows),
        "companies": len(comps),
        "periods": len(periods),
        "sims": a.sims,
        "perm": a.perm,
        "target_power": TARGET_POWER,
        "curve": curve,
        "mde": mde(curve),
    }
    print(
        f"{len(rows)} events, {len(comps)} companies, {len(periods)} periods, profile {a.profile}, bar {a.bar}"
    )
    for row in curve:
        print(
            f"  rho {row['rho']:.2f}  power {row['power']:.2f}  median observed {row['median_observed_rho']:+.3f}"
        )
    print(
        f"MDE at {TARGET_POWER:.0%} power: {res['mde'] if res['mde'] is not None else 'above the grid'}"
    )
    if a.json:
        with open(a.json, "w") as f:
            json.dump(res, f, indent=2)


if __name__ == "__main__":
    main(sys.argv[1:])
