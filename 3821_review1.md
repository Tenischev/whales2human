<!-- claude-projects-attribution: {"github_login":"Tenischev"} -->
## One claim, suggestion or correction

- New track. It goes on from [T-2959](https://github.com/DenisSergeevitch/whales2human/blob/main/theories/current/seabed-copy.md) (what does the ground do to a click?) and [T-2975](https://github.com/DenisSergeevitch/whales2human/blob/main/discoveries/distil-echoes.md) (our echo remover). **This branch stands on main** and waits for none of our other pull requests
- Owner: @Tenischev, who had the idea of the two numbers. Claude Code (Claude Opus 5.6) wrote the plan, the programs and the page. No person has checked them
- Type: planned test. Suggested decision: accept as held, with its limit: two of eight places carry it. The progress bar stays
- One sentence: at one mooring the sea floor sends back about as much of a sperm whale's click on other days, and about as late

Read `discoveries/two-numbers.md` first. Every place, every control and a reason for each recording far from its place are in `experiments/two-numbers/details.md`.

## Evidence

- **Prediction:** both numbers are more alike within one place than between places, chance .025 or less
- **Plan:** public with all programs at 06:03:25 UTC on 27 December ([version](https://github.com/Tenischev/whales2human/blob/24354415b2/experiments/two-numbers/plan.md)). Then the sound was read, and counted at 06:43:42 UTC ([version](https://github.com/Tenischev/whales2human/tree/d0a09f5f1c/experiments/two-numbers))
- **Data:** 217 hourly files of the Gulf of Mexico, recorded by BOEM, Cornell University and WHOI (SRHGOM, terms of NCEI, linked and not copied), 276 GB, 18 recorders at 8 places, each with SHA-256. 87 of them we had opened before for the length and the distance of whales (T-2975). The first version of the plan missed that. A note before the count says it
- **Units:** 249 whales in 97 recordings of 14 recorders. The unit is the recording, with the middle of its whales. 20 of the 249 could be a second track of the same animal. Counted once, both rules hold the same

| Asked | What comes back | How late | In plain words |
| --- | ---: | ---: | --- |
| **The two rules of the plan** | **.00005** | **.00005** | held, none of 20,000 lots does as well |
| Without the 87 hours opened before | .0030 | .0002 | the same |
| Noise, loudness, angle, distance and depth of the whale taken out | .0021 | .00015 | none of them does it |
| Without the two places S3 moved and S9 | .46 | .66 | **these two carry it, the other six cannot be told apart** |
| The recorder as the unit, 11 at 8 places | .30 | .037 | not shown. So by the plan we say *one mooring*, not *one place* |
| The first return alone, near to the number of T-2959 | .050 | | not shown to belong to the place |

- **At S3 moved and S9** about -18 dB comes back, three times as much as elsewhere, and .86 to .89 of it later than .15 ms. The other six places have -22 to -29 dB and .43 to .80
- **The ground makes the click longer everywhere:** in the middle recording two thirds of what comes back come later than a copy of the click would. T-2975 takes only a copy out, and now says so
- **What speaks against us, found after the count and told in dated notes of the plan.** The whale's own second pulse stands in the window of the echo in 54 of 249 whales. Without them both rules hold the same. S9 was heard with one recorder box only, and that box also stood at S3 moved. At S3 moved another box gives the same numbers, at S9 it stays open
- **Two delays, asked in review.** The cut at 22 degrees (5 ms) asks the strongest return, which the program follows. The window of the echo and the angle that is taken out begin at the first return, up to a third earlier. After this shift 58 of 249 whales lie below 22 degrees, 41 of them with their own second pulse in the window. Without the 58 both rules hold (.0001 and .00015, 191 whales), but then they need S3 moved (without it .039 and .071)
- **Every minute with both delays** is in `experiments/two-numbers/minutes.csv` (1,798 minutes, asked for by @lwroo)
- **76 further hours for that question of the box** (97 GB, no vote): the other box gives .31 at a third place and .88 at S3 moved. But 18 of the 23 lines there are probably ships' propellers and no whales. In the test it is at most 5 of 249, and both rules hold without them
- **Also after the count:** the course of the echo goes with the place (chance .0001) and not with the box (.54)
- **26 of 97 recordings lie far from their place.** All stay in the count, each is listed with what we see there, for 5 we have no reason
- **Not part of this:** callers, listeners and behavior. It is about how sound reaches a microphone
- **Claim limit:** the numbers do not name the ground. World maps say mud at all eight places, samples at the six that have some. Nothing here says that whales are heard better with it. That is the next test
- **Replay:** `experiments/README.md`, section "Two numbers for the ground" (one minute, no sound needed)

## Before requesting review

- [x] LOG.md, DISCOVERY_REVIEWS.md and SOURCES.md updated, all with the number of this pull request
- [x] README discovery table: one row added. Progress bar unchanged
- [x] Earlier results stay as they are. T-2959 and T-2975 get one passage each that points here. The details and the plan of T-2959 get two sentences on its sources that were missing there
- [x] No private, sensitive or unlicensed files. No sound is copied

🤖 Generated with [Claude Code](https://claude.com/claude-code)
