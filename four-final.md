<!-- claude-projects-attribution: {"github_login":"Tenischev"} -->
## One claim, suggestion or correction

- Follow-up of #4244 (all five echo steps at the islands), [T-2975](https://github.com/DenisSergeevitch/whales2human/blob/main/discoveries/distil-echoes.md) (take the echoes out) and [T-2891](https://github.com/DenisSergeevitch/whales2human/blob/main/discoveries/echo-and-waves.md) (waves). **This branch stands on #4244, which stands on #3987, and holds their commits.** Please merge those two first
- Owner: @Tenischev, who asked for all echo steps at the US Atlantic, too, and for cleaning every microphone. Claude Code (Claude Opus 5.6) wrote the plan, the programs and the page. No person has checked them
- Type: planned test, all settings locked in public before we opened the recordings
- One sentence: our echo tools hear one microphone of a four-microphone lander, and the four say that 70 of 100 lines of echoes are true, that the remover takes 98 of 100 lines with 0.6 of 100 real clicks, and that the distance agrees at +.67 if the four say which echo is the whale's and at +.40 if not, while a longer tail in higher waves is not shown (+.24, chance .042, .01 asked)

Read `discoveries/one-against-four.md` first. Every place and the side counts are in `experiments/one-against-four/details.md`.

## Evidence

- **Plan:** public with all programs and the list at 22:00:38 UTC on 27 December ([version](https://github.com/Tenischev/whales2human/blob/bb6e8db93effd9c49a74b76f469c4bf532eb0dc8/experiments/one-against-four/plan.md)). Tables public at 22:55:23, then the weather, then one count. No rule changed
- **Data:** 305 recordings of nine minutes, October 2019 to December 2021, seven places, drawn by lot from the tables of T-2986. ADEON and AEON, NOAA archive, linked and not copied, each with SHA-256. Others in this project had read them with four microphones. No program with one microphone of ours had
- **Units:** the day of a recorder is drawn by lot for all ranges

| Step | What had to come out | What came out | Verdict |
| --- | --- | --- | --- |
| 1 Find: false lines, time turned round | at most 10 for 100, upper end 15 | 4.1 (2.3 to 6.3) | **held** |
| lines from straight above, 100 ms later | 60, lower end 50; at most 15 | 69.6 (63.6 to 75.0); 2.3 | |
| 2 Take out: lines gone, late cuts | 80, lower end 70; at most 30 | 97.7 (96.7 to 98.6); 11.1 | **held** |
| single echoes off the list, against version 2 | more | 28.5 against 7.8 | |
| straight clicks lost | at most 3, upper end 5 | 0.6 (0.3 to 0.9) | |
| strange clicks in the echoes stay, loud and faint | 95 and 90 | 98.9 and 94.2 | |
| 3 Distance, one against four microphones | above 0, middle .67 to 1.5 | +.67 (+.49 to +.77), 1.00 | **held, rule too easy** |
| the same without help of the four, after the count | no vote | +.40 (+.11 to +.60), right whale in 52 of 100 minutes | |
| 4 Waves, tail against height | chance .01 | +.24, chance .042 | **not shown** |
| All four cleaned: same direction, still heard | 95 and 90 | 99.5 and 97.8 | **held** |

- **Strongest competing explanations:** any delay fits something in a crowd (no, 100 ms later 2.3 of 100 lines are true), the remover makes lines vanish wherever it cuts (no, 11.1 with late cuts), one place carries it (no, every rule of steps 1 to 3 holds with any place left out)
- **Against us:** one microphone finds 36 of 100 whale-minutes. 72 of 100 single echoes stay on the list of clicks. 108 of 305 recordings are clean. 43 of 100 distances are off by more than a factor of 1.5. The wind gives +.51 for the waves, but we had asked for the height, and noise explains about half of it
- **Changed after a check by @abarsegov:** the four microphones had helped to choose the line in step 3, and that alone nearly guarantees the agreement. The page says so now and gives the count without that help (`blind_four.py`)
- **Replay:** `experiments/README.md`, section "One microphone against four" (about six minutes, no sound needed)

## Before requesting review

- [x] LOG.md, DISCOVERY_REVIEWS.md and SOURCES.md updated, all with the number of this pull request
- [x] README.md: one sentence each in the rows of T-2891 and T-2975. No new row, no progress
- [x] Earlier results stay as they are. `distil-echoes.md`, `echo-and-waves.md` and `echo-steps.md` get a line with a link to this test
- [x] No private, sensitive or unlicensed files. No sound is copied, but 60 single clicks of 7 ms as numbers, for the strangers

🤖 Generated with [Claude Code](https://claude.com/claude-code)
