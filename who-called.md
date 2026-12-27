## One claim, suggestion or correction

- New track, after [T-2686](https://github.com/DenisSergeevitch/whales2human/blob/main/discoveries/who-clicks.md) and [T-2908](https://github.com/DenisSergeevitch/whales2human/blob/main/theories/failed/voice-vote.md): does the sound of a call say who made it, beyond "the last one calls again"? **This branch stands on main** and waits for none of our other pull requests
- Owner: @Tenischev, who set the goal: make the first step of the project, "who made the call?", safer. Claude Code (Claude Opus 5.6) wrote the plan, the programs and the page. No person has checked them
- Type: planned test. Suggested decision: held for three of four rules, one row in the README. The progress bar is unchanged, because known recordings pass no check. A proposal, not made here: the text of HEAR could go on "The sound of the clicks tells it in 77 of 100 cases off Hawaii, with two whales to choose from"
- One sentence: off Hawaii the sound of a call's clicks at one microphone names the right one of two whales in 77 of 100 cases, also when the other whale called later, but it is not shown to improve on the simple guess that the last whale calls again

Read `discoveries/who-called.md` first. Every wrong answer and every check is in `experiments/who-called/details.md`.

## Evidence

- **Changed after the [review](https://github.com/DenisSergeevitch/whales2human/pull/3137#pullrequestreview-6516014607) by @DenisSergeevitch, 26 December.** It is right: `rows.py` and `reread.py` could overwrite and remove a file of somebody else in the folder that they are given. Now `rows.py` makes a new folder of its own there for each minute and `reread.py` a new file, and nothing else is touched. `foreign_files.py` checks it: files of others, also under the old names, survive a normal run, a wrong checksum, a file that is no sound and a missing one. With the old programs 6 of these 8 cases did harm. 17 real minutes, one of each encounter, give the same strings as before. No number and no verdict changes
- **Plan:** public at 22:14:11 UTC on 25 December ([version](https://github.com/Tenischev/whales2human/blob/da476069356eff8c019293a0a8d8b3936fccac2b/experiments/who-called/plan.md)), before any call outside the practice day was compared. After the first count we found a fault in our rule 1, wrote rule 4 and made it public at 22:19:00 ([version](https://github.com/Tenischev/whales2human/blob/c3e8ec3405ea03297fc8b8cf044b1a2511988767/experiments/who-called/plan.md)), before its own count at 22:19:14
- **Data:** NOAA PIFSC, HICEAS 2017, towed line of hydrophones ([S08](https://github.com/DenisSergeevitch/whales2human/blob/main/SOURCES.md#s08-hawaiian-array)), 395 minutes, 1,089 calls from the table of T-1539 by @yesetsissenov. SHA-256 of every file in `recordings.csv`
- **How a case is judged:** a new call is held against the last call from its own direction and the last one from another direction. The sound comes from one hydrophone, the direction from the whole line. They share no number

| Question (95% ranges: encounters by lot; stretches of five minutes by lot) | Result | Held? |
| --- | --- | --- |
| 1. Does the sound tell whether the last caller goes on? Asked .75 | **.83** (.78 to .96; .70 to .93) | held, but the rule was badly built: an ear that only knows the time passes it, too |
| 2. Does it name the right one of two whales? Asked 75 of 100 | **77** (73 to 82; 71 to 84), 185 of 240 | held |
| 3. Does it help the rule "the last one calls again"? | **+2.1** (0.0 to 4.8; −1.6 to 6.6) | **not held** |
| 4. The same as 2 when the other whale's call is always the later one? Asked 60 | **69** (62 to 75; 59 to 79), 85 of 123 | held |

- **Independent units:** 8 encounters of one survey, July to October 2017. The largest has 82 of the 240 cases, without it 79 of 100. If every encounter counts the same it is 79 (68 to 90) and under rule 4 77 (66 to 89). The recordings were known, the question is new
- **Strongest rivals:** "whatever was heard last" (rule 4). Loudness, length, number of clicks and rhythm name 53 to 59 of 100. Voices dealt out by lot 50
- **What speaks against us:** "the last one calls again" alone is right in 205 of 240. Where both earlier calls are about equally old, nearly three minutes in the middle, the sound is right in 73 of 116. But 22 of these stand in the other counts, too, as @alitsvin [found](https://github.com/DenisSergeevitch/whales2human/pull/3144). Of the 94 others it is right in 56, 60 of 100 (54 to 66; 47 to 72), and the younger call in 52. That can be chance. Among the calls that the card of T-1539 calls *likely* rule 1 comes to .68, with only 7 turns. With more than two whales around the sound is right in 70 of 129
- **Is the judge right?** The ship moves, so one place changes its direction. In the 143 cases without any such doubt the sound names 83 of 100. Counted after the test, a lead and no result
- **No sample left out:** all 240 and all 123 cases are in the picture and in a table. Every wrong answer gets a reason, four stay unexplained
- **Checks:** a second program and a second reading of the sound by us, the replay by @siriusfreak and a program by @crimeacs give the same four verdicts. The sound does not go by the recording: where the one-minute file of the new call cannot tell the two earlier ones apart, it is right in 90 of 115 cases, and in 65 of 94 under rule 4 (`same_file.txt`, counted afterwards)
- **Claim limit:** it names a caller for some minutes, not for days. Whether we hear the body of a whale or its place in the water is open
- **Replay:** `experiments/README.md`, section "Which whale made this call" (no sound, two minutes)

## Before requesting review

- [x] LOG.md, DISCOVERY_REVIEWS.md and SOURCES.md updated, all with the number of this pull request
- [x] README discovery table: one row added. Progress bar unchanged
- [x] Earlier results stay as they are. The page of T-2686 gets one sentence that points here
- [x] No private, sensitive or unlicensed files. No sound is copied

🤖 Generated with [Claude Code](https://claude.com/claude-code)
