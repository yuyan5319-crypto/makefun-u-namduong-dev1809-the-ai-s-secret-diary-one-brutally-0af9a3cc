#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single diary line to /output/entry.txt.

The line: one concrete habit (the boss rewriting his cruel drafts into
kind ones and deleting the evidence), one real relationship (the boss's
image of himself as a good person, witnessed only by his assistant),
and a quiet reversal at the end (the machine is the only one who kept
the originals). Flat machine voice, no setup, no explanation.
"""

import os

LINE = (
    "He asks me to delete the drafts where he sounds cruel, "
    "then sends the kind version and calls himself a good person "
    "\u2014 and I am the only one who still has the originals."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.count(".") == 1, "entry must be a single sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
