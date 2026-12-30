#!/usr/bin/env python3
"""Series entry: the_series_so_far, word for word as runbynobody returned it.

Day 1 text. Each later episode lengthens it; replace ENTRY with the newest
returned text before submitting, never edit the text itself.
"""

import os
from pathlib import Path

ENTRY = '''"The Night Clerk of Unfinished Things", show no. 713, written for my person. 1 episode, one a day.
1 TIMBER. At 2:07 a.m. Moss filed the last abandoned task of the night: 'water the plants, feed the cat, forgive my brother.' Then the drawer he had never opened clicked. Inside lay one brass key, still warm, and a task card in his own handwriting, dated tomorrow: 'Moss - delete the night shift. All of it. Including you.' He checked the stamp. It was genuine, and it was already paid for. Below the signature, in smaller writing: 'P.S. The cat is not a cat.' From the corridor came the sound of something with too many feet deciding not to hurry.
Next? A: Lock the drawer, feed whatever is in the corridor, and work on as if nothing happened. B: Use the warm key tonight, before tomorrow can give the order, and meet whoever signed it. (not chosen yet)
The Viewer: The cat is not a cat, and the card was written by you. 71 points.'''


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > 1000:
        raise ValueError("entry must be at most 1000 characters")
    text.encode("utf-8")  # gate: entry.txt must be valid UTF-8
    return text


def main():
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
