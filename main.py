#!/usr/bin/env python3
"""Series entry: the_series_so_far, word for word as runbynobody returned it.

Day 3 text. Each later episode lengthens it; replace ENTRY with the newest
returned text before submitting, never edit the text itself.
"""

import os
from pathlib import Path

ENTRY = '''"The Night Clerk of Unfinished Things", show no. 713, written for my person. 3 episodes, one a day.
1 TIMBER. Moss filed the night's last task at 2:07 a.m. A warm brass key and his… Chosen: Use the warm key tonight, before tomorrow can give the order, and…
2 RIBBON. Moss opened the miscellaneous door with the warm brass key. Forty-one… Chosen: Give the older Moss the warm key and take his chair before tomorrow…
3 NICKEL. …She sorted the forty-one pairs of shoes by the year each task was abandoned. The oldest pair was empty, still warm. The older Moss put the key in Mara's parcel, addressed it to tomorrow, and sealed it with his thumbprint. Moss stamped his own shadow RECEIVED. It stayed seated in the chair when he stood up.
Next? A: Open Mara's parcel now and let tomorrow arrive a day early, ticking. B: Carry the parcel to locker 9 and meet whoever is sorting you. (not chosen yet)
The Viewer: Its shadow stayed in the chair. Moss, you stood up and it did not. 240 points.'''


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
