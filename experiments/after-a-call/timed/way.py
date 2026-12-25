#!/usr/bin/env python3
"""Up and down, or nearer and farther: what does the slope of a surface echo tell at the Gulf's recorders? (for #3117 and #3122)

    python3 way.py minutes.csv.gz moorings.csv

Needs two tables of our later pull requests: minutes.csv.gz of distil-echoes (#2975) and moorings.csv of seabed-copy (#2959). There the copy of the echo off the ground tells the angle of every whale, so depth and distance are both known. Prints how far the echo moves for a metre of depth and for a metre of distance, how long after a click the answer of a whale at that distance can still show at the recorder, and how the slope of whales read for 4 minutes or more splits into the two parts. An error of the angle moves the two parts against each other, so their sizes are upper values.
"""
import collections, csv, gzip, sys
import numpy as np

DEPTH = {r["deployment"]: float(r["depth_m"]) for r in csv.DictReader(open(sys.argv[2]))} | {"dep02_s7": 440., "dep04_s7": 440.}
f = lambda x: float(x) if x not in ("", None) else np.nan


def both(ms, copy, u):
    """Distance from the microphone and depth, m, from the delays of the surface echo and of the ground's copy, ms. u: depth of the microphone."""
    s = np.clip(copy / (20 / 1.5), .02, 1.); t = 1.5 * ms; r = (4 * u * u - t * t) / (2 * t + 4 * u * s); return r, u - r * s


def echo(x, z, u): return (np.hypot(x, u + z) - np.hypot(x, u - z)) / 1.5       # ms, for a whale z deep and x m away on the map


W = collections.defaultdict(list)
for r in csv.DictReader(gzip.open(sys.argv[1], "rt")): W[r["deployment"], r["file"], r["whale"]].append((f(r["minute"]), f(r["surface"]), f(r["way_right"])))
P, S, three = [], [], lambda x, n: " / ".join(f"{v:.{n}f}" for v in np.percentile(x, (25, 50, 75)))
for (d, *_), v in W.items():
    u = DEPTH[d] - 10; v = np.array(sorted(v)); v = v[np.isfinite(v).all(1)]
    if len(v) == 0: continue
    r, z = both(v[:, 1], v[:, 2], u); x = np.sqrt(np.maximum(r * r - (u - z) ** 2, 1.)); X, Z = np.median(x), np.median(z); a, b = np.hypot(X, u + Z), np.hypot(X, u - Z); P.append((np.median(r), Z, ((u + Z) / a + (u - Z) / b) / 1.5, X * (1 / b - 1 / a) / 1.5))
    if v[-1, 0] - v[0, 0] >= 4 and len(v) >= 4: n = len(v) // 3 or 1; h = lambda y: (np.median(y[:n]), np.median(y[-n:])); s = 60 * (v[-n:, 0].mean() - v[:n, 0].mean()); (x1, x2), (z1, z2) = h(x), h(z); S.append(((v[-n:, 1].mean() - v[:n, 1].mean()) / s, (echo(x2, (z1 + z2) / 2, u) - echo(x1, (z1 + z2) / 2, u)) / s, (echo((x1 + x2) / 2, z2, u) - echo((x1 + x2) / 2, z1, u)) / s))
P, S = np.array(P), np.array(S); r = P[:, 0]; print(f"{len(P)} whales (a quarter below / the middle / a quarter above)\n   distance {three(r, 0)} m, depth {three(P[:, 1], 0)} m\n   the echo moves by {three(P[:, 2], 2)} ms for a metre of depth and by {three(P[:, 3], 2)} ms for a metre of distance\n   level swimming at 1.5 m/s straight to the recorder moves it like sinking at {three(1.5 * P[:, 3] / P[:, 2], 2)} m/s")
print(f"   an answer without delay shows at the recorder at most twice the whale's distance to it, over the speed of sound, after the click: {np.median(r) / 750:.1f} s in the middle, below {np.percentile(r, 95) / 750:.1f} s for 95 of 100, below {np.percentile(r, 99) / 750:.1f} s for 99 of 100"); g = np.sign(S[:, 0])
print(f"{len(S)} whales read for 4 minutes or more: slope of the echo {three(abs(S[:, 0]), 2)} ms/s, by distance {three(abs(S[:, 1]), 2)}, by depth {three(abs(S[:, 2]), 2)}. The slope has the sign of the change in depth in {(np.sign(S[:, 2]) == g).mean():.0%}, of the change in distance in {(np.sign(S[:, 1]) == g).mean():.0%}")
