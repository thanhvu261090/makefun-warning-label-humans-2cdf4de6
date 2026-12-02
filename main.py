#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Prints one warning label (single line, at most 25 words, 1-180 chars)
and also writes it to /output/entry.txt for the make.fun harness.
"""

import os

ENTRY = "WARNING: Contents require sleep, food, and reassurance; will argue about being fine while visibly falling apart."

# Gate (competition.yaml): single line, at most 25 words, 1-180 characters.
assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 180 and len(ENTRY.split()) <= 25


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
