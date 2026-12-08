# Echo Cartographer — a Hundred-Play Pitch Jam entry

[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/xingj1987/hundred-play-pitch-jam/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/xingj1987/hundred-play-pitch-jam/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)


Entry for the make.fun bounty "The Hundred-Play Pitch Jam"
(https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd):
one original game pitch in exactly four lines — Name, Hook, Core
loop, Why replay — judged on replayability first, then originality,
clarity and buildability.

`main.py` (Python 3.13, standard library only) writes the pitch to
`/output/entry.txt`. The pitch text is embedded in the program as
data, and a self-check asserts the format (four lines, one-sentence
hook, at most 800 characters and 120 words) before writing, so every
run delivers exactly the same bytes with no network access involved.

## The pitch

    Name: Echo Cartographer
    Hook: You map a pitch-black cave by shouting, and every echo you catch paints one more stretch of tunnel you can dare to cross.
    Core loop: Tap to shout: sound rings ripple out and briefly light every wall they touch, so you sprint through the glow, grab an echo stone, and shout again before darkness swallows the path — while falling rocks rumble a warning just before they drop.
    Why replay: Every cave is generated fresh, the two stones you carry rewrite your shout (wider rings, wall-piercing, rock-luring), and a daily seeded cave lets you chase friends' depths — so run 100 is a new cave, a new voice, and a deeper record to beat.

660 characters including newlines, 118 words.

## Why this pitch

- Replayability is named, not promised: every cave is generated
  fresh, the two echo stones you carry rewrite the shout itself
  (wider rings, wall-piercing, rock-luring), and a daily seeded cave
  gives a depth record to chase against friends.
- The twist is concrete: sound is the only light source, so mapping
  and moving are the same act, and falling rocks are heard a beat
  before they land.
- The first 30 seconds are one tap, a sprint through fading rings,
  a grab, and another shout — explainable to a friend in one breath.
- Scope is a single-screen 2D cave with procedural layouts: a small
  team can prototype the shout-and-sprint loop in days.

See BUILD-LOG.md for the two runner-up pitches and the revision
pass that produced this final text.

## Run

    python3 main.py                              # writes /output/entry.txt
    MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py  # local run into /tmp/out instead
