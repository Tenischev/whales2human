#!/usr/bin/env python3
"""python3 recount.py OUT_FOLDER|codas.csv    counts the first question and the single rhythms again, written apart from count.py, without numpy; 20 lots, 2,000 draws."""
import csv, math, random, sys, pathlib, datetime, collections
HERE = pathlib.Path(__file__).resolve().parent; random.seed(77); LOTS, DRAWS = 20, 2000
def calls(f):
    for q in csv.DictReader(open(f)):
        n = int(q["clicks"])
        if 3 <= n <= 8: t = datetime.datetime.strptime(q["recording"], "%Y%m%d_%H%M%S") + datetime.timedelta(seconds=float(q["start_s"])); yield n, str(t.date()), [float(x) for x in q["gaps_ms"].split()]
R = [(q["name"], int(q["clicks"]), [float(x) for x in q["gaps_ms"].split()], q["clearest"] == "1") for q in csv.DictReader(open(HERE / "rhythms.csv"))]
def names(g): return [r[0] for r in R if r[1] == len(g) + 1 and math.sqrt(sum(math.log(a / b) ** 2 for a, b in zip(g, r[2])) / len(g)) < .08]
def middle(g): s = sorted(g); k = len(s); return s[k // 2] if k % 2 else (s[k // 2 - 1] + s[k // 2]) / 2
C = list(calls(sys.argv[1])); P = list(calls(HERE / "known-pacific.csv")); N = collections.defaultdict(list)
for c in C: N[c[0]].append(c)
hit = collections.Counter(); one = collections.Counter(); dates = collections.defaultdict(set); day = collections.Counter(c[1] for c in C)
for n, d, g in C:
    k = names(g); hit[d] += bool(k)
    for x in k: one[x] += 1; dates[x].add(d)
mix, pace = collections.Counter(), collections.Counter(); m1, p1 = collections.Counter(), collections.Counter()
for n, L in N.items():
    for _ in range(LOTS):
        geo = [math.exp(sum(map(math.log, g)) / len(g)) for _, _, g in L]; other = geo[:]; random.shuffle(other)
        for i, (_, d, g) in enumerate(L):
            s = middle(random.choice(L)[2]); a = names([(lambda q: q[j] / middle(q))(random.choice(L)[2]) * s for j in range(n - 1)]); b = names([x / geo[i] * other[i] for x in g]); mix[d] += bool(a) / LOTS; pace[d] += bool(b) / LOTS
            for x in a: m1[x] += 1 / LOTS
            for x in b: p1[x] += 1 / LOTS
pn, ph = collections.Counter(), collections.Counter(); pd = sorted({c[1] for c in P})
for n, d, g in P: pn[d, n] += 1; ph[d, n] += bool(names(g))
mine = collections.Counter((c[1], c[0]) for c in C); D = sorted(day)
def over(ds, ps):
    n = sum(day[d] for d in ds); h = sum(hit[d] for d in ds) / n; s = 0
    for k in N: a = sum(pn[d, k] for d in ps); s += sum(mine[d, k] for d in ds) / n * (sum(ph[d, k] for d in ps) / a if a else 0)
    return h - sum(mix[d] for d in ds) / n, h - sum(pace[d] for d in ds) / n, h - s
v = over(D, pd); B = list(zip(*[over(random.choices(D, k=len(D)), random.choices(pd, k=len(pd))) for _ in range(DRAWS)]))
print(f"{len(C)} calls on {len(D)} dates, {100 * sum(hit.values()) / len(C):.1f} of 100 carry a locked rhythm")
for name, x, b in zip(("gaps mixed", "pace dealt out anew", "Pacific calls"), v, B): b = sorted(b); print(f"  more than {name}: {100 * x:+.1f} ({100 * b[int(.025 * DRAWS)]:+.1f} to {100 * b[int(.975 * DRAWS)]:+.1f})")
for r in R:
    if r[3]: print(f"  {r[0]}: {one[r[0]]} calls on {len(dates[r[0]])} dates, mixed {m1[r[0]]:.1f}, other pace {p1[r[0]]:.1f}")
