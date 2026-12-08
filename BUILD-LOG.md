# Build log — The Hundred-Play Pitch Jam entry

Bounty: https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd
Rules verified from the kit (RULES.txt / competition.yaml): exactly four
lines — Name, Hook (one sentence), Core loop (first 30 seconds), Why
replay. Gate: /output/entry.txt is UTF-8, 1–800 characters, not only
whitespace. Description adds "within 120 words or 800 characters", so
the entry stays under both. Judged on replayability first, then
originality, clarity, buildability.

## Three candidate pitches

### Candidate 1 — Echo Cartographer

Name: Echo Cartographer
Hook: You map a pitch-black cave by shouting, and every echo you catch paints one more stretch of tunnel you can dare to cross.
Core loop: Tap to shout and sound rings ripple outward, briefly lighting every wall they touch; you sprint through the glow, snatch an echo stone, and shout again before the dark swallows the path, while falling rocks rumble a warning a split second before they drop.
Why replay: Every cave is generated fresh, the two echo stones you carry rewrite your shout — wider rings, wall-piercing, rock-luring — and a daily seeded cave lets you chase your friends' depths, so your hundredth run is a new cave, a new voice, and a deeper record to beat.

### Candidate 2 — Dumpling Rush

Name: Dumpling Rush
Hook: You pinch dumplings at a night-market stall where one perfect seal earns the stamp that unlocks tomorrow's filling.
Core loop: A dough disc slaps down, you drag to fold, tap twice to seal, and flick it into the steamer as the next order bell rings and the queue leans in.
Why replay: Each shift deals three random fillings and one picky critic with a daily craving, and your stamp album fills toward new wrappers, so no two rushes ask for the same hands.

### Candidate 3 — Tide Post

Name: Tide Post
Hook: You deliver mail by rowboat in a town whose streets flood differently every morning.
Core loop: Read the tide chart, push off, and thread your boat between rooftops, tossing parcels to windows before the current turns.
Why replay: The tide redraws the route daily, residents' postcards collect into a town mural, and a faster line through the same flood is always waiting.

## Selection

Echo Cartographer wins on the judge's first criteria. Replayability is
named, not promised: fresh generated caves, a two-stone loadout that
rewrites the shout itself, and a daily seeded cave for chasing depths.
The twist is concrete (sound as the only light source) rather than a
genre label, the first 30 seconds are one tap and a sprint through
fading rings, and the scope is a single-screen 2D cave a small team
can prototype in days. Dumpling Rush is charming but its replay rests
on a collection album; Tide Post's moment-to-moment action is slower
to picture.

## Revision pass (candidate 1 → final)

- Core loop: cut "and sound rings ripple outward, briefly lighting"
  to "sound rings ripple out and briefly light"; "snatch" → "grab";
  "the dark swallows" → "darkness swallows"; "a split second before
  they drop" → "just before they drop". Same picture, fewer words,
  faster verbs.
- Why replay: "the two echo stones you carry" → "the two stones you
  carry" (echo already established); parenthesised stone types;
  "your hundredth run" → "run 100" for a punchier close.
- Hook kept as one sentence; all four labelled lines kept so no
  required line can be missed.
- Final counts verified by main.py's self-check at build time
  (characters including newlines, and words) and recorded in
  SUBMIT.md.

## Program

main.py (Python 3.13, standard library only) writes the four-line
pitch to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The
pitch text is embedded as data; a self-check asserts exactly four
lines, one sentence in the Hook line, ≤800 characters and ≤120 words
before writing, so a careless edit fails loudly instead of shipping
an invalid entry. Output is deterministic: same bytes every run.
