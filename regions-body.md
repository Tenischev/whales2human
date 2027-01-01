<!-- claude-projects-attribution: {"github_login":"Tenischev"} -->
## One claim, suggestion or correction

- Follow-up of #5021 (test off California), which is merged. This branch is on the newest main
- Owner: @Tenischev, who asked for the test in other regions. Claude Code wrote the plan, the programs and the page. No person has checked them
- Type: planned test on new recordings, all settings public before the recordings were read whole. Please review as a page about a tool
- One sentence: at Point Sur, Onslow Bay, Blake Plateau and American Samoa the newest version of our echo tools finds confirmed echoes in more half-minutes than version 3 and takes more of them out, and **both pass the marks of #5021**. The waves do not pass

Read `discoveries/four-regions.md` first. Every region is in `experiments/six-regions/details.md`.

## Evidence

- **Plan:** public with programs and list at 01:03:36 UTC on 1 January ([version](https://github.com/Tenischev/whales2human/tree/aee3b529b2652d90b1132ec31776fbed97e3d598/experiments/six-regions)). Tables public at 02:02:43, then the weather, then the count. Second programs give the same numbers
- **Data:** S-MBARC-PS, S-MBARC-ONSLOW, SNEFSC-WATBP and SPIPAN200 from NOAA's archive, linked and not copied: 120 recordings with a whale's sound and rhythm (12 recorders, 117 recorder-days on 117 different dates, 1 February 2007 to 3 May 2024) and 20 quiet ones (10 October 2008 to 14 April 2024), each with SHA-256. We had heard about a minute of each to find whales

| Step | Version 3 | Newest version | Verdict |
| --- | --- | --- | --- |
| 1 Find: half-minutes with a confirmed line | 995 | 1,624, +64 of 100 (+42 to +93) | yes |
| lines confirmed, 50 of 100 asked | 56.1 | 71.2 (64.5 to 77.1) | yes |
| lines left in shaken sound, at most 10 | 9.3 | 1.2 | yes |
| half-minutes at equal reliability | 995 | +63 of 100 (+42 to +91) | yes |
| **1 Find, all four** | | | **passed** |
| **2 Take out:** loud clicks gone at confirmed lines, lost at none | 31.3 and 0.8 of 100 | 37.4 and 1.0 | **passed** |
| **4 Waves:** tail against steepness, chance .01 asked | +.17 (.127) | +.32 (.020) | **not passed** |

Distance and ground had no vote. The 20 quiet recordings: no confirmed line with either version.

- **Regions:** more found is sure at American Samoa, Blake Plateau and Onslow Bay. At Point Sur it is not sure at equal reliability (+31, −3 to +83). Taking out is sure by itself at American Samoa and Onslow Bay, and passes without any one region, but only just without American Samoa (+4.6 (+1.2 to +9.1))
- **Two faults in our count, found after it was public:** the plan leaves half-minutes with a ship's beat out. Step 1 did so, steps 2 and 4 did not. Counted again as planned, step 2 gives the numbers above (first 27.4 and 31.1) and step 4 +.26 (.050). No verdict changes. The first output stays, marked as wrong
- **The judge is rough.** One microphone: a louder click must have a louder echo, and nothing may stand at twice the delay. It confirms 55 of 100 lines that four microphones back and 37 of 100 that they do not
- **Strongest rival:** without the question at twice the delay the gain is +20 of 100 (−2 to +46), at equal reliability −13 (−36 to +35). Those lines look like beats, 98 of 100 stand at whole multiples of one delay, by chance 36. That check was made after the count
- **Places:** six regions were looked at. The Line Islands and Tinian had too few whales. The first look took knocks for whales and was replaced before the plan. At Blake Plateau the depth of the ground is our assumption (20 m under the microphone)
- **Commands:** `experiments/README.md`, "The newest echo tools in four more regions". The counts need no sound and take about two minutes
- **Claim limit:** half-minutes with an echo are not whales. No distance, no waves, nothing about what whales do

## Before requesting review

- [x] LOG.md, DISCOVERY_REVIEWS.md and SOURCES.md updated
- [x] README.md: the row of taking echoes out links this result. No progress
- [x] `california-test.md` and `version-4.md` say that their next test is done. Earlier results stay as they were
- [x] No private, sensitive or unlicensed files. No sound is copied

🤖 Generated with [Claude Code](https://claude.com/claude-code)
