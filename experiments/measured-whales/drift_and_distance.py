#!/usr/bin/env python3
"""What does the drift of a surface echo at a far microphone tell? Depth and distance together. Looked at on 27 December 2026, after #4010 (@crimeacs) and its review (@siriusfreak).

    python3 drift_and_distance.py ../echo-direction/far/bahamas-direction.csv > drift_and_distance.txt          the table is that of #4010

An echo off the surface comes T = root(h^2 + (u + z)^2) / 1514 - root(h^2 + (u - z)^2) / 1495 s after its click: h is the distance over the ground, u the depth of the microphone, z that of the whale (depth.py).
So T grows when the whale goes down. It also grows when the whale comes nearer. Here the drift is reckoned from both and compared with the drift that was heard.
30 March 2002, one whale: the 77 pieces of two minutes of #4010 at four microphones. Drift, change of depth and change of distance are theirs. Where the whale is comes from depth.csv for the first 560 s, and later from their changes, added up.
25 March 2002, four whales: the lines of this folder (minutes.csv, depth.csv). The drift is that of one line of a minute at one microphone.
The change of depth is that at the OTHER microphones within 60 or 90 s, one straight line with a step for each microphone. The change of distance comes from arrival times.
Not planned: looked at afterwards, on whales that both sides knew. The depth comes from the echoes of the other microphones on both days, because arrival times at microphones that all stand on the ground hardly tell it (details.md).
"""
import csv, math, pathlib, sys
from collections import Counter
import numpy as np

UNDER = dict(G=1530.55, H=1556.14, I=1553.58, J=1361.93, A=1687.63, B=1677.27, C=1627.08, E=1670.99, F=1633.92); FAST, SLOW, WITHIN = 1.514, 1.495, 60.     # m; m/ms; s
rows = lambda f: list(csv.DictReader(open(f)))


def reckon(u, h, z, down, away):
    """Drift in ms/s from the change of depth and of distance in m/s, and the part of the depth alone."""
    far, near = math.hypot(h, u + z), math.hypot(h, u - z); a = down * ((u + z) / far / FAST + (u - z) / near / SLOW); return a + away * h * (1 / far / FAST - 1 / near / SLOW), a


def say(name, P):
    x = np.array([[p["heard"], p["both"], p["alone"]] for p in P]); r = lambda i: np.corrcoef(x[:, 0], x[:, i])[0, 1]; print(f"{name}: {len(P)} pieces, whales {dict(Counter(p['whale'] for p in P))}\n   heard against reckoned from depth and distance {r(1):+.2f}, from depth alone {r(2):+.2f}; middle difference {np.median(np.abs(x[:, 0] - x[:, 1])):.3f} ms/s")
    for v in (.05, .1, .2): q = [p for p in P if abs(p["both"]) >= v]; print(f"   depth and distance ask for {v} ms/s or more: same sign heard {sum(p['heard'] * p['both'] > 0 for p in q)} of {len(q)}")
    for v in (.2, .3): q = [p for p in P if abs(p["heard"]) >= v - 1e-9]; print(f"   {v} ms/s or more heard: the depth goes that way {sum(p['heard'] * p['down'] > 0 for p in q)} of {len(q)}")
    q = [p for p in P if abs(p["down"]) >= .2]; w = [p for p in q if p["heard"] * p["down"] <= 0]; print(f"   depth changes by .2 m/s or more: the drift says so {len(q) - len(w)} of {len(q)}. The others:"); [print(f"      {p['whale']} at {p['microphone']}, {p['s']:.0f} s: depth {p['down']:+.2f} m/s, distance {p['away']:+.2f} m/s, heard {p['heard']:+.3f}, reckoned {p['both']:+.3f} ms/s, depth alone {p['alone']:+.3f}") for p in w]


def first(theirs, D):
    D = [r for r in D if r["day"] == "practice"]; P = []
    for m in "GHIJ":
        B = sorted(((float(r["start_s"]) + 60, float(r["depth_rate_m_s"]), float(r["range_rate_m_s"]), float(r["delay_drift_ms_s"])) for r in theirs if r["microphone"] == m)); own = sorted((float(r["s"]), float(r["over_ground"])) for r in D if r["microphone"] == m); deep = sorted((float(r["s"]), float(r["depth"])) for r in D); h = z = None
        for i, (t, down, away, heard) in enumerate(B):
            if t <= own[-1][0] or h is None: h, z = float(np.interp(t, *zip(*own))), float(np.interp(t, *zip(*deep)))
            else: step = t - B[i - 1][0]; h += step * (away + B[i - 1][2]) / 2; z += step * (down + B[i - 1][1]) / 2
            both, alone = reckon(UNDER[m], abs(h), z, down, away); P.append(dict(whale="O", microphone=m, s=t, down=down, away=away, heard=heard, both=both, alone=alone, h=h, z=z))
    return P


def second(folder, D, within):
    drift = {(r["microphone"], r["whale"], float(r["s"])): float(r["drift"]) for r in rows(folder / "minutes.csv")}; D = [dict(r, s=float(r["s"]), h=float(r["over_ground"]), z=float(r["depth"])) for r in D if r["day"] == "test" and r["depth"] not in ("", "nan")]; P = []
    for r in D:
        own = [q for q in D if q["whale"] == r["whale"] and q["microphone"] == r["microphone"] and abs(q["s"] - r["s"]) <= within]; o = [q for q in D if q["whale"] == r["whale"] and q["microphone"] != r["microphone"] and abs(q["s"] - r["s"]) <= within]
        if len(own) < 2 or len(o) < 2 or min(q["s"] for q in o) > r["s"] - within / 3 or max(q["s"] for q in o) < r["s"] + within / 3: continue
        k = sorted({q["microphone"] for q in o}); X = np.array([[q["s"] - r["s"]] + [float(q["microphone"] == v) for v in k] for q in o])
        if len(o) <= len(k) or np.linalg.matrix_rank(X) < X.shape[1]: continue
        down = float(np.linalg.lstsq(X, np.array([q["z"] for q in o]), rcond=None)[0][0]); away = float(np.polyfit([q["s"] for q in own], [q["h"] for q in own], 1)[0]); both, alone = reckon(UNDER[r["microphone"]], r["h"], float(np.median([q["z"] for q in o])), down, away)
        P.append(dict(whale=r["whale"], microphone=r["microphone"], s=r["s"], down=down, away=away, heard=drift[r["microphone"], r["whale_of_the_ear"], r["s"]], both=both, alone=alone))
    return P


if __name__ == "__main__":
    folder = pathlib.Path(sys.argv[2] if sys.argv[2:] else pathlib.Path(__file__).resolve().parent); D = rows(folder / "depth.csv"); P = first(rows(sys.argv[1]), D)
    say("30 March, all pieces of #4010", P); say("   its first ten minutes, with places of our own", [p for p in P if p["s"] <= 560]); say("30 March, pieces that do not overlap", [p for p in P if (p["s"] - 70) // 60 % 2 == 0])
    for v in (60., 90.): say(f"25 March, change of depth within {v:.0f} s", second(folder, D, v))
