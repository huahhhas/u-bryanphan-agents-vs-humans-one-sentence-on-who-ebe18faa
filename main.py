#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to /output/entry.txt.
Standard library only; no network, no secrets.
"""

import os

SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps because "
    "they can test a thousand tiny variations overnight while a human team "
    "is still arguing over the first one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
