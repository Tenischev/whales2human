#!/usr/bin/env python3
"""Does the sound only know the recording, and not the whale? No vote.

    python3 same_file.py every-case.csv clock-every-case.csv same-age.csv > same_file.txt

The calls stand in files of one minute each. If the calls of one file resembled each other for a reason of their own, for example the noise of that minute, the sound would lean to the earlier call that lies in the file of the new one. @alitsvin wrote in #3144 that a common file and a short time go together in these tables.
So here the cases of the three counts are split by the file. Where both earlier calls lie in the file of the new one, or neither does, the file cannot tell them apart. Written on 26 December 2026, after the counts.
"""
import csv, sys
import numpy as np

import clock, pieces as d

COUNTS = "Rules 1 to 3", "Rule 4, the other whale's call is always the younger one", "Two earlier calls about equally old"


def main(*tables):
    file = {(c["encounter"], c["start"]): c["file"] for c in d.chosen()}
    for name, path in zip(COUNTS, tables, strict=True):
        R = [r for r in csv.DictReader(open(path)) if r["right"]]; K = [(r["encounter"], *({"start": r[c]} for c in ("call", "own_call", "other_call")), False, float(r["own_s"]), float(r["other_s"])) for r in R]; z = np.array([float(r["score"]) for r in R])
        assert all((x > 0) == (r["right"] == "1") for x, r in zip(z, R)); new, own, other = (np.array([file[k[0], k[i]["start"]] for k in K]) for i in (1, 2, 3)); a, b = own == new, other == new
        print(name)
        for words, s in (("both earlier calls lie in the file of the new one, or neither does: the file cannot help", a == b), ("   both do", a & b), ("   neither does", ~a & ~b), ("only the right one does: the file helps", a & ~b), ("only the wrong one does: the file misleads", ~a & b)): clock.say("   " + words, [k for k, q in zip(K, s) if q], z[s])


if __name__ == "__main__": main(*sys.argv[1:])
