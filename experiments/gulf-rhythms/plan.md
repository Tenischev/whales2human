# Plan: do the coda rhythms of the Gulf of Mexico come back on dates that we never opened?

2 January 2027 · @Tenischev with Claude Code · written before any of the new hours was read whole

## The question

Our coda finder listed 6,120 calls in 201 known hours of the Gulf of Mexico ([known-gulf.csv](known-gulf.csv)). Some rhythms came back on many dates. But we chose those rhythms **after** seeing all of that sound. **Do the same rhythms come back on other dates?**

## What is locked

- **74 rhythms of 3 to 8 clicks** ([rhythms.csv](rhythms.csv)): groups of at least 6 known calls on at least 3 dates, more than twice as many as calls with mixed gaps would give. They overlap, so they are no 74 coda types.
- **The ten clearest of them,** marked there: at least 25 calls on 6 dates, at most 75 of 100 on one date, and highest over mixed gaps.
- **The finder** ([finder.py](finder.py), [settings.json](settings.json)), learned on other recordings. It asks whether clicks are alike, whether the same comes back from the sea floor after each, and whether the same voice goes on before and after. Each call counts once. Echoes of a call and cuts from rows of more than 10 clicks are out.
- **The hours** ([hours.csv](hours.csv)): 130 recordings of an hour on 47 dates. In 49 of them an earlier look at pieces of 14 s saw a sign of a quick call, 81 are the hours beside them. No whole recording of these was ever read by us, and none of their dates is in the known list. We did not look at the rhythm of those signs.

**Same rhythm** means: as many clicks, and the root mean square of the log ratios of the gaps is under .08, about 8 of 100.

## First question: do the new calls carry the locked rhythms?

All new calls of 3 to 8 clicks are counted. Their share with a locked rhythm must be higher than in **each** of three comparisons:

1. **gaps mixed:** each gap comes from another new call with as many clicks,
2. **pace dealt out anew:** each new call keeps its shape and gets the pace of another one. This is the hardest, because calls are smooth by nature,
3. **Pacific calls** that the same finder listed ([known-pacific.csv](known-pacific.csv)), weighed to the same numbers of clicks.

**It holds if all three ranges lie above 0, and again without the date that has most of these calls.** Ranges hold 95 of 100 in 10,000 draws of whole dates. Under 10 dates with calls there is no verdict.

## Second question: which of the ten clearest rhythms come back?

A rhythm comes back if it is found on at least 2 new dates, and as often as chance gives in 1 of 100 cases or fewer (Poisson, against the higher one of the first two comparisons). **It holds if at least 5 of the 10 come back.** A rare rhythm can easily be missed. That is then no proof against it.

## Rehearsal

- The known list, put in as if it were new, gives +18 to +26 and 10 of 10. That is no test, the rhythms come from it.
- The Pacific list, put in as if it were new Gulf calls, does not pass: +0.5 (-0.6 to +1.7) against dealt out pace, 1 of 10.
- Rhythms made from two thirds of the known dates and tried on the last third: for 6 clicks 21 of 100 calls carry one, 12 with the pace dealt out anew.

## Order

1. This plan, programs and lists are public before the first hour is read.
2. `finder.py hours.csv OUT`, `finder.py OUT codas.csv`, `count.py codas.csv`, and `recount.py codas.csv`, which shares no line with it.
3. An hour that cannot be read is named, none is put in its place.

## Limits known beforehand

- One microphone cannot say which whale called. The same groups of whales may come back on the new dates. So a yes says that the rhythms last in the Gulf, and not that all whales there use them.
- The new dates lie between the known ones, some only a day away. The count beside shows calls at least 7 days from every known date.
- The finder misses more than half of the calls.
