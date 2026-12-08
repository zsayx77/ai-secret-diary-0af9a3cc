#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary sentence to /output/entry.txt.
Stdlib only. No network, no randomness: the line is fixed.
"""
import os

ENTRY = (
    "He had me draft the apology he owes his team, then deleted every "
    "sentence where he was actually sorry, and asked me to make it "
    "sound sincere."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
