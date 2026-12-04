"""Score one search-sample hypothesis with dependence-respecting nulls and append it to the ledger (fishing/PROTOCOL.md)."""

import csv
import datetime as dt
import math
import pathlib
import random
from collections import defaultdict

HERE = pathlib.Path(__file__).parent
LEDGER = HERE / "ledger.csv"
SEARCH_FIRST_MONTH = "2015-01"
HOLDOUT_START_MONTH = "2021-01"
HOLDOUT_END_MONTH = "2022-12"
FIELDS = ["logged_at", "name", "family", "returns", "events", "companies", "months", "rho",
          "p_block", "fm_mean", "fm_p_nw2", "years_same_sign", "rho_without_top", "top_company", "note"]


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    n = len(a)
    ma, mb = sum(ra) / n, sum(rb) / n
    cov = sum((x - ma) * (y - mb) for x, y in zip(ra, rb, strict=True))
    va = sum((x - ma) ** 2 for x in ra)
    vb = sum((y - mb) ** 2 for y in rb)
    return cov / math.sqrt(va * vb) if va and vb else float("nan")


def _betacf(a, b, x):
    qab, qap, qam = a + b, a + 1, a - 1
    c, d = 1.0, 1 - qab * x / qap
    d = 1 / d if abs(d) > 1e-300 else 1e300
    h = d
    for m in range(1, 300):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d, c = 1 / (1 + aa * d), 1 + aa / c
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d, c = 1 / (1 + aa * d), 1 + aa / c
        h *= d * c
        if abs(d * c - 1) < 3e-14:
            break
    return h


def t_upper(t, df):
    x = df / (df + t * t)
    bt = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2) - math.lgamma(0.5) + (df / 2) * math.log(x) + 0.5 * math.log(1 - x))
    tail = bt * _betacf(df / 2, 0.5, x) / (df / 2) if x < (df / 2 + 1) / (df / 2 + 2.5) else 1 - bt * _betacf(0.5, df / 2, 1 - x) / 0.5
    return 0.5 * tail if t > 0 else 1 - 0.5 * tail


def block_p(rows, n_perm, seed):
    sig = {(c, m): s for c, m, s, _ in rows}
    ret = {(c, m): r for c, m, _, r in rows}
    comps = sorted({c for c, *_ in rows})
    months = sorted({m for _, m, *_ in rows})

    def stat(perm):
        a, b = [], []
        for c, g in zip(comps, perm, strict=True):
            for m in months:
                if (c, m) in ret and (g, m) in sig:
                    a.append(sig[(g, m)])
                    b.append(ret[(c, m)])
        return spearman(a, b)

    obs = stat(comps)
    rnd = random.Random(seed)
    hits = 0
    for _ in range(n_perm):
        perm = comps[:]
        rnd.shuffle(perm)
        hits += stat(perm) >= obs
    return (hits + 1) / (n_perm + 1)


def fama_macbeth(rows, lag=2):
    bym = defaultdict(list)
    for _, m, s, r in rows:
        bym[m].append((s, r))
    v = [spearman([p[0] for p in ps], [p[1] for p in ps]) for _, ps in sorted(bym.items()) if len(ps) >= 5]
    v = [x for x in v if not math.isnan(x)]
    n = len(v)
    if n < 6:
        return float("nan"), float("nan")
    mu = sum(v) / n
    e = [x - mu for x in v]
    s = sum(x * x for x in e) / n
    for k in range(1, lag + 1):
        s += 2 * (1 - k / (lag + 1)) * sum(e[i] * e[i - k] for i in range(k, n)) / n
    return mu, t_upper(mu / math.sqrt(s / n), n - 1)


def score(name, family, rows, returns="price-only", note="", n_perm=2000, seed=11):
    """rows: [(company, 'YYYY-MM', signal, abnormal_return)]. One-sided: a positive link is the hypothesis."""
    rows = [r for r in rows if r[2] is not None and r[3] is not None]
    early = [r for r in rows if r[1] < SEARCH_FIRST_MONTH]
    if early:
        raise ValueError(f"{len(early)} rows fall before the search window ({SEARCH_FIRST_MONTH}), first: {early[0]}")
    holdout = [r for r in rows if HOLDOUT_START_MONTH <= r[1] <= HOLDOUT_END_MONTH]
    if holdout:
        raise ValueError(
            f"{len(holdout)} rows fall in the locked holdout ({HOLDOUT_START_MONTH}..{HOLDOUT_END_MONTH}), first: {holdout[0]}"
        )
    rho = spearman([r[2] for r in rows], [r[3] for r in rows])
    pb = block_p(rows, n_perm, seed)
    fm_mu, fm_p = fama_macbeth(rows)
    years = sorted({r[1][:4] for r in rows})
    by_year = {y: spearman([r[2] for r in rows if r[1][:4] == y], [r[3] for r in rows if r[1][:4] == y]) for y in years}
    same = all(v > 0 for v in by_year.values()) if rho > 0 else all(v < 0 for v in by_year.values())
    comps = sorted({r[0] for r in rows})
    drop = {c: spearman([r[2] for r in rows if r[0] != c], [r[3] for r in rows if r[0] != c]) for c in comps}
    top = min(drop, key=drop.get) if rho > 0 else max(drop, key=drop.get)
    out = dict(logged_at=dt.datetime.now().isoformat(timespec="seconds"), name=name, family=family, returns=returns,
               events=len(rows), companies=len(comps), months=len({r[1] for r in rows}), rho=round(rho, 4),
               p_block=round(pb, 4), fm_mean=round(fm_mu, 4), fm_p_nw2=round(fm_p, 4), years_same_sign=same,
               rho_without_top=round(drop[top], 4), top_company=top, note=note)
    new = not LEDGER.exists()
    with open(LEDGER, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow(out)
    out["survivor"] = pb < 0.01 and fm_p < 0.05 and same and (drop[top] > 0 if rho > 0 else drop[top] < 0)
    return out
