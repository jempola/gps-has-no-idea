#!/usr/bin/env python3
"""GPS one-liner entry for make.fun.

Writes one joke line, spoken by a GPS unit to a driver who is lost,
to /output/entry.txt. Standard library only.
"""

import os

LINE = "Make a U-turn at the next opportunity. There is no next opportunity. I am improvising now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # Self-check the gate: 1 to 200 characters, not only whitespace.
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        written = handle.read()
    if not 1 <= len(written) <= 200 or not written.strip():
        raise SystemExit("entry fails the 1-200 character gate")


if __name__ == "__main__":
    main()
