#!/usr/bin/env python3
"""Write a single bathroom-mirror note to /output/entry.txt.

Ten drafts were duelled against the bounty judge's brief; the winner
is fixed here. The program's only job is to deliver that line exactly,
byte for byte, on every run.
"""

import os

NOTE = "Brush your teeth, drink some water, and remember: you're the best thing in this house. (Yes, better than the cat.)"

OUTPUT_PATH = "/output/entry.txt"


def deliver_note():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    deliver_note()
