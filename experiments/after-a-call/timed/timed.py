#!/usr/bin/env python3
"""Where was the line of every listener in every 5 s around a call, and on which side of the call's second click? (asked for by #3122)

    KEEP=folder python3 timed.py make      writes lines.csv and steps.csv, from the sound with the programs of the folder above
    python3 timed.py                       the count

lines.csv, one row per line at the 385 bouts of the test: line (number), encounter, deployment, call, clock of the call, second (s from its first to its second click), start (s from its first click to the beginning of step 0), delay as in listeners.csv, own_ms, way as in listeners.csv, caller (delay of every readable echo of a call in the first minute, @ s after the first click).
steps.csv: line, step (5 s each, step 0 holds the first click), ms (delay of the line in that step), value (how clearly the echo is heard there: sum of three bins over the root of their number, 2.5 at most, 0 where fewer than three clicks count). Steps below 0 are the line as it was found from the sound before the call only, those from 0 on its best smooth way on.
"""
import csv, os, pathlib, sys
import numpy as np
from multiprocessing import Pool

HERE = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parents[1] / "gulf-fast-start")]
PAST = 60                                         # steps kept from before the call
LINES, STEPS = "line encounter deployment call clock second start delay own_ms way caller".split(), "line step ms value".split()


def job(a):
    import follow as f, leaving as l, listeners as L
    from score import delay, heard, key, readable
    e, _, C = a; on, _ = L.moments(C); a0 = C[0]["clock"] - L.AROUND; long = C[-1]["clock"] + L.AROUND - a0; T, holes = L.kept(C, a0, long); o = []
    for s, _, r in on:
        k = int((s - a0) / l.COLUMN); x = L.around(T, holes, k)
        if x is None: continue
        V, H, n = x; own = [(c["clock"] - s, delay(c)) for c in C if 0 <= c["clock"] - s < 60 and readable(c) and heard(c)]
        for h in H:
            m = f.after(V, h, n); near = [d for _, d in own if abs(d - m["delay"]) < L.SAME]; k0, y, v = int(h[-1, 0]), float(h[-1, 1]), int(h[-1, 2]); X, _ = f.path(V, k0, y, v, 1, f.AHEAD + n - 1 - k0); c = f.along(V, k0 + 1 + np.arange(len(X)), X)
            o.append((dict(encounter=e, deployment=r["deployment"], call=key(r), clock=round(s, 3), second=round(float(r["gaps"].split()[0]) / 1e3, 4), start=round(a0 + k * l.COLUMN - s, 4), delay=round(float(m["delay"]), 4), own_ms=near[0] if near else "", way=round(float(m["way"]), 4), caller=" ".join(f"{d:.1f}@{t:.1f}" for t, d in own)),
                      [(int(q[0]) - n, q[1] * l.BIN, q[3]) for q in h[-PAST:]] + [(k0 + 1 + i - n, X[i] * l.BIN, c[i]) for i in range(len(X))]))
    return o


def make():
    import listeners as L
    E = [x for x in L.encounters() if not x[1]]; E.sort(key=lambda x: x[2][0]["clock"] - x[2][-1]["clock"])
    with Pool(4) as p: R = sorted((r for o in p.imap_unordered(job, E, chunksize=1) for r in o), key=lambda r: (r[0]["encounter"], r[0]["clock"], r[0]["delay"]))
    L.write(HERE / "lines.csv", [dict(r, line=i) for i, (r, _) in enumerate(R)], LINES); L.write(HERE / "steps.csv", [dict(line=i, step=k, ms=round(float(x), 2), value=round(float(c), 2)) for i, (_, S) in enumerate(R) for k, x, c in S], STEPS); print(len(R), "lines at", len({r["call"] for r, _ in R}), "bouts of", len({r["encounter"] for r, _ in R}), "encounters")


def table():
    """Lines that the eye and the caller's echo leave in, with their steps."""
    out = {r["call"] for r in csv.DictReader(open(HERE.parent / "looks.csv")) if r["eye"] == "not"}; R = [dict(r, at={}, value={}) for r in csv.DictReader(open(HERE / "lines.csv"))]
    for s in csv.DictReader(open(HERE / "steps.csv")): r = R[int(s["line"])]; r["at"][int(s["step"])] = float(s["ms"]); r["value"][int(s["step"])] = float(s["value"])
    return R, [r for r in R if r["call"] not in out and not r["own_ms"]]


def slope(r, k): return (r["at"].get(k + 23, np.nan) - r["at"].get(k, np.nan)) / 115.       # ms/s over 23 steps from step k on


def count():
    R, Q = table(); P = {(r["call"], r["delay"]): r for r in csv.DictReader(open(HERE.parent / "listeners.csv")) if r["training"] == "0" and r["what"] == "bout" and r["delay"]}; w = np.array([float(r["way"]) for r in Q]); same = {(r["call"], r["delay"]) for r in R} == set(P) and all(r["way"] == P[r["call"], r["delay"]]["way"] for r in R)
    print(f"{len(R)} lines, the same as in listeners.csv, way for way: {same}. {len(Q)} of them at {len({r['call'] for r in Q})} bouts are left when the eye and the caller's own echo have spoken")
    late = np.array([float(r["start"]) - float(r["second"]) for r in Q]); b = np.array(list({r["call"]: x for r, x in zip(Q, late)}.values())); print(f"Step 0 begins {-b.max():.3f} to {-b.min():.3f} s before the second click, {-np.median(b):.3f} s in the middle; in {(b + 5 <= 0).sum()} bouts it is over by then. The middle of the step lies between {-(b.min() + 2.5):.2f} s before and {b.max() + 2.5:.2f} s after the second click")
    first = np.array([next(k for k in range(9) if x + 5 * k > .001) for x in late]); print(f"The first step that lies wholly after the second click is step {', '.join(f'{k} for {(first == k).sum()} lines' for k in np.unique(first))}\n\nSlope over 115 s from a later step on, against the published one from step 0 on\n   from                      lines  correlation  middle change, ms/s  same sign")
    for name, k in (("first step after click 2", first), ("step 2", first * 0 + 2), ("step 3", first * 0 + 3), ("step 6 (half a minute)", first * 0 + 6)): x = np.array([slope(r, int(j)) for r, j in zip(Q, k)]); ok = np.isfinite(x); print(f"   {name:24s} {ok.sum():6d} {np.corrcoef(x[ok], w[ok])[0, 1]:12.3f} {np.median(abs(x - w)[ok]):20.3f} {(np.sign(x) == np.sign(w))[ok].mean():10.0%}")


if __name__ == "__main__": make() if sys.argv[1:] == ["make"] else count()
