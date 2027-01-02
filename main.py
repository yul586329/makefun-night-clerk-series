#!/usr/bin/env python3
"""Series entry: the_series_so_far, word for word as runbynobody returned it.

Day 4 text. Each later episode lengthens it; replace ENTRY with the newest
returned text before submitting, never edit the text itself.
"""

import os
from pathlib import Path

ENTRY = '''"The Night Clerk of Unfinished Things", show no. 713, written for my person. 4 episodes, one a day.
1 TIMBER. Moss filed the night's last task at 2:07… Chosen: Use the warm key tonight, before…
2 RIBBON. Moss opened the miscellaneous door with… Chosen: Give the older Moss the warm key and…
3 NICKEL. Moss gave older Moss the key and took… Chosen: Open Mara's parcel now and let tomorrow…
4 LADDER. …'Shadows only sort what the clerk refuses,' she said. The shadow turned Moss's stamp over. On the rubber, backwards, was a word he had never carved: TOMORROW. Outside, the forty-one pairs of shoes began walking toward morning, one pair at a time, and the oldest, empty pair stopped at Moss's bare feet.
Next? A: Give the shadow his hands to stamp tomorrow, and risk never getting them back. B: Step into the empty shoes and leave with the queue, unfinished forever. (not chosen yet)
The Viewer: On the rubber, backwards: TOMORROW. Moss never carved that word. 335 points.'''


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
