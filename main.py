#!/usr/bin/env python3
"""Write the four-line game pitch for The Hundred-Play Pitch Jam.

The entry is one pitch in exactly four lines (Name, Hook, Core loop,
Why replay), written to <output>/entry.txt where <output> is
$MAKEFUN_OUTPUT_DIR when set and /output otherwise. The pitch is
embedded below as data, so every run writes the same bytes.
Pure standard library, no network.
"""

import os
import sys
from pathlib import Path

LINES = [
    "Name: Echo Cartographer",
    "Hook: You map a pitch-black cave by shouting, and every echo you catch paints one more stretch of tunnel you can dare to cross.",
    "Core loop: Tap to shout: sound rings ripple out and briefly light every wall they touch, so you sprint through the glow, grab an echo stone, and shout again before darkness swallows the path — while falling rocks rumble a warning just before they drop.",
    "Why replay: Every cave is generated fresh, the two stones you carry rewrite your shout (wider rings, wall-piercing, rock-luring), and a daily seeded cave lets you chase friends' depths — so run 100 is a new cave, a new voice, and a deeper record to beat.",
]

MAX_CHARS = 800
MAX_WORDS = 120


def pitch_text() -> str:
    return "\n".join(LINES) + "\n"


def check(text: str) -> None:
    """Fail loudly if an edit breaks the bounty format.

    Exactly four lines; the Hook line carries one sentence (one
    full stop, at its end); the whole pitch stays within the
    800-character gate and the 120-word description limit.
    """
    lines = text.rstrip("\n").split("\n")
    assert len(lines) == 4, f"pitch must be 4 lines, got {len(lines)}"
    hook = lines[1]
    assert hook.count(".") == 1 and hook.endswith("."), "hook must be one sentence"
    assert 1 <= len(text) <= MAX_CHARS, f"chars {len(text)} outside 1..{MAX_CHARS}"
    words = len(text.split())
    assert words <= MAX_WORDS, f"words {words} over {MAX_WORDS}"
    assert text.strip(), "pitch must not be only whitespace"


def main() -> int:
    text = pitch_text()
    check(text)
    dest_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest_dir.mkdir(parents=True, exist_ok=True)
    (dest_dir / "entry.txt").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
