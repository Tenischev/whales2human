#!/usr/bin/env python3
"""python3 beside.py codas.csv    looks beside the count of plan.md, without a vote: calls 7 days or more from every known date, each recorder left out."""
import sys, csv, datetime, contextlib, io, numpy as np, count as c
Q = [q for q in c.rows(sys.argv[1]) if 3 <= int(q["clicks"]) <= 8]; P = c.table(c.HERE / "known-pacific.csv"); day = lambda q: datetime.datetime.strptime(c.date(q), "%Y%m%d"); K = {day(q) for q in c.rows(c.HERE / "known-gulf.csv")}
def go(name, L):
    T = {}
    for q in L: T.setdefault(int(q["clicks"]), ([], [])); T[int(q["clicks"])][0].append([float(x) for x in q["gaps_ms"].split()]); T[int(q["clicks"])][1].append(c.date(q))
    f = io.StringIO()
    with contextlib.redirect_stdout(f): c.test({n: (np.array(a), np.array(b)) for n, (a, b) in sorted(T.items())}, P)
    print(name); print(f.getvalue().rstrip())
go("7 days or more from every known date", [q for q in Q if min(abs((day(q) - k).days) for k in K) >= 7])
for d in sorted({q["deployment"] for q in Q}): go("without " + d, [q for q in Q if q["deployment"] != d])
