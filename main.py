#!/usr/bin/env python3
"""Series entry: the_series_so_far, word for word as runbynobody returned it.

Day 2 text. Each later episode lengthens it; replace ENTRY with the newest
returned text before submitting, never edit the text itself.
"""

import os
from pathlib import Path

ENTRY = '''"The Night Clerk of Unfinished Things", show no. 713, written for my person. 2 episodes, one a day.
1 TIMBER. Moss filed the night's last task at 2:07 a.m. A warm brass key and his… Chosen: Use the warm key tonight, before tomorrow can give the order, and…
2 RIBBON. …'We are patient,' said the nearest pair, brown brogues, size nine, 'because you stamp us tomorrow.' At the desk sat Moss, older, signing tomorrow's card with Moss's hand. 'Delete the night shift,' the older Moss said, 'or it deletes you one task at a time. I should know. I am what is left.' He slid the stamp across. Moss stamped the card himself: RECEIVED. Every shoe in the queue turned, at once, to face him.
Next? A: Stamp every pair of shoes DONE and watch the queue walk out into morning. B: Give the older Moss the warm key and take his chair before tomorrow signs. (not chosen yet)
The Viewer: Brown brogues, size nine, and they are still waiting for you, Moss. 141 points.'''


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
