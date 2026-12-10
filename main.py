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


def validate_sentence(sentence: str) -> None:
    # Entry gate: the judged sentence must be a single, non-blank sentence
    # of 1-180 characters. Fail loudly rather than writing an invalid entry.
    if not sentence.strip():
        raise ValueError("entry sentence must not be blank")
    if len(sentence) != len(sentence.strip()):
        raise ValueError("entry sentence must not have leading/trailing whitespace")
    if len(sentence) > 180:
        raise ValueError(
            f"entry sentence is {len(sentence)} chars, over the 180-char limit"
        )
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with '.'")


def main() -> None:
    validate_sentence(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
