# The Gulf's listeners, line by line and every 5 s

25 December 2026, @Tenischev with Claude. An addition to [after a call](../plan.md) ([#2886](https://github.com/DenisSergeevitch/whales2human/pull/2886)), made because [#3117](https://github.com/DenisSergeevitch/whales2human/pull/3117) and [#3122](https://github.com/DenisSergeevitch/whales2human/pull/3122) use `listeners.csv` again and name what it lacks. It sits on this branch until the next round of #2886.

| File | What it holds | SHA-256 |
| --- | --- | --- |
| `lines.csv` | 334 lines at 207 of the 385 bouts of the test (the others have none): call, times of its first two clicks, delay, slope, and the caller's own echoes with their times | `8b69c180a7fa727e0116284f2e2f2c40e83f460c2b14d30b7aaab4a9fda1e031` |
| `steps.csv` | where each line was in every 5 s, from five minutes before to three minutes after, and how clearly the echo was heard | `2e52c823548332129537f524c8a9ae7a15fa4c28118c703a10506dff4bb41bfa` |
| `pairs.csv` | every two lines of one bout: do their echoes follow the same clicks (one whale) or different ones (two)? | `03b088b1253a004555c9731cb1e46210dc125baa7e084f205b877af3bce68f50` |
| `results.txt` | what the four programs print | |

What they say:

- **The timed lines are the published ones.** All 334 come out again, slope for slope. A slope that starts after the second click exists for all 298 lines in use and is nearly the same (likeness .996).
- **Two lines 30 ms or more apart are two whales.** Of the 66 pairs of #3117 the echoes follow different clicks in 51, the same clicks in none, 15 are open. Of all 146 pairs of lines in use three come from one whale. Two of them lie 12 ms apart, where the copy of the echo off the ground belongs (at most 13.3 ms, [#2959](https://github.com/DenisSergeevitch/whales2human/pull/2959)); the third, 146 ms apart, is unexplained. So `listeners.csv` counts a few whales twice.
- **The rule of #3117 could hardly have been met.** With made-up answers of both whales at every bout it passes in 8 of 100 tries.
- **A slope mixes up and down with nearer and farther.** In the middle a metre of depth moves the echo by .61 ms, a metre of distance by .12 ms.
- **The recorder's clock is a safe limit.** The direct way from caller to recorder is the quickest, so no answer can show there before the call itself. An answer without delay shows at most twice the listener's distance, over the speed of sound, after it: 2.2 s in the middle of 707 whales, below 5.6 s for 95 of 100.

Limits: the sound was read before the rounding fault in the noise level of `whale.py` was mended ([#2975](https://github.com/DenisSergeevitch/whales2human/pull/2975)). The recordings are those of `listeners.csv`, [SRHGOM](../../../SOURCES.md#srhgom-gulf-rockhopper-recordings), all heard before. No sound is copied here.

```sh
KEEP=folder python3 timed.py make     # lines.csv and steps.csv; KEEP holds the clicks of every four minutes, what is missing is read from the archive
KEEP=folder python3 pairs.py          # pairs.csv
python3 timed.py
python3 pairs.py count
python3 seen.py
python3 way.py minutes.csv.gz moorings.csv     # from distil-echoes (#2975) and seabed-copy (#2959)
```

Python 3.12 with numpy 2.5, numba .68 and scipy 1.18.
