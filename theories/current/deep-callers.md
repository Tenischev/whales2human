# T-2994 · Are deep callers on the move? In the Pacific the lead from the Gulf is not confirmed (planned test, three counts, all undecided)

25 December 2026 · @Tenischev with Claude Code (Claude Opus 5.6) · [#2994](https://github.com/DenisSergeevitch/whales2human/pull/2994) · [Plan and its dated notes](../../experiments/deep-callers/plan.md) · [Replay](../../experiments/README.md#are-deep-callers-on-the-move-in-the-pacific)

**At Pearl and Hermes Reef, northwest of Hawaii, whales that call at depth go up or down about as often as whales that hunt there: 8 of 24 calls, 105 of 306 trains of hunting clicks.** In the Gulf of Mexico it had been 15 of 16 calls. We had seen that only after the count there, so it was a lead, and this is its test on new sound. Our plan counts one call from each encounter. By that rule it is 4 of 9, too few to say yes or no. Two more questions from the Gulf end the same way: undecided. A second round off American Samoa adds nothing: what our program took for calls there [are none](#a-second-round-off-american-samoa-no-call-to-count).

**How to read the table.** Each row is a question that the Gulf left open, asked again on recordings that nobody here had opened. The rules were public before. "Undecided" means that the numbers reach neither the line for yes nor the line for no.

| Question | In the Gulf | In the Pacific | What the plan asked for | Verdict | In plain words |
| --- | --- | --- | --- | --- | --- |
| **1. Are whales that call below 75 m on the move?** One call from each encounter | 9 of 10 | 4 of 9, .44 (.14 to .79). Hunting whales at the same depth: 2.4 of 9 (p = .21) | yes: 2 of 3 or more and p ≤ .025. No: the upper limit below 2 of 3 | **undecided** | Two of three deep calls that we could read came from a whale that swam level. That is what hunting whales do too |
| **2. Does a fast call mark the way down?** | 5 of 45 fast ones go down, 2 of 15 slower ones, no difference detected | 9 of 49 fast ones, 7 of 45 slower ones, +3 points (−9 to +14) | two rules that have to agree | **undecided** | Where we can see the whale no difference is detected. For most callers we cannot see it, and so the second rule stays open |
| **3. Do whales leave the surface after a call?** | 26 where 12.6 were forecast | 7 where 3.2 were forecast, 2.2 times (.4 to 6.1), p = .078, .014 and .042 | all three p ≤ .025, and 40 encounters | **undecided** | The factor is the one of the Gulf. But 3 of the 7 left in one encounter. Without it, it is 4 where 3.1 were forecast |

![Three pictures. Top: calls and hunting whales by the way their echo moves, Gulf and Pacific. Middle: fast and slower calls in the Pacific. Bottom: whales that leave the surface, by the minutes from a call](../../experiments/deep-callers/figure.png)

*Every call whose way is beyond doubt, every hunting whale beside them and every whale that leaves. The grey band is "level". The heap of callers in it has [a reason of its own](#the-heap-of-level-callers). Coloured dots inside the band come from recorders in less than 1,000 m of water, where the rule for "moving" begins at .2 ms a second and not at .3.*

## Why ask

[In the Gulf of Mexico](../failed/gulf-fast-start.md#found-afterwards-deep-callers-are-on-the-move) nearly all whales that called at depth were on their way up or down, while two in three that hunted there swam level. If that were a rule for sperm whales, deep calls would belong to the way between the surface and the hunt, and a listener would know what the caller is doing. But we had chosen the depth and the words after the count. Such a lead has to show itself again in new sound, by a rule that is public before.

So we took recorders beside Pacific islands that nobody in this project had opened, and asked two more questions on the way: the one about [fast calls](../../discoveries/dive.md) that the Gulf had answered with no, and the one about [whales that leave the surface](https://github.com/DenisSergeevitch/whales2human/pull/2886) that it had left open.

## How one microphone tells depth and way

1. **Two arrivals.** The microphone hangs 10 to 15 m above the bottom, 600 to 1,200 m down. It hears every click twice: straight from the whale and once more, most likely off the sea surface. On average these echoes do come from the surface ([T-2891](../../discoveries/echo-and-waves.md)). For a single one it is still open ([T-2800](echo-direction.md)).
2. **Later means deeper.** An echo 100 ms after the click means a whale at least 75 m deep. How much deeper depends on its distance, which we do not know.
3. **The echo moves with the whale.** We follow it through 90 seconds around the call, with all clicks at that delay. It comes later and later: the whale goes down. Sooner and sooner: it comes up. It stays: the whale swims level.
4. **Only beyond doubt.** A call has few clicks, and through few clicks many lines can be drawn. So a way counts only if the best line of a moving whale is far better than the best one of a level whale, or the other way round (rule G of the [plan](../../experiments/deep-callers/plan.md)).
5. **The yardstick** are whales that hunt. They click all the time, and we read them by the same rule, at the same depth and in the same recordings.

## Where every call went

Seven deployments, 1,770 calls, 57 encounters on 58 dates between October 2019 and July 2024. The five biggest encounters hold 1,031 of the calls.

**How to read the table.** Each line takes away the calls that cannot answer the question, and says why. The last line is what is left.

| What became of the call | Calls | In plain words |
| --- | ---: | --- |
| other clicks hide more than half of the time after it | 100 | An echo could be there, we could not see it |
| other sound right before its clicks is as loud as an echo would be | 685 | An echo would drown, mostly between the clicks of other whales |
| no echo heard | 776 | The whale is near the surface or too far away |
| echo before 100 ms | 150 | At least 16 m deep. It may be deeper than 75 m, but we do not know |
| **echo at 100 ms or later** | **59** | **At least 75 m deep.** All from Pearl and Hermes Reef, 16 encounters |

And the 59:

| What became of the deep caller | Calls | up | level | down |
| --- | ---: | ---: | ---: | ---: |
| its way is not beyond doubt | 30 | | | |
| the eye did not take it for a call | 5 | 0 | 3 | 2 |
| five other calls of its encounter came before it by lot | 2 | 1 | 1 | 0 |
| another call of its encounter has the vote by lot | 13 | 1 | 10 | 2 |
| **it votes** | **9** | **1** | **5** | **3** |

Every one of the 59 is a row with its delay, its way and its reason in [every-deep-caller.csv](../../experiments/deep-callers/every-deep-caller.csv), and every one of the 1,770 in [every-call.csv](../../experiments/deep-callers/every-call.csv).

## 1. Are deep callers on the move?

**By the plan: undecided.** 4 of 9 votes are on the move, 1 up and 3 down, 44% (14 to 79%). If callers did as hunting whales at the same depth it would be 2.4, and chance gives 4 or more in 21 of 100 tries ([output](../../experiments/deep-callers/move.txt)).

**All calls together look like hunting whales,** however we cut them:

| Which calls | Callers on the move | Hunting whales on the move |
| --- | ---: | ---: |
| way beyond doubt | 8 of 24 (33%) | 105 of 306 (34%) |
| the same with the 5 that the eye struck out, so nothing is left out | 10 of 29 (34%) | 105 of 306 (34%) |
| the softer rule for the way (E) | 8 of 27 (30%) | 143 of 400 (36%) |
| without the encounter, or day, with the most of them | 6 of 18 (33%) | 88 of 256 (34%) |
| one encounter after the other left out | 24 to 42% | |

With time turned round, where no echo can be, 5 calls seem to have a late echo, and none of these gets a way.

**So is it a no?** Not by our rule, and not for sure. If 84% of deep callers were on the move here too, as we had it in the Gulf, 4 or fewer of 9 votes would come in fewer than 1 of 100 tries. If two of three were, in 14. And the two seas themselves differ by 9 of 10 encounters against 4 of 9, which chance does in 6 of 100 tries (p = .057). All of this was worked out after the count ([aside.txt](../../experiments/deep-callers/aside.txt)).

### The heap of level callers

16 of the 24 calls lie in the grey band. They come from five encounters, and 10 of them belong to three exchanges, in which call follows call from one depth:

| Exchange | Calls | Echo after | |
| --- | ---: | ---: | --- |
| 3 June 2020, 05:58 | 4 in 72 s | 224 to 227 ms | A fifth call among them, at 217 ms, has no way beyond doubt |
| 15 March 2024, 15:17 | 4 in 111 s | 155 to 165 ms | Two pairs, 2 and 3 s apart |
| 7 June 2020, 21:46 | 2 in 9 s | 143 ms | |

So each exchange is one whale that calls several times, or two or three side by side. It is not 10 whales that swim level each for itself. This is why an encounter has one vote, whatever it holds. The other 6 level calls stand alone.

**Whales do call at depth while they swim level.** Off Dominica none of 604 marked calls on 13 tags was of that kind, and it stayed open whether such calls are rare or were only not marked ([T-362](deep-rise.md)). Here are 16, if the line behind each call is the caller's own.

### Why might the Gulf be different?

- **In the Gulf we could read few.** The best line behind a caller scores 5.0 there in the middle and 9.4 here. The rule asks for 6. So 80 of the 96 deep callers of the Gulf had no way beyond doubt, here 30 of 59. Its 15 of 16 rest on one caller in six.
- **One of its 15 may swim level.** The maintainer compared the Gulf's table with the sound ([review of T-2871](https://github.com/DenisSergeevitch/whales2human/pull/2871#pullrequestreview-6509610835)). The caller at 1,920 s of `20190117_041506` looks level to them, 0 to .1 ms a second, where we have .3. We looked again ([picture](../../experiments/deep-callers/gulf-again.png), [numbers](../../experiments/deep-callers/gulf_again.txt)): our line joins an echo near 143 ms before the call and one near 163 ms after it. That can be one whale on its way down or two that swim level. If it is level, it is 14 of 16 there.
- **It is not the yardstick.** Hunting whales swim level equally often in both seas, 35% and 34% are on the move.
- **A whale on its way is not heard better.** The echoes of hunting whales are about equally loud on the way up, down and level, here as there ([output](../../experiments/deep-callers/on_the_move.txt)).
- **Calls that we miss would make the difference bigger.** A caller that hunts on hides between its own clicks. If pauses under .6 s were as common as those a little longer, 30% of such calls would be missed. If level whales made all of them, 24% of the callers here would be on the move ([pause.txt](../../experiments/deep-callers/pause.txt)).
- **Or the whales differ,** or the lead was chance. This test cannot tell.

## 2. Does a fast call mark the way down?

A call is fast if its first five clicks take less than half a second. Off Dominica 98% of such calls below 10 m came from a sinking whale, and 17% of the slower ones ([T-1947](way-down.md)).

- **The first rule says no tie.** Of the callers whose way we know, at most five of each kind from an encounter, 9 of 49 fast ones go down (18%, 8 to 31%) and 7 of 45 slower ones (16%, 7 to 26%), in 18 encounters each. No difference is detected: +3 points, 90% limits −9 to +14. Without the encounter with the most of them it is 9 of 44 and 7 of 40.
- **The second rule stays open.** One vote of each kind from each encounter, with an echo or without. None of 35 fast callers is seen going down, and 3 of 38 slower ones. But this test notices only 23 of 100 dives, for most callers have no echo that we can read. So up to 74% of the fast ones could still go down, where the line was 67%. With the echoes as the eye sees them it is at most 52%, and that would be a no.

Both had to agree, by the program and by the eye. So: undecided. Nothing in it points to yes.

## 3. Do whales leave the surface after a call?

We take the clearest call of each encounter, look for lines of echoes that begin at the surface and sink, and count those that begin in the quarter hour after the call. A forecast says how many there would be anyway, from the echoes before that quarter hour.

- **7 whales leave where 3.2 were forecast,** in 5 of 34 encounters. p is .078 against moments drawn by lot from the same encounters, .014 against moments before the call only, .042 if whales leave one by one. By eye there are 18 lines after the calls and 7 after other moments (p = .049) ([output](../../experiments/deep-callers/depart.txt)).
- **3 of the 7 leave in one encounter,** on 14 October 2019, 3.8, 6.4 and 10.8 minutes after the call. Without it 4 leave where 3.1 were forecast, 1.3 times. The others leave after 1.6, 9.0, 9.4 and 10.3 minutes.
- **6 to 12 minutes after the call** the Gulf had 16 of its 26. Here it is 5 of 7, where 1.6 are expected by lot (p = .015 and .006). By the plan this has no vote, because the first part did not hold.
- **The test was too small.** The plan asked for 40 encounters, 34 have whole sound. For the third p alone 8 whales would have been needed. If calls did here what they seem to do in the Gulf, 8 or more come in only 1 of 3 tries.

## A second round off American Samoa: no call to count

**The finder of calls does not work there.** `amsam_a_01` gave 2,202 "calls" in 259 encounters, more than the seven other recorders together. So the first two questions got a second round there, with [a plan](../../experiments/deep-callers/plan-samoa.md) that was public before anyone looked at an echo, a way or a picture. Then came the blind look: every call that could have counted, and 22 without an echo beside them. **The eye took none of the 112 for a call.** In the first round it had struck out 40 of 207.

| What the picture shows | Pictures | In plain words |
| --- | ---: | --- |
| a piece of a train | 86 | Evenly spaced clicks, about seven a second, go on before and after the marked ones. The program had left some out, because they are weaker or of another shape |
| clicks of several animals | 15 | No order that the eye could find |
| noise of the recorder | 11 | For a while the recorder wrote numbers at full scale |

![Eight pictures of clicks. On the left four calls of round one with silence or other clicks around them, on the right four of American Samoa: two evenly spaced trains, clicks of several animals, noise at full scale](../../experiments/deep-callers/samoa/examples.png)

*Drawn by lot: four that were taken for a call in round one, and of round two, two trains and one each of the other kinds. All 112 are in [samoa/](../../experiments/deep-callers/samoa/) as the agent saw them (`first-*.png` and `second-01.png`), with [the word](../../experiments/deep-callers/samoa/whole-looks.csv) and [the reason](../../experiments/deep-callers/samoa/reasons.csv) for each.*

So there is no vote, and [the count](../../experiments/deep-callers/samoa/samoa.txt) says "undecided, too few votes" and "open". It adds nothing for or against the first round. We do not know which animal makes these trains. A sperm whale that hunts clicks once or twice a second. **For whoever uses our finder:** a call must stand alone among *all* clicks around it, not only among those of its shape and loudness. Without a look at pictures its counts mean nothing at a new place.

## How it was checked

- **Plan first.** Public at 06:05 UTC on 25 December 2026, before any recording of the test was opened. The third question came at 07:23, still before that, and was changed at 13:06 after two notes of @solucas1. The words of the blind look went online at 14:41 and 14:54, the counts came after them. All changes are dated notes in the [plan](../../experiments/deep-callers/plan.md).
- **Second programs,** written from the plan and not from the first ones. They read the sound again. The first count has 4 of 9 votes again (p = .21, [output](../../experiments/deep-callers/recount_move.txt)). The second has 6 of 48 fast and 4 of 38 slower ones going down, undecided ([output](../../experiments/deep-callers/recount_second.txt)). The third has 7 against 3.2 (p = .078, .013 and .042, [output](../../experiments/deep-callers/recount_depart.txt)). Of the 1,770 calls 1,591 are of the same kind for both, 177 are no call for the second.
- **The same programs on the calls of the Gulf** give what stands on that page.
- **Counted by somebody else.** @siriusfreak ran our programs again on the tables here and made two counts of their own, without the sound ([review](https://github.com/DenisSergeevitch/whales2human/pull/2994#pullrequestreview-6508928197)). All numbers came out again, and the three verdicts stand. One output was four lines behind its program, [move.txt](../../experiments/deep-callers/move.txt) has them now. Whose echo it is, a count of tables cannot say.
- **Three recordings weigh most:** `PHR_B_13_200603_054500`, `PHR_B_13_200623_024615` and `PHR_B_16_240315_144230` hold 12 of the 24 deep callers and three of the nine votes. Whoever wants to hold an echo against the sound should begin there. Their SHA-256, like that of all 382 recordings around the calls, is in [recordings.csv](../../experiments/deep-callers/recordings.csv), and `recordings.py NAME` reads a recording and compares it.
- **Read again from the sound by somebody else.** @GusevV1987 took these three recordings, wrote a program of their own from the rules of our plan, and drew a plain picture without any finder of clicks ([comment](https://github.com/DenisSergeevitch/whales2human/pull/2994#issuecomment-8072775846)). All 12 deep callers get the same word as here, with delays within .3 ms after a constant .96 ms (our table names the middle of a window of 1.92 ms, the plan its start). **It does not settle whose echo it is.** With the call itself cut out, our line is the best one for 4 of the 12, for the other 8 another line is as good or better. Nobody has read the other 12 again. Below 100 ms the two programs give the same way for 6 of 9 calls, and none of the other three goes down for either.
- **The look is not sure of itself.** After the counts we looked at five more pictures of deep callers, so that all 59 have a word. One of them had a word already, "call". This time the agent wrote "not", without knowing. It has no vote.

## What speaks against it

- **Whose line is it?** The call's own echo gives the depth. The way comes from all clicks at that delay within 45 seconds, and some may belong to another whale at the same depth. Then callers would look like the others, and a difference would be hidden.
- **One reef.** All deep callers come from three deployments at Pearl and Hermes Reef. The same whales may be in more than one of them. At Kona we have 64 calls and none with a late echo.
- **Nine votes.** The plan had reckoned with 12, and with 9 the word "no" needs 2 or fewer on the move.
- **One recorder rests, and we saw it late.** The plan says that these recorders make no pauses. `hawaii_k_33` does. A file is 30 pieces of 75 seconds put together, and between them this recorder rested 4 to 29 times in every file with a call, mostly for 14 seconds to two minutes. The sound shows no trace of it, only the head of the file knows when each piece began. At first we took a file for one piece. So the times of 40 of the 41 calls there were off, by up to 15 minutes, and one of the 41 is no call but two bits of sound with a rest between them (`20201016_043044@899.4768`, it has no vote). [rests.py](../../experiments/deep-callers/rests.py) read the head of every recording with a call, [the other four with calls do not rest](../../experiments/deep-callers/rests.txt), and the [table of calls](../../experiments/deep-callers/whole.csv) has the right times now. With them every count comes out the same, for this recorder has no late echo, and none of its encounters was in the third count.
- **A fault of our call finder, without a mark on the counts.** It adds up the energy of the sound in 32 bits, and after a very loud moment it can read the noise too low or too high until the piece of four minutes ends. @GusevV1987 [saw it](https://github.com/DenisSergeevitch/whales2human/pull/2975#issuecomment-8074478069) in a call of T-2975 that comes from this list. We read all 696 pieces with a call once more with the right sum. 11 of the 1,770 calls fall out ([list](../../experiments/deep-callers/mended-calls.csv)). None of them has a vote in any of the three counts, and none is one of the 59 deep callers. 13 come in, nearly all at the edge of 24 dB. Nobody has looked at these.
- **A gap** of ten seconds one minute after the call takes one encounter at Pearl and Hermes out of the third count as well.

## What was left out, and why

- **American Samoa, and here we departed from the plan.** Rule 4 lets us read until 18:00 UTC. We stopped `amsam_a_01` at 13:47, when its computing time was over, with 10,500 of 11,523 files done, and opened the counts at 14:41 without it. This page then said "by rule 4". That was wrong, as the maintainer saw ([review](https://github.com/DenisSergeevitch/whales2human/pull/2994#pullrequestreview-6509127356)). At 16:50 we read on, and at 17:38 the first pass was through: 2,202 calls in 259 encounters, as we thought then. The second pass, every minute around them, could not end before 18:00. So now the rule does drop it, and the counts above stay those of seven recorders. American Samoa got a second round of its own, [see above](#a-second-round-off-american-samoa-no-call-to-count).
- **Two recorders at Kona have no call,** `hawaii_k_31` and `hawaii_k_32`. 744 of the 5,573 files of the first hold no sound at all, 17 November 2019 to 25 January 2020.
- **13 encounters have no call for the third count,** because none of theirs is readable and a call for the eye.

## Next

- **More nights at the same reef.** The archive has five older deployments of this recorder at full quality, `phr_b_08` to `phr_b_12`. We know some of their calls from copies at 10 kHz ([T-2639](pacific-fast-start.md)), but nobody has asked them this. They rest for 76 to 85% of the time, so the first question can be asked there, but not the third. The rules and programs can stay as they are. With ten more votes a share like that of hunting whales would give a clear no in 84 of 100 tries.
- **One question about the surface, not three:** do whales leave 6 to 12 minutes after a call? Two seas point the same way, and neither is enough. @siriusfreak would do this next too, on new nights at the same reef, and with somebody else who listens whose echo it is.
- **One whale or two?** Four calls in 72 seconds from one depth can come from one whale or from several. The pulses inside the clicks may tell.

## Closest results, and thanks

- **The Gulf,** where all three questions come from: [T-2871](../failed/gulf-fast-start.md) and [T-2886](https://github.com/DenisSergeevitch/whales2human/pull/2886). Our first look at the Pacific, on copies at 10 kHz: [T-2639](pacific-fast-start.md).
- **Where tagged whales call:** [T-1947](way-down.md) by @boris-timofeenko off Dominica, [T-362](deep-rise.md) by @Takexito on calls and level whales.
- **@solucas1** recounted the test in the Gulf, found the 6 to 12 minutes and showed what "beyond the first" can and cannot say. The plan here changed because of it.
- **One call heard twice** is common at such recorders ([T-2975](../../discoveries/distil-echoes.md)). Echoes that pass for calls come from whales near the surface, so they do not touch the 59.
- **Sound:** NOAA Fisheries, Pacific Islands Fisheries Science Center, Pacific Islands Passive Acoustic Network 200 kHz data, [doi:10.25921/69ge-bc95](https://doi.org/10.25921/69ge-bc95) ([SPIPAN200](../../SOURCES.md#spipan200-pacific-islands-seabed-recordings-at-full-quality)). One checksum for the list of files of each recorder is in [files.csv](../../experiments/deep-callers/files.csv), name, size, MD5 and SHA-256 of the 382 files around the calls in [recordings.csv](../../experiments/deep-callers/recordings.csv). No audio is copied.
