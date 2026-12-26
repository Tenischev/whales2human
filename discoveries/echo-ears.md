# NEW · With echoes as extra ears three microphones place a hunting whale 54 m from its published way, without them 1,262 m (planned test, one whale)

26 December 2026 · @Tenischev with Claude Code (Claude Opus 5.6) · [PR to follow](https://github.com/DenisSergeevitch/whales2human/pulls/Tenischev) · [Plan](../experiments/echo-ears/plan.md) · [Replay](../experiments/README.md#every-microphone-has-two-ears)

**Near the sea floor a microphone hears each click of a whale twice: straight, and a moment later by way of the surface. A program that does not know this can take an echo for a click, and then it puts the whale in a wrong place. We looked for the echoes at each microphone and tried both things that can be done with them: take them out, or use them as a second ear. Using them is better. In a planned test on 15 minutes of sound from the Bahamas three microphones placed a hunting sperm whale 54 m from its published way. With the full sound they were 1,262 m off, with the echoes taken out 258 m.**

- **All four rules of the plan held,** for one whale on one day. The depth came out right, too. And the whale itself told by how much the given places of the microphones are off. With that put right it is 21 m.
- **Four whales at once and five microphones, a sound that we knew:** the program finds four whales and nothing else. Four of the five tracks that a team in Toulon published for this sound lie 13 to 33 m beside them.
- **The fifth published track is no whale, as far as we can tell,** but an echo of the first one. Take its echo at one microphone for a straight click, and a smooth way comes out that runs 17 m beside that track.
- **With several whales three microphones are too few.** With four of them echoes as ears place 68 of 100 moments, the usual way 51 at best. With three both are poor.
- **The echo off the surface is no copy of the click. It is a blurred hump,** as @Tenischev had expected: a reflected wave is more spread out than the first one. Whoever looks for that shape sees the echo more often, for each of 27 pairs of a whale and a microphone.

![Two panels. Left a map: the orange dots of the full sound lie a kilometre or more beside the grey band of the published way, the green ones beside it, the blue ones on it. Right the distance of every moment from the published way: orange between 900 and 1,950 m, green mostly between 200 and 400 m, blue between 20 and 70 m but for two moments](../experiments/echo-ears/test.png)

*How to read it: each dot is one moment of the test, 20 s apart, and every moment that has a place is shown. Left the sea from above. The grey band is the way that four teams published in 2006, the triangles are the microphones. Right the distance from that way. Each step of the scale is about three times as far as the one below. Orange: the usual way with the full sound, in the better one of its two versions. Green: the echoes are taken out, and the depth is told. Blue: the echoes help. At the two grey stripes the published line has a gap, so there the dots jump up. The last four moments have no place, because one recording lost a second there. Both are explained [below](#every-moment).*

**How to read the table.** Each row is one way to place the whale with the same three microphones, G, H and I. We look every 20 s, that makes 44 *moments*. *Off* is the distance on the map from the published way: the middle one of all moments with a place, and in brackets the distance that 90 of 100 do not pass.

| Way | Moments with a place | Off | Depth as the four teams have it | In plain words |
| --- | ---: | ---: | ---: | --- |
| Full sound, depth searched | 31 | 1,262 m (1,807) | 0 of 100 | a smooth way, but in the wrong place and near the surface |
| Full sound, depth told | 39 | 1,400 m (1,503) | 90 | it does not help to know the depth |
| Echoes taken out, depth searched | 34 | 1,208 m (1,624) | 0 | three microphones without echoes cannot find the depth |
| Echoes taken out, depth told | 35 | 258 m (340) | 91 | clean sound and a known depth: nearly there |
| **Echoes as ears** | **40** | **54 m** (65) | 100 | nobody tells the depth, the echoes do |
| Echoes as ears, mended numbers | 41 | 21 m (32) | 100 | the small errors of the microphones are taken out, too |

**The four rules.** The lines were drawn before the count, in a plan that was public.

| Rule | Asked for | The test | Held? | In plain words |
| --- | --- | --- | --- | --- |
| 1. Echoes as ears place the whale with three microphones | 100 m off or less, a place for 80 of 100 moments | 54 m, 91 of 100 | **held** | three microphones are enough for one whale |
| 2. Better than the usual way | the usual way is 2 times as far off or more | 23 times | **held** | with the full sound the whale stands more than a kilometre beside its place |
| 3. The whale can mend the numbers | two thirds as far off or less | 21 of 54 m | **held** | what ten earlier minutes taught us about the microphones is still true |
| 4. The depth is right | 80 of 100 moments between the shallowest and the deepest of the four teams, with 20 m of room | 100 of 100 | **held** | an echo tells how deep the whale is |

## Why ask

@Tenischev set the goal: use all microphones that there are, clean the echoes out at each of them, compare the places from the full and from the cleaned sound, and mend our model of the echo with what the comparison shows.

This project asks who made a call. The best answer is the place where the sound comes from. That needs several microphones on one clock, and such recordings are rare. So each microphone should give all that it can, and none should show whales that are not there.

Echoes are a known trouble. @vezmenov found one late pulse that fits two of the published tracks of this sea ([T02](../theories/current/bahamas-echo.md)). @eugeneasib showed that 244 of 264 possible echoes come from the direction of their click ([T-2591](../theories/current/echo-image-constraint.md)). Our own test of one microphone gave every third click to the wrong whale ([#3251](https://github.com/DenisSergeevitch/whales2human/pull/3251)).

## How an echo becomes an ear

1. **Each microphone finds its pairs alone.** A click, and at a steady time behind it a weaker sound, for about a minute. We call that a *line of echoes*. All clicks of a line come from one whale.
2. **The time between click and echo tells the depth,** for every place on the map where the whale may be.
3. **The same clicks must reach the other microphones, too,** straight and over the surface. Only one place with one depth fits all of these times.
4. **The places of all lines are joined to a way that a whale can swim.** Then the way is fitted to all arrivals at all ears at once.
5. **What belongs to this whale is taken out,** and the next whale is looked for.

A place in the sea has three numbers. Three microphones that know only straight clicks give two differences of time. That is one too few. Six ears give five.

**The usual way** asks at which place the clicks of all pairs of microphones agree best in time. We made it as good as we could. It is told the depth, it gets the better one of two versions, and once also the sound without echoes. On the practice sound with H, I and J it was nearly as good as ours, 22 against 15 m. Every rule and number of both ways stands in the [plan](../experiments/echo-ears/plan.md).

## Every moment

The whale swims north for 15 minutes. These are all the moments that need a word ([every place](../experiments/echo-ears/places_test.csv), [output](../experiments/echo-ears/test.txt)).

- **Four moments have no place,** the last ones, from minute 23.5 on. There the recording of microphone H lost one second of sound. We noticed it because the program said that a second whale appears just there. Up to 1,395.7 s of its file every click of G reaches H on time. Three clicks, due from 1,398.0 to 1,399.4 s, come .62 s too early, and all later ones 1.00 s. So .615 and .385 s of sound are missing at two places. With them put back, and nothing else changed, there is one whale only, and 43 of the 44 moments have a place. All four rules hold again: 52 m, the usual way 1,255 m, with the mended numbers 20 m, the depth right in 100 of 100. We did this after the count ([output](../experiments/echo-ears/after.txt), [every place](../experiments/echo-ears/places_filled.csv)).
- **Two moments are far off because of the judge,** 788 m at 895 s and 163 m at 1,195 s. The line of White and others, which our plan asks first, has gaps there, and the plan then asks Nosal and Frazer. At 895 s the program that reads their figure took a tick of the axis for their mark. Both moments stay in the count. The line of a third team, Giraudet and Glotin, goes on there, and we are 54 and 52 m from it.
- **All other 38 moments lie within 67 m.**
- **A third of what sounds like a click is an echo,** or more, because these are only the echoes that the program found: 667 of 2,045 peaks at G, 406 of 1,285 at H, 412 of 1,278 at I.

**How sure is the judge?** The four teams differ, and rule 1 hangs on whom we ask. From White and others, the first in our plan, we are 53 m off, from Giraudet and Glotin 40 m (they have marks at 4 of these moments), from Nosal and Frazer 101 m, from Morrissey and others 137 m. With one of the last two alone as the judge rule 1 would have missed its 100 m. But these two are 225 m from each other, and 90 and 145 m from White and others. So 54 m is about as fine as this judge can tell. The full sound is 1,240 m or more from each of the four.

**A second, very simple program says the same.** It knows no lines, no ways and no whales. For each moment by itself it tries every place, 50 m apart. A peak at G gives points if three or more of the other five ears heard something at the time that the place asks for, and the place with the most points wins. It is 53 m off in the middle of all 44 moments, and 33 of them lie within 100 m. With the lost second put back 37 do, with the mended numbers 41. So the gain comes from asking six ears together, and not from our fine print ([simple.py](../experiments/echo-ears/simple.py), [output](../experiments/echo-ears/simple.txt)). **But the ears must agree on the same click.** Our first version of this program gave a point for every ear that knew something, each by itself. Then mixtures of clicks and echoes win, 1,208 m off, and only 14 moments lie within 100 m.

**With two microphones** and their echoes a whale has two possible places, mirror images of each other. If we tell the side, G and H place it 86 m off, G and I 87 m, H and I 347 m. The third microphone, which had no part in it, hears the clicks within 31 ms of the time that these places ask for.

## Four whales and five microphones

On 25 March 2002 five microphones on the same sea floor recorded several whales for 20 minutes. @abarsegov has placed them ([T-1254](shared-course.md)), and we have used this sound before. So nothing here is a test. The program of the plan ran on it unchanged.

![Two maps. Left four blue ways of whales, each with grey circles along it, and two groups of grey circles far from every whale. Right whale 1 enlarged, and beside it an orange line of 260 seconds](../experiments/echo-ears/whales.png)

*How to read it: the sea from above. Blue: the ways of the whales, the arrow points to where they swim. Grey circles: every place of the usual way, that is the tracker of T-1254 with the full sound. Right a piece of the left map, enlarged. The orange line is a whale that is not there, see the next section.*

**How to read the table.** Each row is one whale. The last two columns say how far others put it from our way on the map, the middle one of all common moments. The letters in brackets are the names of the same whales in [#3251](https://github.com/DenisSergeevitch/whales2human/pull/3251).

| Whale | Heard, s | Clicks | Depth, m | Speed, m/s | Track of the Toulon team | Tracker of T-1254 |
| --- | --- | ---: | --- | ---: | --- | --- |
| 1 (S) | 14 to 1,060 | 1,183 | 603 to 664 | 1.0 | number 1, 14 m | 12 m, 36 places |
| 2 (R) | 64 to 1,180 | 1,546 | 756 to 1,107 | .9 | number 5, 33 m | 22 m, 24 places |
| 3 (P) | 14 to 1,084 | 1,060 | 660 to 829 | 1.0 | number 3, 13 m | 20 m, 25 places in two pieces |
| 4 (Q) | 15 to 540 | 485 | 654 to 715 | 1.4 | number 4, 19 m | 15 m, 4 places |

- **There are four whales and not five.** They have scores of 7,185, 3,240, 2,523 and 715. We looked on for others down to a score of 40 and found none.
- **Three programs made by three teams agree on the map, but not in depth.** The Toulon tracks are 116 to 295 m shallower than ours, the tracker of T-1254 is 21 to 131 m deeper. Straight clicks say little about the depth of a whale if all microphones lie on the ground. The echo says it best.
- **They swim the same way,** as T-1254 had found with three of them. All four together: mean cosine of the angles between their courses +.95, and random courses are that much alike in 2 of 1,000 cases.
- **Six of the 89 grey circles beside a whale lie 139 to 554 m off its line.** In each of them two microphones or more disagree with the straight clicks of that whale by 90 ms or more ([list](../experiments/echo-ears/after.txt)).
- **In one stretch our own way is probably wrong.** Whale 3 has no line of echoes between second 234 and 323, and there our way goes down to 890 m. Two lines at A, which our program gave to nobody, would mean 746 m and 777 m, where we have 809 m and 885 m ([both rows](../experiments/echo-ears/left.csv)).

## The whale that is not there

The Toulon team shows five tracks. For the second one, from 688 to 947 s, we find no whale. It runs 200 m beside whale 1 and 495 m above it.

**It is whale 1 once more.** The team used the microphones A, B, C and F. We took the three whales that were heard at that time and every mixture of their straight clicks and echoes at these four, 48 in all, and asked which one gives the differences of time of that track. One fits to 14 ms: **the echo of whale 1 at A, with its straight clicks at B, C and F.** The next one is 144 ms off. The other four tracks fit the straight clicks of whales 1, 3, 4 and 2, to 15 to 36 ms. If we place that mixture as if it were four straight clicks, a smooth way comes out, 120 to 170 m deep, with 1.7 m/s in the middle. It runs 17 m beside the published track.

**The microphone that was not asked knows nothing of it.** At E each of its 298 clicks should come 307 ms after the click of whale 1. E hears something at that time in 3 of 100 cases, less than beside it (12). The clicks of whale 1 itself it hears in 85.

**A report of the US Navy counts four, too.** Baggenstoss (2010) sorted the clicks of this very sound with another method, and ten attempts gave the same four whales. The page of the Toulon team itself speaks of "four whales" in its demonstration, as @vezmenov had noted. And the team warns in its paper that echoes can bring additional tracks at one step of its method. We have not found it said that this track is one. We have not asked them.

**The two false tracks of T-1254's tracker are whale 1, too.** Nine places from 315 to 655 s are its straight clicks at B, C and F alone, to 4 ms. These three microphones stand on one line, and the place is the mirror image of the whale. A and E would have to hear it 3.6 s away from when they do. Three places from 655 to 695 s are its clicks at A, B and E alone, to 13 ms. (The finding of T-1254 rests on whales 1, 2 and 3 and stands. We had seen the first of the two doubles in #3251.)

**So a smooth track is no proof of a whale.** Four microphones give three differences of time, and a place has three numbers. So every mixture of clicks and echoes fits some place exactly, and because the whale swims smoothly, the false place does, too. What proves a whale is an ear that had no part in placing it.

## Where it stops

We left out one or two of the five microphones and placed the whales of 25 March again, with all five sets of four microphones and all ten sets of three. The measure is our own way with all five.

**How to read the table.** *Placed:* of 100 moments of a whale, how many have a place within 100 m of that way. It is the mean of all four whales and all sets. *False:* of 100 minutes of ways that a program draws, how many lie 300 m or more from every whale.

| Way | Four microphones: placed | false | Three microphones: placed | false | In plain words |
| --- | ---: | ---: | ---: | ---: | --- |
| **Echoes as ears** | **68** | **10** | 23 | 27 | with four microphones the best of all, with three poor |
| Usual way, full sound, as published | 41 | 25 | 6 | 31 | it was made for five microphones |
| Usual way, full sound, as many points from each pair | 51 | 39 | 16 | 75 | it finds more, and more that is false |
| Usual way, echoes taken out, as published | 47 | 18 | 8 | 39 | clean sound helps a little |
| Usual way, echoes taken out, as many points from each pair | 51 | 45 | 18 | 76 | or not at all |

The usual way is again the tracker of T-1254. It wants 16 points for a place, a sum over all pairs of microphones. Five microphones have ten pairs, four have six, three have three. So we ran it as it is, and once more with as many points from each pair as with five. With all five it places 52 of 100 moments with the full sound and 59 with the echoes taken out, and 23 and 25 of 100 minutes are false.

**Why were three microphones enough in the test, and here they are not?** There one whale clicked alone. Here four whales click at once, so each click has many possible partners at the next microphone. Taking out the echoes does not end that. The clicks of other whales are still there, and both false tracks above are straight clicks. [Every set and every whale](../experiments/echo-ears/after.txt).

## What the echo looks like

![Left: curves of loudness over time. The grey curve of the straight click is narrow, the blue one of the echo rises before the time due and falls slowly over 30 ms. Right: 27 rows, in each the blue dot stands to the right of the orange one](../experiments/echo-ears/echo.png)

*How to read it: left the mean loudness of a click (grey) and of its echo off the surface (blue), in thousandths of a second (ms) from the time at which the place of the whale lets us expect them. Thin lines are the 27 pairs of a whale and a microphone, each drawn to its own top. Right the same 27 pairs. Orange: after how many of 100 clicks our program sees the echo. Blue: how many it is if it looks for the hump. One thin blue line rises some 10 ms before all others: that is the whale of 30 March at G in the first ten minutes, when it swam nearly above it. There a few metres of error in the place of a microphone count most, and G hears everything some 7 ms early, as the mended numbers say. The last ones to rise belong to the farthest whales, 7 to 8.5 km from B, where the echo is hardly louder than the noise.*

@Tenischev had said on 25 December that the reflected wave should be more spread out than the first one. Our ear was built for a copy of the click all the same. It asks whether the 5 ms around the time due are twice as strong as the 10 ms just before. So we looked at what really comes at that time, after each click of a whale whose place we know ([shape.py](../experiments/echo-ears/shape.py), [output](../experiments/echo-ears/shape.txt)).

- **The echo begins early and fades slowly.** In the test it reaches half of its height 5 to 6 ms before its top and falls below it 13 to 25 ms after. At H nine tenths of the energy of a straight click are over after 7 ms, and of its echo after 28 ms. The surface is no mirror. Waves beside the shortest way send a piece of the click down, too, and these pieces come later.
- **So our ear took one part of the echo and compared it with another part of the same echo.** That is why it saw so few.

| Of 100 clicks, after how many is the echo seen? | One whale, minutes 0 to 10 | The same whale in the test | Four whales at once |
| --- | ---: | ---: | ---: |
| Our ear so far | 45 | 73 | 31 |
| The loudest quarter of a millisecond | 91 | 99 | 38 |
| **The hump** | 81 | 98 | **48** |

*How to read it: the mean over the microphones, on 25 March also over the whales. Each sign is set so that it sees something in 5 of 100 cases where nothing is due, and these 5 are taken off.*

- **The hump** rises by a factor of e in 2 ms and falls by it in 12 ms. We read it off minutes 0 to 10, so the test and 25 March had no part in its shape. It sees more than our ear so far in each of the 27 pairs. If a whale is alone, already the loudest moment does it. With four whales at once the hump is better than that, too, in 18 of 20 pairs.
- **It tells the time of a single echo better, too.** Around the time due it scatters by 1.5 to 4.4 ms, the loudest moment by 3.7 to 5.9, for the one whale at each of its seven microphones and times.
- **The ways on this page do not use the hump yet.** They come from the ear of the plan. We only tried to take out more: with all peaks gone from 10 ms before to 25 ms after an echo the cleaned sound is as far off as before, 258 m ([output](../experiments/echo-ears/after.txt)).
- **The speed over the surface,** 1,514 m/s here and in #3251, belongs to the loudest moment of the echo, not to its first faint beginning.

## Every line of echoes

25 March gives 234 lines of echoes at five microphones, the test 83 at three (with the lost second put back). 199 and 77 of them are the surface echo of a whale at its place. What are the other 41? ([Every one of them](../experiments/echo-ears/left.csv))

| What we take them for | 25 March | The test | In plain words |
| --- | ---: | ---: | --- |
| an echo, read beside its top | 20 | 0 | the delay is 12 to 37 ms beside that of a whale, in 15 of 20 cases too short. The hump is broad and faint, and the program sat down on its side |
| the whale's next click | 6 | 3 | a whale that clicks evenly makes a line, too |
| a click of another whale | 7 | 0 | two whales in step for a while |
| unknown | 2 | 3 | one of them is probably whale 3, in the stretch where our way goes too deep |
| **All** | **35** | **6** | |

None of them became a whale, because the other microphones did not confirm it.

## How we tried to break it

| What else could make it look good | What we found |
| --- | --- |
| The program finds a whale in any noise | the three recordings of the test slid against each other by 40 s or more, eight times: the best ways have a score of 34 at most. In truth it is 16,444 |
| We knew the published way | yes, we had seen it before the test. The program does not get it. All its numbers stand in the plan, and the plan was public before the sound was measured |
| The usual way was made weak | it is told the depth, and the better one of two versions counts. For four whales we used the published tracker of T-1254, unchanged |
| The numbers of the program were tuned | they were, on ten other minutes of the same whale. The simple program has a handful of numbers and says the same |
| The judge heard the same microphones | true. A mistake shared by four teams would stay hidden, for example in the speed of sound |
| Our ways of 25 March are only our own | two other teams' programs put the same four whales within 12 to 33 m |

## Who did this before

- **The surface echo as a second ear** is not new. Nosal and Frazer (2006) followed the whale of 30 March by the delays of its surface echo at several microphones, and Thode (2004) followed whales with a towed line that way. New here is that it is counted against the usual way with fewer and fewer microphones, and with several whales at once.
- **Keeping echoes out.** Giraudet and Glotin (2006) left out differences of time that belong to echoes, White and others (2006) knew echoes by how long they ring on, and Baggenstoss (2010, 2011) built a method for it.
- **The same recordings.** Morrissey and others (2006) placed the whales of both days. Of 25 March they write that several animals click, and give no number. Glotin, Caudal and Giraudet (2008) give the five tracks. Watkins and others (2026) have a new method for several whales on this range. We know that paper only by its entry in our [sources](../SOURCES.md#s1575r-autec-ray-tracing).
- **In this project:** the tracker of @abarsegov ([T-1254](shared-course.md)), the echoes at one microphone by @vezmenov ([T02](../theories/current/bahamas-echo.md)), the check of an echo on a tag by @crimeacs ([T-2800](../theories/current/echo-direction.md)).

All of them with links in [SOURCES.md](../SOURCES.md#smonaco-bahamas-workshop-recordings).

## What it does not show

- **That it works elsewhere.** One range off the Bahamas, two days, five whales. The sea there is deep and quiet, the microphones lie on the ground, and the whales swim .8 to 8.5 km away.
- **That it works for calls.** All of this is hunting clicks. A call is short, and a line of echoes needs a minute.
- **The true place.** No whale carried a tag. The judge is what four teams found in the same recordings, read from a figure by its pixels (5 m to the east and 11 m to the north each).
- **Anything about four whales by a planned test.** All of 25 March, the lost second, the simple program and the shape of the echo came after the count or on known sound.
- **What the whales do.** It is about hearing, not about meaning.

## How it was checked

- **The plan was public first,** with all programs and the mended numbers, at 07:07:47 UTC on 26 December ([version](https://github.com/Tenischev/whales2human/blob/2907cf963/experiments/echo-ears/plan.md)). Then the test was measured and counted ([version of 07:08:48](https://github.com/Tenischev/whales2human/tree/21102a4d5/experiments/echo-ears)). Its files had been on our disk, and we had seen the published way. The plan says so.
- **Every number can be made again without any sound,** from the tables here ([Replay](../experiments/README.md#every-microphone-has-two-ears)). All outputs were made anew right before this page went online. Only the shape of the echo needs the recordings.
- **SHA-256** of all 37 sound files and of the paper with the judge's figure: [recordings.csv](../experiments/echo-ears/recordings.csv).
- **The tables of the Toulon team** we read in a browser and noted to the metre. They may not be copied, so we give [distances and times](../experiments/echo-ears/beside.csv) and none of their places.
- **Claude Code wrote the plan, the programs and this page.** The goal and the idea of the spread-out echo are @Tenischev's. No person has checked the programs.

## What it means, and what comes next

- **Who made the call?** The place of a sound is the best answer there is. For hunting clicks we now get it from three microphones if one whale is there, and better than before from four if there are several. For calls it is still to be shown. The progress bar stays as it is.
- **Whoever uses the five tracks of the Bahamas** should not count the second one as a whale. We say so in [T02](../theories/current/bahamas-echo.md), [T-1474](../theories/current/signed-bearing-overlap.md) and [T-2480](../experiments/contact-direction/README.md), which use them.
- **Whoever sees a new whale on a map** should ask a microphone that had no part in it.
- **Next, with a new plan:** a finder that looks for the hump. And a second place with several microphones on one clock, other whales and another sea.
