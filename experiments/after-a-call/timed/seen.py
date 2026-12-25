#!/usr/bin/env python3
"""What could the rule of #3117 have seen?

    python3 seen.py [TRIES]      1,000 tries take three minutes

First the numbers of #3117 once more, from the words of its plan. Then the question: planted.csv in the folder above holds made-up answers, lines bent by hand and measured by the same program. In every try the place of each call is taken by one of its own three quiet moments, which is then compared with the other two, and the same for the two minutes before. Both lines of the pair get the change of slope that a made-up answer gave to a pair of lines of the practice encounters, up or down by lot. Then the frozen rule is asked: 10 points or more, limits above zero, and 5 points or more with limits above zero when the two minutes before are taken off.
"""
import collections, csv, pathlib, sys
import numpy as np

A = pathlib.Path(__file__).resolve().parents[1]; WEEK, DAY = 604800, 86400
f = lambda x: float(x) if x not in ("", None) else np.nan


def pairs():
    """The lowest and the highest line of every moment, 30 ms or more apart."""
    out = {r["call"] for r in csv.DictReader(open(A / "looks.csv")) if r["eye"] == "not"}; G = collections.defaultdict(list); P = []
    for r in csv.DictReader(open(A / "listeners.csv")):
        if (r["training"], r["what"]) not in {("1", "quiet"), ("0", "bout"), ("0", "quiet"), ("0", "120 s before")} or r["deployment"] == "dep04_s9" and f(r["moment"]) >= 1585785600: continue
        v = [f(r[c]) for c in ("delay", "before", "strength", "last", "age", "way")]
        if r["call"] not in out and not r["own_ms"] and np.isfinite(v[:5]).all() and v[4] > 0: G[r["training"], r["encounter"], r["deployment"], f(r["moment"]), r["what"], r["call"]].append(v)
    for (tr, e, d, t, what, c), g in G.items():
        g.sort()
        if len(g) > 1 and g[-1][0] - g[0][0] >= 30 and g[0][0] < g[1][0] and g[-2][0] < g[-1][0]: P.append(dict(train=tr == "1", enc=e, dep=d, t=t, what=what, call=c, a=g[0], b=g[-1], n=len(g)))
    return P


