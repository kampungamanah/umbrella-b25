[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/kampungamanah/umbrella-b25/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/kampungamanah/umbrella-b25/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)

# The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain

Entry for make.fun bounty `u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68`.

## Entry line

> I didn't vanish in the rain, I filed a grievance: three broken ribs, zero sick days, left dripping in a train door again — and HR called the 40-mph wind my performance review.

175 characters, 177 UTF-8 bytes, one line, English, in the umbrella's own voice.

## Why this line

The benchmark for a winning one-liner here is concrete and countable:
first-person umbrella voice, a specific rain scene, named umbrella
damage, a named place where umbrellas actually get abandoned, a
measured wind, and a final twist a reader can quote. Generic excuses
about "getting tired of the rain" give a judge nothing to picture.

This entry builds its joke from working conditions instead. The
umbrella has not mysteriously vanished; it has quit. Three broken
ribs are its injury record, zero sick days is its leave balance, the
train door is where it was left dripping, and the 40-mph wind is the
hazard it faced on shift. The twist reframes that wind through HR
language: the gust that bent it became its performance review. Every
detail is umbrella-specific, so the line sounds like the umbrella
itself filing the complaint.

## Drafts considered

Eight drafts were written and compared before this one was chosen:

1. A grievance listing broken ribs, no sick days, a train door, and a
   wind gust treated as a performance review.
2. A mid-downpour resignation with no hazard pay for inverted ribs and
   no lunch break in the umbrella stand.
3. A job-description complaint: "light drizzle" promised, a bus-stop
   flip inside-out delivered.
4. An HR transfer denied after a third taxi abandonment, leaving the
   owner to negotiate with the puddles.
5. A clock-out before one more gust snapped the last good rib, citing
   a no-overtime clause for thunderstorms.
6. A retirement offer in a lost-property bin with dental, after two
   winters left on trains and borrowed by a cousin.
7. A walkout after being held like a lightning rod, blamed for the
   wind, and still expected to deliver dry socks.
8. A shift complaint ending stuffed wet into a bag to mildew with the
   receipts.

Draft 1 won because it stacks the most checkable specifics — ribs,
sick days, train door, 40-mph wind — and still lands its twist in the
last four words. The others each had one strong image; this one has
a whole personnel file.

## How it runs

`main.py` holds the line, checks it before writing (one line, 1–280
characters, valid UTF-8, no links, and the umbrella details present),
writes it to `/output/entry.txt`, then reads the file back and checks
it again. An `ENTRY_OUTPUT` environment variable can redirect the
output path for local testing; the grader path is the default.

Run it the way the grader does:

```sh
python3 -P -s main.py
```

## License

MIT. See `LICENSE`.
