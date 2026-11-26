#!/usr/bin/env python3
"""Funniest Excuse for Skipping a Meeting.

A one-line excuse, sharp enough to get you out of a pointless meeting.
The program writes the excuse to /output/entry.txt (the path the
make.fun program/v1 harness grades) and prints it for good measure.
Standard library only, no input, no network, fully deterministic.
"""

import os

EXCUSE = (
    "Can't make it \u2014 I'm stuck in a mandatory meeting about cutting "
    "down on meetings, and it's already in its third hour."
)


def main() -> None:
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"excuse must be 1-200 characters, got {len(text)}")
    # No trailing newline: the gate counts every character in entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