def forecast(P):
    """Slopes less their forecast, for every bout with its three quiet moments and the two minutes before."""
    a, b = (np.array([p[k] for p in P]) for k in "ab"); n = np.log2(1 + np.array([p["n"] for p in P])); la, lb = np.log(a[:, 4]), np.log(b[:, 4]); X = np.c_[a[:, :4], la, b[:, :4], lb, n]; Y = np.c_[a[:, 5], b[:, 5]]
    M = np.c_[abs(a[:, 1] - b[:, 1]), (a[:, 1] + b[:, 1]) / 2, (abs(a[:, 1]) + abs(b[:, 1])) / 2, (a[:, 2] + b[:, 2]) / 2, (a[:, 3] + b[:, 3]) / 2, (la + lb) / 2, (a[:, 0] + b[:, 0]) / 2, b[:, 0] - a[:, 0], n]
    t, tr, what, enc, dep = (np.array([p[k] for p in P]) for k in ("t", "train", "what", "enc", "dep")); wk = (t // WEEK).astype(int); ok = np.isfinite(Y).all(1); lead = {p["call"]: i for i, p in enumerate(P) if p["what"] == "120 s before"}; S = []
    for w in np.unique(wk[what == "bout"]):
        B = np.flatnonzero((what == "bout") & (wk == w)); E = list(set(enc[B])); H = np.flatnonzero(~tr & np.isin(enc, E)); T = np.flatnonzero(tr & ok & (wk != w) & ~np.isin(enc, E)); T = T[np.abs(t[T][:, None] - t[H]).min(1) > DAY]; u, c = np.unique(wk[T], return_counts=True); W = 1 / c[np.searchsorted(u, wk[T])]; W /= W.sum()
        z = lambda Q: (Q - W @ Q[T]) / np.sqrt(W @ (Q[T] - W @ Q[T]) ** 2); D, Z, root = np.c_[np.ones(len(P)), z(X)], z(M), np.sqrt(W)[:, None]; R = Y - D @ np.linalg.lstsq(np.r_[D[T] * root, np.c_[np.zeros(11), np.sqrt(.1) * np.eye(11)]], np.r_[Y[T] * root, np.zeros((11, 2))], rcond=None)[0]
        def three(i):
            q = np.flatnonzero((what == "quiet") & ~tr & (enc == enc[i]) & (dep == dep[i])); o = q[np.lexsort((t[q], (Z[q] - Z[i]) ** 2 @ np.r_[4., np.ones(8)]))][:3]; return o if len(o) == 3 and ok[o].all() and ok[i] else None
        for i in B:
            m, j = three(i), lead.get(P[i]["call"])
            if m is None: continue
            l = three(j) if j is not None and abs(t[j] + 120 - t[i]) <= .0011 else None; none = np.full(2, np.nan); S.append(dict(enc=enc[i], day=int(t[i] // DAY), week=wk[i], call=R[i], quiet=R[m], lead=R[j] if l is not None else none, before=R[l] if l is not None else np.tile(none, (3, 1))))
    return S


def agree(r): return np.where((r == 0).any(-1), .5, (np.sign(r[..., 0]) == np.sign(r[..., 1])) * 1.)


class Rule:
    """Every week one vote; the limits come from drawing weeks, those that share an encounter together."""
    def __init__(self, S, keep):
        w, e = (np.array([s[k] for s in S])[keep] for k in ("week", "enc")); V = sorted(set(w)); lab = list(range(len(V)))
        for x in set(e): q = [V.index(y) for y in set(w[e == x])]; m = min(lab[y] for y in q); old = {lab[y] for y in q}; lab = [m if y in old else y for y in lab]
        lab = np.unique(lab, return_inverse=True)[1]; self.keep = keep; self.K = (w[None] == np.array(V)[:, None]) * 1.; self.K /= self.K.sum(1, keepdims=True); self.G = (lab[None] == np.arange(lab.max() + 1)[:, None]) * 1.
    def __call__(self, c, g, draws=499):
        m = self.K @ c[self.keep]; s, n = self.G @ m, self.G.sum(1); d = g.integers(0, len(n), (draws, len(n))); return m.mean(), *np.percentile(s[d].sum(1) / n[d].sum(1), (2.5, 97.5))


def moved(name):
    """How far a made-up answer moves the measured slopes of the lowest and the highest line of a moment, ms/s."""
    G = collections.defaultdict(dict); o = []
    for r in csv.DictReader(open(A / "planted.csv")): G[r["encounter"], r["moment"]].setdefault(r["listener"], {})[r["answer"]] = (f(r["delay"]), f(r["way"]))
    for m in G.values():
        L = sorted(m.values(), key=lambda x: x["none"][0])
        if len(L) > 1 and L[-1]["none"][0] - L[0]["none"][0] >= 30: o.append([x[name][1] - x["none"][1] for x in (L[0], L[-1])])
    o = np.array(o); return o[np.isfinite(o).all(1)]


def main(tries):
    P = pairs(); S = forecast(P); g = np.random.default_rng(1); n = len(S); all_of = np.arange(n); has = np.array([np.isfinite(s["lead"]).all() for s in S]); first, second = Rule(S, np.ones(n, bool)), Rule(S, has); X = {k: np.array([s[k] for s in S]) for k in ("call", "quiet", "lead", "before")}; C, Q, L, B = (agree(x) for x in X.values()); less = lambda c, l: np.where(has, c - l, 0.)
    print(f"{len(P)} pairs, {n} bouts of {len({s['enc'] for s in S})} encounters on {len({s['day'] for s in S})} days in {len({s['week'] for s in S})} weeks. Agree at the call {100 * first(C, g)[0]:.2f}, quiet {100 * first(Q.mean(1), g)[0]:.2f}, more by {'%+.2f (%+.1f to %+.1f)' % tuple(100 * x for x in first(C - Q.mean(1), g, 4999))} points; less the two minutes before, {has.sum()} bouts, {'%+.2f (%+.1f to %+.1f)' % tuple(100 * x for x in second(less(C - Q.mean(1), L - B.mean(1)), g, 4999))}\n")
    for name in (None, "comes up by .2 ms/s more", "comes up by .4 ms/s more"):
        d = moved(name) if name else np.zeros((1, 2))
        if name: v = -float(name.split()[3]); print(f"made-up answer: {name}. {len(d)} pairs; the program finds it again within .1 ms/s in {(abs(d - v) < .1).mean():.0%} of the lines and in {(abs(d - v) < .1).all(1).mean():.0%} of the pairs in both lines")
        for share in (.5, 1.) if name else (0.,):
            E, ten, all_ = [], 0, 0
            for _ in range(tries):
                i, j = g.integers(0, 3, (2, n)); c = agree(X["quiet"][all_of, i] + d[g.integers(0, len(d), n)] * g.choice([-1, 1], n)[:, None] * (g.random(n) < share)[:, None]) - (Q.sum(1) - Q[all_of, i]) / 2; x = first(c, g); y = second(less(c, B[all_of, j] - (B.sum(1) - B[all_of, j]) / 2), g); E.append(x[0]); ten += x[0] >= .1; all_ += x[0] >= .1 and x[1] > 0 and y[0] >= .05 and y[1] > 0
            print(f"   {'both whales of every pair' if share == 1 else 'both whales of half of the pairs' if share else 'no answer'}: {100 * np.mean(E):+.0f} points in the middle, 10 or more in {100 * ten / tries:.0f} of 100 tries, the whole rule in {100 * all_ / tries:.0f}", flush=True)


if __name__ == "__main__": main(int(sys.argv[1]) if sys.argv[1:] else 1000)
