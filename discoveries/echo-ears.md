# NEW · With echoes as extra ears three microphones place a hunting whale 54 m from its published way, without them 1,262 m (planned test, one whale)

26 December 2026 · @Tenischev with Claude Code (Claude Opus 5.6) · [PR to follow](https://github.com/DenisSergeevitch/whales2human/pulls/Tenischev) · [Plan](../experiments/echo-ears/plan.md) · [Details](../experiments/echo-ears/details.md) · [Replay](../experiments/README.md#every-microphone-has-two-ears)

**Near the sea floor a microphone hears each click of a whale twice: straight, and a moment later by way of the surface. A program that takes the echo for a click puts the whale in a wrong place. We found the echoes at each microphone and tried both: take them out, or use them as a second ear. Using them is better. In a planned test on 15 minutes of sound from the Bahamas three microphones placed a hunting sperm whale 54 m from its published way. With the full sound they were 1,262 m off, with the echoes taken out and the depth told 258 m.**

- **All four rules of the plan held,** for one whale on one day.
- **Four whales at once and five microphones, a sound that we knew:** it finds four whales and nothing else.
- **One of the five tracks that a team in Toulon published for that sound is no whale, as far as we can tell,** but an echo of another one. The other four lie 13 to 33 m beside ours.
- **With several whales three microphones are too few.** Four are better than the usual way with four, but not safe.
- **The echo is no copy of the click but a blurred hump,** as @Tenischev had expected.

![Two panels. Left a map: the orange dots of the full sound lie a kilometre or more beside the grey band of the published way, the green ones beside it, the blue ones on it. Right the distance of every moment from the published way: orange between 900 and 1,950 m, green mostly between 200 and 400 m, blue between 20 and 70 m but for two moments](../experiments/echo-ears/test.png)

*How to read it: each dot is one moment of the test, 20 s apart, none is left out. Left the sea from above, with the way that four teams published in 2006 (grey band) and the microphones (triangles). Right the distance from that way, each step of the scale is about three times as far as the one below. Orange: the usual way with the full sound. Green: echoes taken out, depth told. Blue: the echoes help. At the two grey stripes the published line has a gap, so all dots jump up. The last four moments have no place, because one recording lost a second of sound there ([moment by moment](../experiments/echo-ears/details.md#every-moment)).*

**How to read the table.** Each row is one way to place the whale with the same three microphones, 44 moments in all. *Off* is the distance on the map from the published way: the middle one, and in brackets the distance that 90 of 100 do not pass.

| Way | Moments with a place | Off | Depth as the four teams have it | In plain words |
| --- | ---: | ---: | ---: | --- |
| Full sound, depth searched | 31 | 1,262 m (1,807) | 0 of 100 | a smooth way, but in the wrong place and near the surface |
| Full sound, depth told | 39 | 1,400 m (1,503) | 90 | it does not help to know the depth |
| Echoes taken out, depth searched | 34 | 1,208 m (1,624) | 0 | three microphones without echoes cannot find the depth |
| Echoes taken out, depth told | 35 | 258 m (340) | 91 | clean sound and a known depth: nearly there |
| **Echoes as ears** | **40** | **54 m** (65) | 100 | nobody tells the depth, the echoes do |
| Echoes as ears, mended numbers | 41 | 21 m (32) | 100 | ten earlier minutes of the whale told how far the given places of the microphones are off |

**The four rules, public before the count.** 1. Echoes as ears are 100 m off or less and place 80 of 100 moments: 54 m and 91, **held**. 2. The usual way is twice as far off or more: 23 times, **held**. 3. The mended numbers bring it to two thirds or less: 21 of 54 m, **held**. 4. The depth fits those of the four teams, give or take 20 m, in 80 of 100 moments: all 40 with a place, 91 of 100 if the four without one count as misses, **held**.

## How an echo becomes an ear

@Tenischev set the goal: use all microphones, find the echoes at each, compare the places from full and from cleaned sound, and mend our model of the echo with it.

1. **Each microphone finds its pairs alone:** a click, and at a steady time behind it a weaker sound, for about a minute. The clicks of such a *line of echoes* are taken for those of one whale.
2. **The time between click and echo tells the depth,** for every place on the map where the whale may be.
3. **The same clicks must reach the other microphones, too,** straight and over the surface. Only one place with one depth fits all of these times.
4. **The places of all lines are joined to a way that a whale can swim.** What belongs to this whale is taken out, and the next one is looked for.

A place in the sea has three numbers. Three microphones that know only straight clicks give two differences of time, one too few. Six ears give five.

**The usual way** asks at which place the clicks of all pairs of microphones agree best in time. We made it as good as we could: it is told the depth, and the better one of two versions counts ([plan](../experiments/echo-ears/plan.md)).

## What speaks against it

- **The judge is no tag on the whale.** Four teams found the way in the same recordings, and they differ. We are 53 m from the first in our plan, and 40, 101 and 137 m from the others. With one of the last two alone as the judge rule 1 would have missed its 100 m. The full sound is 1,240 m or more from each ([team by team](../experiments/echo-ears/details.md#every-moment)).
- **We had seen the published way before.** The program does not get it.
- **It is one whale that clicks alone,** the easy case. Its moments hang together, so we give no limits of error.
- **The usual way is not always so far off.** In ten minutes of practice it was 22 m off with the microphones H, I and J, and 734 to 1,026 m with the other sets of three. Echoes as ears: 15 to 136 m ([every set](../experiments/echo-ears/plan.md#what-practice-says)). For the test the archive has only G, H and I.

**A second, very simple program gives 53 m.** For each moment it takes the place that most ears agree on ([simple.py](../experiments/echo-ears/simple.py)). So the gain comes from asking six ears together, and not from our fine print.

**A microphone that had no part in it agrees.** Two of the three with their echoes place the whale, too, if they are told the side. The third one hears 19 to 31 of 100 clicks at the time due, and by chance 3 or 4. @eugeneasib asked for such a check on the same recordings ([#3313](https://github.com/DenisSergeevitch/whales2human/pull/3313)).

## Four whales and five microphones

On 25 March 2002 five microphones there recorded several whales for 20 minutes. @abarsegov has placed them ([T-1254](shared-course.md)). We knew this sound, so nothing here is a test. The program of the plan ran on it unchanged.

![Two maps. Left four blue ways of whales, each with grey circles along it, and two groups of grey circles far from every whale. Right whale 1 enlarged, and beside it an orange line of 260 seconds](../experiments/echo-ears/whales.png)

*How to read it: the sea from above. Blue: the ways of the whales, the arrow points to where they swim. Grey circles: every place of the usual way, that is the tracker of T-1254 with the full sound. Right a piece of the left map, enlarged. The orange line is a whale that is not there, see the next section.*

**The program finds four whales, and three programs of three teams agree on them.** On the map four of the five tracks of a team in Toulon lie 13 to 33 m from ours, and the places of the tracker 12 to 22 m. In depth the three differ by up to 295 m. [Each whale, every circle off a line, and a stretch where our own way is probably wrong](../experiments/echo-ears/details.md#four-whales).

## The whale that is not there

Where the Toulon team shows its track number 2, from 688 to 947 s, we find no whale. **It is whale 1 once more.** The team used the microphones A, B, C and F. Of the 48 mixtures of straight clicks and echoes that the whales of that time make at these four, one gives the differences of time of that track to 14 ms: **the echo of whale 1 at A, with its straight clicks at B, C and F.** The next one is 144 ms off. Taken for four straight clicks that mixture gives a smooth way, 17 m beside the published track.

**The microphone that was not asked knows nothing of it.** At E each of the 298 clicks should come 307 ms after that of whale 1. E hears something then in 3 of 100 cases, less than beside that time (12).

A US Navy report of 2010 counts four whales in this sound, too. We have not found it said that this track is an echo, and we have not asked the team. The lone circles in the picture, two false tracks of the usual way, are whale 1 as well. The finding of T-1254 does not rest on them ([details](../experiments/echo-ears/details.md#the-second-track-of-the-toulon-team)).

**So a smooth track is no proof of a whale.** Four microphones give three differences of time, and a place has three numbers. So every mixture fits some place exactly, and it moves as smoothly as the whale does. What proves a whale is an ear that had no part in placing it.

## Where it stops

We left out one or two of the five microphones, in every possible way, and placed the four whales again. The measure is our own way with all five. *Placed* is a moment with a place within 100 m of it, *false* a minute of a way that lies 300 m or more from every whale.

- **With four microphones** echoes as ears place 68 of 100 moments, and 10 of 100 minutes are false. The usual way places 41 to 51, and 18 to 45 are false, with the echoes taken out or not.
- **With three** they place 23, and 27 are false. The usual way places 6 to 18, and 31 to 76 are false. [All settings](../experiments/echo-ears/details.md#fewer-microphones).

In the test three were enough because one whale clicked alone. With four whales each click has many possible partners at the next microphone.

## What the echo looks like

A reflected wave should be more spread out than the first one, @Tenischev had said. It is: the echo is half as high already 5 to 6 ms before its top, and again only 13 to 25 ms after. The surface is no mirror: waves beside the shortest way send a piece of the click down, too ([picture](../experiments/echo-ears/details.md#the-echo)).

**Our ear was built for a copy of the click.** With four whales at once it sees the echo after 31 of 100 clicks, an ear made for the hump after 48 ([all counts](../experiments/echo-ears/details.md#the-echo)). The ways on this page do not use the hump yet.

## What it does not show

- **That it works elsewhere.** One range off the Bahamas, two days, five whales, deep and quiet water, microphones on the ground.
- **That it works for calls.** A call is short, and a line of echoes needs a minute.
- **Anything about four whales by a planned test.** All of 25 March, the simple program and the shape of the echo came after the count or on known sound.

## How it was checked

The plan with all programs was public at 07:07:47 UTC on 26 December ([version](https://github.com/Tenischev/whales2human/blob/2907cf963/experiments/echo-ears/plan.md)), then the test was measured and counted ([version of 07:08:48](https://github.com/Tenischev/whales2human/tree/21102a4d5/experiments/echo-ears)). Its files had been on our disk, unread. All counts can be made again without sound, only the shape of the echo needs it ([SHA-256 of all 37 sound files](../experiments/echo-ears/recordings.csv)). The tables of the Toulon team may not be copied, so we give [distances and times](../experiments/echo-ears/beside.csv) only. No person has checked the programs.

## Who did this before, and what comes next

Nosal and Frazer (2006) followed the whale of the test by the delays of its surface echo at several microphones, Thode (2004) others with a towed line. New here is the count against the usual way, with fewer microphones and with several whales. In this project: [T-1254](shared-course.md) by @abarsegov, [T02](../theories/current/bahamas-echo.md) by @vezmenov, [T-2591](../theories/current/echo-image-constraint.md) by @eugeneasib, [T-2800](../theories/current/echo-direction.md) by @crimeacs. [All sources](../SOURCES.md#sbahamasways-earlier-placements-of-the-bahamas-whales).

- **Whoever uses the five Toulon tracks** should not count number 2 as a whale. We say so in [T02](../theories/current/bahamas-echo.md), [T-1474](../theories/current/signed-bearing-overlap.md) and [T-2480](../experiments/contact-direction/README.md).
- **Next, with a new plan:** a second place with several microphones on one clock, and a finder that looks for the hump. That the place names the caller of a call is still to be shown, so the progress bar stays as it is.
