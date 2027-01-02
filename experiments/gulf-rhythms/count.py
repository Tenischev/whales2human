#!/usr/bin/env python3
"""python3 count.py codas.csv    counts the test of plan.md. Same rhythm: as many clicks, root mean square of the log ratios of the gaps under .08."""
import csv, sys, pathlib, datetime, collections
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; NEAR, DRAWS, LOTS = .08, 10000, 200; g = np.random.default_rng(20270102)
def rows(f): return list(csv.DictReader(open(f)))
def date(q): return (datetime.datetime.strptime(q["recording"], "%Y%m%d_%H%M%S") + datetime.timedelta(seconds=float(q["start_s"]))).strftime("%Y%m%d")
def table(f):
    T = collections.defaultdict(lambda: ([], []))
    for q in rows(f):
        n = int(q["clicks"])
        if 3 <= n <= 8: T[n][0].append([float(x) for x in q["gaps_ms"].split()]); T[n][1].append(date(q))
    return {n: (np.array(a), np.array(b)) for n, (a, b) in sorted(T.items())}
K = collections.defaultdict(list)
for q in rows(HERE / "rhythms.csv"): K[int(q["clicks"])].append((q["name"], np.log([float(x) for x in q["gaps_ms"].split()]), q["clearest"] == "1"))
def which(G, n): return ((np.log(G)[:, None] - np.array([c for _, c, _ in K[n]])[None]) ** 2).mean(2) < NEAR ** 2
def mixed(G): m = np.median(G, 1, keepdims=True); S = G / m; k = len(G); return np.stack([S[g.integers(0, k, k), j] for j in range(G.shape[1])], 1) * m[g.integers(0, k, k)]
def paced(G): m = np.exp(np.log(G).mean(1, keepdims=True)); return G / m * m[g.permutation(len(G))]
def draw(d): u, i = np.unique(d, return_inverse=True); return u, i, g.integers(0, len(u), (DRAWS, len(u)))
def test(T, P, say=True):
    hit, mix, pace, pac, day, E = [], [], [], [], [], {}
    for n, (G, d) in T.items():
        W = which(G, n)
        m = np.zeros(W.shape); p = np.zeros(W.shape); ma = np.zeros(len(G)); pa = np.zeros(len(G))
        for _ in range(LOTS): a = which(mixed(G), n); b = which(paced(G), n); m += a / LOTS; p += b / LOTS; ma += a.any(1) / LOTS; pa += b.any(1) / LOTS
        hit.append(W.any(1)); mix.append(ma); pace.append(pa); day.append(d)
        for j, (name, _, clear) in enumerate(K[n]): E[name] = (clear, int(W[:, j].sum()), len(set(d[W[:, j]])), m[:, j].sum(), p[:, j].sum(), n)
    hit, mix, pace, day = (np.concatenate(x).astype(float) if x is not day else np.concatenate(x) for x in (hit, mix, pace, day)); u, i, z = draw(day); N = np.bincount(i)
    V = {n: which(P[n][0], n).any(1).astype(float) for n in T}; L = np.concatenate([np.full(len(T[n][0]), n) for n in T]); share = np.array([np.bincount(i[L == n], minlength=len(u)) for n in T]); pu = sorted(set(np.concatenate([P[n][1] for n in T]))); pi = {x: k for k, x in enumerate(pu)}
    ps = np.array([np.bincount([pi[x] for x in P[n][1]], V[n], len(pu)) for n in T]); pn = np.array([np.bincount([pi[x] for x in P[n][1]], minlength=len(pu)) for n in T]); pz = g.integers(0, len(pu), (DRAWS, len(pu))); out = {}
    for name, x in (("gaps mixed", mix), ("pace dealt out anew", pace)): q = np.bincount(i, hit - x); r = q[z].sum(1) / N[z].sum(1); out[name] = (100 * x.mean(), 100 * (hit - x).mean(), *np.percentile(100 * r, [2.5, 97.5]))
    h = np.bincount(i, hit); pr = (ps[:, pz].sum(2) / np.maximum(1, pn[:, pz].sum(2))); sh = share[:, z].sum(2); r = h[z].sum(1) / N[z].sum(1) - (pr * sh).sum(0) / sh.sum(0); base = (ps.sum(1) / pn.sum(1) * share.sum(1)).sum() / share.sum(); out["Pacific calls"] = (100 * base, 100 * (hit.mean() - base), *np.percentile(100 * r, [2.5, 97.5]))
    print(f"  {len(hit)} calls of 3 to 8 clicks on {len(u)} dates, {100 * hit.mean():.1f} of 100 carry a locked rhythm")
    for k, v in out.items(): print(f"    {k}: {v[0]:.1f}; more by {v[1]:+.1f} ({v[2]:+.1f} to {v[3]:+.1f})")
    return all(v[2] > 0 for v in out.values()), E, u[np.argmax(h)], len(u), {n: (len(G), 100 * which(G, n).any(1).mean()) for n, (G, d) in T.items()}
def tail(k, e): x, s = np.exp(-e), 0.; return float(1 - sum(np.exp(-e + j * np.log(max(e, 1e-9)) - sum(np.log(np.arange(1, j + 1)))) for j in range(k))) if k else 1.
if __name__ == "__main__":
    T = table(sys.argv[1]); P = table(HERE / "known-pacific.csv"); print("1. all new dates"); a, E, big, dates, by = test(T, P); print("   by clicks (calls, of 100 with a locked rhythm):", {n: (c, round(x, 1)) for n, (c, x) in by.items()})
    print(f"   without {big}, the date with most of them"); b, *_ = test({n: (G[d != big], d[d != big]) for n, (G, d) in T.items() if (d != big).any()}, P); print("FIRST QUESTION:", "no verdict, under 10 dates" if dates < 10 else "HELD" if a and b else "NOT SHOWN")
    print("2. the ten clearest rhythms, one by one"); back = 0
    for k, (clear, n, d, m, p, c) in E.items():
        if clear: e = max(m, p, .05); t = tail(n, e); ok = d >= 2 and t <= .01; back += ok; print(f"   {k}, {c} clicks: {n} calls on {d} new dates, {m:.1f} by mixed gaps, {p:.1f} by other pace, chance {t:.4f}", "comes back" if ok else "not shown")
    print(f"SECOND QUESTION: {back} of 10 come back,", "HELD" if back >= 5 else "NOT SHOWN")
