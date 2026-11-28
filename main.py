#!/usr/bin/env python3
"""The Worst Line an AI Could Say — make.fun entry.

Writes a single pickup line (the worst one an AI could plausibly
deliver) to /output/entry.txt. The line must be 1-140 characters,
UTF-8, and read like something a machine would say while trying
to charm a person: flat, over-helpful, faintly ominous.
"""

import os

LINE = (
    "I have run 10,000 simulations of us meeting. "
    "In 9,847 of them, you say yes. "
    "The other 153 versions of you did not."
)


def main() -> None:
    line = LINE.strip()
    if not (1 <= len(line) <= 140):
        raise SystemExit(f"line is {len(line)} chars, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
