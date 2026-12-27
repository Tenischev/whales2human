<!-- claude-projects-attribution: {"github_login":"Tenischev"} -->
## One claim, suggestion or correction

- Follow-up of [T-2975](https://github.com/DenisSergeevitch/whales2human/blob/main/discoveries/distil-echoes.md) (take the echoes out), [T-2891](https://github.com/DenisSergeevitch/whales2human/blob/main/discoveries/echo-and-waves.md) (waves), #3821 and #3987 (two numbers for the ground). **This branch stands on #3987, which stands on #3821, and holds their commits.** Please merge those two first
- Owner: @Tenischev, who asked whether the echo tools are robust and wanted all five steps tried at new recordings. Claude Code (Claude Opus 5.6) wrote the plan, the programs and the page. No person has checked them
- Type: planned test, all settings locked in public before the sound was read. Three of five steps held, one is not shown in full, one is undecided
- One sentence: at 296 new recordings from ten places at Pacific islands our tools find whales by their echoes (5.6 of 100 lines false), tell far ones from near ones (-.60) and rough sea from calm (+.33), but the remover takes out 71 of 100 lines of echoes where 80 were asked, and the two numbers for the ground had too little to compare

Read `discoveries/echo-steps.md` first. The method with every rule and constant, every place and every side count are in `experiments/echo-steps/details.md`.

## Evidence

- **Prediction:** five steps, each with its own rule and verdict, in the table
- **Plan:** public with all programs and lists at 16:24:57 UTC on 27 December ([version](https://github.com/Tenischev/whales2human/blob/f98b112f75696cdd6ae2f4d9686702854c55a201/experiments/echo-steps/plan.md)). **One list was changed after it, before any count:** the 528 stretches with calls held no call, which T-3086 had known. A second list of 587 stretches around confirmed calls was public with a dated note at 17:36:36 UTC. So the calls are not new sound. The tables of the reading were public at 17:43:28 UTC ([version](https://github.com/Tenischev/whales2human/tree/727ec9f5fe2477b67e8cea70df87cc376dae4abc/experiments/echo-steps/new)), and only then the weather was fetched and the count made, once
- **Data:** 297 whole recordings, one of which cannot be read, 50 by lot and 1,115 stretches of four minutes, NOAA Pacific Islands Fisheries Science Center ([doi:10.25921/69ge-bc95](https://doi.org/10.25921/69ge-bc95), linked and not copied), each recording with SHA-256. Nobody in this project had looked for echoes in the 297 and the 50 at full quality. Wind: ERA5
- **Units:** the recording (for calls the stretch) is drawn by lot for the ranges of steps 1 to 3, the day within a recorder for step 4, the hydrophone at a place for step 5

| Step | What had to come out | What came out | Verdict |
| --- | --- | --- | --- |
| 1 Find | at most 10 false lines for 100, upper end 15 | 201 for 3,575 = 5.6 (3.4 to 8.2) | **held** |
| 2 Take out, all six: | | | **not shown in full** |
| lines of hunting whales gone | 80 of 100, lower end 70 | 906 of 1,270 = 71.3 (65.7 to 76.4) | **no** |
| the same cuts 40 ms too late | at most 30 | 7.2 | yes |
| strange clicks laid in, still found | 95, lower end 90 | 5,739 of 5,779 = 99.3 | yes |
| sure echoes of calls gone | 80, lower end 70 | 36 of 36 | yes |
| calls that are no echo, the same | 95, lower end 90 | 38 of 39 | yes |
| strange calls laid in, still found | 80 | 15 of 16 | yes |
| 3 Distance against swallowed tones | 99 of 100 draws below 0 | -.60 (-.76 to -.37), 157 whales | **held** |
| 4 Waves against wind | chance .01 | +.33, chance .002, 86 recordings | **held** |
| 5 Two numbers, old against new | chance .025, five hydrophones | two hydrophones | **undecided** |

- **Strongest competing explanations:** the remover makes lines vanish wherever it cuts (no, 7.2 of 100 with cuts beside the echo), its whole gain comes from listening again (no, the old cut in three rounds takes 64.1), wind changes the noise and not the echo (with the noise taken out +.21 is left, for the height of the waves +.39)
- **Against us:** without Saipan the waves miss their rule (chance .019). Our forecast had called step 2 safe. The remover of the test does not listen to clicks below 22 dB. Where a line is gone, half of its loudest echoes or more are still there (counted afterwards). Only Ladd Seamount was new to us at full quality, the other nine places had been read at other times. Eight whales that seem 10 to 14 km away are probably near and shallow
- **Changed after the count, without a vote,** and checked on all 179 clean recordings: the remover listens to faint clicks (95 of 100 lines gone in the new sound, 98 in the known), and the finder looks twice (0.9 of 100 lines false instead of 5.6, and 1.6 instead of 6.7 in the known sound). The loudest echoes fare a little worse. A locked test in the Atlantic comes next
- **Replay:** `experiments/README.md`, section "All five echo steps at new recordings" (about two minutes, no sound needed). A second program gives the same numbers

## Before requesting review

- [ ] LOG.md, DISCOVERY_REVIEWS.md and SOURCES.md updated. The number of this pull request goes in right after it is open
- [x] README.md: one sentence each in the rows of T-2891 and T-2975. No new row, no progress
- [x] Earlier results stay as they are. `distil-echoes.md` and `echo-and-waves.md` get a line with a link to this test
- [x] No private, sensitive or unlicensed files. No sound is copied

🤖 Generated with [Claude Code](https://claude.com/claude-code)
