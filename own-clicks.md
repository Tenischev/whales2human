## One claim, suggestion or correction

- New track on [W01](https://github.com/DenisSergeevitch/whales2human/blob/main/discoveries/closing.md) and [T03](https://github.com/DenisSergeevitch/whales2human/blob/main/theories/current/endings.md): does the forecast hold in raw sound that goes on past the end, if a program puts together the clicks that seem to come from one caller? **This branch stands on main** and waits for none of our other pull requests
- Owner: @Tenischev, who set the goal: whoever accounts for the echoes should read the pattern better. Claude Code (Claude Opus 5.6) wrote the plan, the programs and the page and was the eye of the blind look. No person has checked them
- Type: retrospective test with a plan in advance, and a check of the same forecasts at their moment. Suggested decision: accept it as a retrospective test that held in the Gulf, on clicks that our reader assigns to one caller, and leave the live forecast, the Pacific and who made the clicks open
- One sentence: in raw sound from the Gulf of Mexico at most two more clicks that our reader assigns to the caller follow the first gap of a tenth of a second in 795 of 846 calls read afterwards, but only in 767 of 918 forecasts made at the moment itself (second reader 733 of 1,226), so the live forecast stays open

Read `discoveries/own-clicks.md` first. Every call with a reason, both readers and all checks are in `experiments/own-clicks/details.md`.

## Evidence

**Changed after both reviews by @DenisSergeevitch of 26 December ([first](https://github.com/DenisSergeevitch/whales2human/pull/3250#pullrequestreview-6515226953), [second](https://github.com/DenisSergeevitch/whales2human/pull/3250#pullrequestreview-6516149637)).** They are right: our reader used later clicks to choose the earlier ones. So rules 1 to 4 are a test after the fact, and page, README, entries and pictures now say so.

- **The planned comparison, with changed and lost forecasts.** We read all 1,884 stretches of the test once more with the sound cut off 21 ms after each click. The plan and the bar for that were public at 16:09 UTC, before any call of the test was read so. Of our 846 sure forecasts in the Gulf 687 keep their word, 11 change it (all from right to wrong), 50 are open, 46 come too late, 52 are not made, and 220 are new. Of the 930 in the Pacific 744 keep it and 8 change it, and 161 are new. The call of the first review, line 1286 of `calls-1.csv`, now comes too late and is open: at its gap of 104 ms our reader had not yet told it from the call before it
- **The live forecast stays open.** By the bar each reader had to be right in 80 of 100 once its misreading is taken out, and more often than matched calls let expect. In the Gulf ours is: 84 of 100 as read (80 to 89), 92 without its misreading (84 to 100), +16 over matched calls (12 to 25). The second is not: 60 of 100 as read (54 to 68), 76 without its misreading (62 to 92), +5 over matched calls (−1 to 11). The reason is the hearing: of our reader's 145 wrong forecasts in calls that count 113 spoke at a gap in which clicks were found later or may be missing. Such a hole looks like the sign until the quick pace comes back
- **Changed after a [comment](https://github.com/DenisSergeevitch/whales2human/pull/3250#issuecomment-8102276878) by @antonakulov, the verdict stays.** The calls that the live forecasts are held against were chosen by their final length, 25 clicks or less, and nobody knows that at the moment. And ties between equally near calls always went against W01. Now `live.py` writes what is known at each click for every call, ties count in equal parts, and `live.txt` shows both comparisons. Beside calls of any length the gain in the Gulf is +38 (28 to 44) with our reader and +24 (14 to 31) with the second one, beside those alone that had begun a minute before or earlier +37 (27 to 44) and +21 (9 to 29). The second reader still misses its 80 of 100
- **Who made the clicks stays open.** README and headline now speak of clicks that our reader, a program, assigns to one caller, because they sound alike, are about as loud and come by the same way. There is one microphone and no tag, and the second reader starts from the same nine clicks. In made-up calls, whose clicks we know, 93 of 100 clicks given to the caller are the caller's in the Gulf and 85 in the Pacific

**The test after the fact.** W01 is unchanged: after the first gap of 100 ms from click nine on, 0, 1 or 2 more clicks. The [plan](https://github.com/Tenischev/whales2human/blob/4c320cf102ac52ed430f190cf173122d918e1e5c/experiments/own-clicks/plan.md) was public at 03:32:01 UTC on 26 December, before the sound was read, a fourth rule at 03:42:16, before anything was counted.

| Question, calls read afterwards (95% ranges from drawing whole encounters by lot) | Gulf of Mexico | Pacific Islands | Held? |
| --- | --- | --- | --- |
| 1. Does the wide gap tell more than counting? In 100 calls | **+22** (13 to 29) | +28 (22 to 35) | Gulf **held**, Pacific **undecided** |
| 2. Is W01 as good as published? 80 of 100 or more | 94 as read, **100** (95 to 100) without our misreading | 81 as read, 84 (73 to 97) | Gulf **held**, Pacific **undecided** |
| 3. Does the ground's echo help to find the end of made-up calls? | 75.5 against 65.7 of 100 | 57.2 against 51.5 | **held** |
| 4. Is the sign a jump in the pace, and not a length? | 741 of 784 after a jump, 54 of 62 without one | 702 of 827, 52 of 103 | **held, narrowly** |

- **Why no verdict for the Pacific:** in a blind look before the count the eye gave another word in 4 of 13 calls, the plan allows one in four. In the Gulf it was 3 of 16
- **Independent units:** Gulf 68 encounters on 63 days at 16 recorders, Pacific 43 on 44 days at 14. Without any one encounter the Gulf stays at 94
- **No sample left out:** 5,194 calls, all 227 wrong and 584 open ones with a reason by rules that were public before the count. If every open call went against W01, it would be right in 79 of 100 in the Gulf and 73 in the Pacific
- **What speaks against us:** rule 4 leans on one encounter off Saipan. In real calls nothing shows that the ground's echo helps. In 62 of 100 Gulf calls no wide gap comes at all. Our reader sometimes loses callers that go on slowly
- **An earlier review:** @sergey-nechaev [got the same counts](https://github.com/DenisSergeevitch/whales2human/pull/3250#issuecomment-8089038473) and saw that calls slow down step by step and do not break off. By their count (#3316) W01 is right in 42 of 100 hunting rows and 97 of 100 of our calls beside them
- **Data:** BOEM, Cornell and WHOI, Gulf of Mexico (SRHGOM), and NOAA PIFSC, Pacific Islands at 200 kHz ([doi:10.25921/69ge-bc95](https://doi.org/10.25921/69ge-bc95)). 603 recordings, all with SHA-256. We had used them for other questions, the endings are new to us
- **The progress bar:** we leave its files as they are. Whether this settles anything is for the maintainer to say
- **Replay:** `experiments/README.md`, section "Where a rapid call ends" (no sound, about two minutes). The two halves of the table of calls are now cut nine rows earlier. #3316 lists the old halves as its inputs, and the hygiene check takes every listed file for an outside one. Joined they are the same to the byte

## Before requesting review

- [x] LOG.md, DISCOVERY_REVIEWS.md and SOURCES.md updated, all with the number of this pull request
- [x] README discovery table: the row of W01 qualified, with what stays open. Progress bar unchanged
- [x] Earlier results stay as they are. W01, T03, T-1765 and the list of open questions point here
- [x] No private, sensitive or unlicensed files. No sound is copied

🤖 Generated with [Claude Code](https://claude.com/claude-code)
