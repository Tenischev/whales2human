#!/usr/bin/env python3
"""Puts the programs together that this test runs.

    python3 work.py WORK            fills the folder WORK, which has to be new or empty. Then run everything there
    python3 work.py WORK samoa      the same with the tables of round two (samoa/) in place of those of round one
    python3 work.py WORK mended     the same with the tables of the second reading (mended/), for which a fault of the call finder was mended

The programs of ../gulf-fast-start come first, with 200,000 samples a second where 197,368 is written out. The programs and tables of this folder win over them.
"""
import pathlib, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
work = pathlib.Path(sys.argv[1]); work.mkdir(parents=True, exist_ok=True)
if any(work.iterdir()): sys.exit(f"Nothing done: there are files in {work}, and work.py could write over them. Name a new folder")
GONE = 'and r["back_rise"] >= RISE and r["back_db"]', 'and r["top"] is not None and r["back_rise"] >= RISE and r["back_db"]'      # score.py: where the recorder wrote noise at full scale (American Samoa) nothing can be read after the clicks
for p in (HERE.parent / "gulf-fast-start").glob("*.py"): (work / p.name).write_text(p.read_text().replace("197368", "200000").replace(*GONE))
tables = [HERE / "deployments.csv", *(HERE / sys.argv[2]).glob("*.csv")] if sys.argv[2:] else HERE.glob("*.csv")      # of round one nothing but the list of recorders goes to another round
for p in [*HERE.glob("*.py"), *tables]: shutil.copy(p, work / p.name)
for name in ("calls.csv", "recount.csv", "deep.csv"):               # second.py and recount_second.py want the tables of a first round here. There is one round only, so all calls are "new" to them: whole.csv
    (work / name).write_text((HERE.parent / "gulf-fast-start" / name).read_text().split("\n")[0] + "\n")
print(len(list(work.glob("*.py"))), "programs in", work)
