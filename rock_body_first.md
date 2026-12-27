<!-- claude-projects-attribution: {"github_login":"Tenischev"} -->
## One claim, suggestion or correction

- Follow-up of #3821 (two numbers for the ground, Gulf of Mexico) and of [T-2959](https://github.com/DenisSergeevitch/whales2human/blob/main/theories/current/seabed-copy.md). **This branch stands on #3821 and holds its commits,** because it uses its programs. Please merge #3821 first. If something changes there, I bring it in here
- Owner: @Tenischev, who had the idea of the two numbers and chose this test. Claude Code (Claude Opus 5.6) wrote the plan, the programs and the page. No person has checked them
- Type: planned test. First question undecided, second one not shown
- One sentence: Beside Pacific islands it stays undecided whether the two numbers of the ground's echo belong to the place (only three places had enough hydrophones, and two at one place differ nearly as much as two at different places), and a ship's sonar does not foretell how much comes back

Read `theories/current/rocky-islands.md` first. Every place, every control and every change of the plan are in `experiments/rocky-islands/details.md`.

## Evidence

- **Prediction:** at one place two hydrophones give more alike numbers than at two places (chance .025 for one number and .05 for the other, ten hydrophones at four places or more), and more comes back where a ship's sonar hears a stronger ground (rank correlation over six sites or more, .05)
- **Plan:** public with all programs at 10:26:09 UTC on 27 December ([version](https://github.com/Tenischev/whales2human/blob/8104a4a1eab40031f0cb0de4b3cc5638bffb1233/experiments/rocky-islands/plan.md)). **Six changes before the count,** each a dated note, none with a number of an echo in the new sound at hand. The whales' numbers were public at 12:45:34 UTC ([version](https://github.com/Tenischev/whales2human/tree/457b56965992229b1308050931ad1e891ff39fb1/experiments/rocky-islands)), and only then the ship's sonar was read
- **Data:** 943 recordings from 43 recorders at ten places, 290 GB, NOAA Pacific Islands Fisheries Science Center ([doi:10.25921/69ge-bc95](https://doi.org/10.25921/69ge-bc95), linked and not copied), each with SHA-256. None had been opened by us at full quality before. 20 files of ship's sonar (NOAA NCEI, [doi:10.7289/V56T0JNC](https://doi.org/10.7289/V56T0JNC), CC0)
- **Units:** 237 whales in 129 recordings from 18 hydrophones at ten places, six of them at two places. A hydrophone at one place is the unit of the first rule, with three recordings or more and at places with two or more of them: 11 at 3 places. The second counts sites with five recordings or more: 6

| Question of the plan | Result | Verdict |
| --- | --- | --- |
| Two hydrophones at one place more alike than at two places? | what comes back: chance .22, the stretch: .11 | **undecided,** 3 places instead of 4 |
| More comes back where a ship's sonar hears a stronger ground? | rank correlation +.26 over 6 sites, chance .33 | **not shown** |

- **How sure?** The first count finds places that differ as much as on known sound in 26 and 34 of 100 tries only. With the known recordings added there are 13 hydrophones at 4 places, and it is still no yes (.29 and .039, counted afterwards)
- **Strongest competing explanation** for a yes would have been the hydrophone itself. The four hydrophones that lay at two places differ from themselves by 5.9 dB there, two hydrophones at one place by 4.7 dB, any others by 5.7 dB
- **Found after the count, exploratory:** a hydrophone keeps its two numbers where it lies. The first half of its recordings foretells the second half, .51 for what comes back and .88 for the stretch (rank correlation, 13 hydrophones, chance .04 and .0001)
- **Beside the rules, without a vote:** the stretch goes with the ship's sonar, +.94 over the six sites (.017 to either side). That is a lead for a new plan and no result. Other ways of counting give -.09 to +1.00, and within one place the sonar does not know which hydrophone hears the longer echo (8 of 12 pairs, by lot 6)
- **Against us:** the changes before the count gave the second question its six sites. As the plan first stood both would have been undecided. 24 recordings lie far from their place, each with what we see in it in the details. In 17 whales the strongest return lies outside the window
- **Not part of this:** callers, listeners and behavior. It is about how sound reaches a microphone
- **Replay:** `experiments/README.md`, section "Two numbers for the ground at rocky islands" (a minute and a half, no sound needed)

## Before requesting review

- [ ] LOG.md, DISCOVERY_REVIEWS.md and SOURCES.md updated. The number of this pull request goes in as soon as it exists
- [x] README.md: one sentence in the row of #3821, which this qualifies. No new row, no progress check moves
- [x] Earlier results stay as they are. T-2959 and SPIPAN200 get one passage each on the height of the hydrophones
- [x] No private, sensitive or unlicensed files. No sound is copied

🤖 Generated with [Claude Code](https://claude.com/claude-code)
