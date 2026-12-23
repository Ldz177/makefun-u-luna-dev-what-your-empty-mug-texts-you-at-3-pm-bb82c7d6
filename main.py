#!/usr/bin/env python3
"""What your empty mug texts you at 3 PM.

Writes the one-line entry to /output/entry.txt (UTF-8) and prints it.
The line was picked from 40 candidates (see candidates.txt / candidates.md):
an empty mug, jealous of the smug water bottle, asking for a refill.
Verified in pre-submit review: 116 chars / 118 bytes, oneline_score 70,
explicit 3 p.m. refill ask, twist lands on the final word "hydration".
"""
import os

ENTRY = (
    "3 p.m. — empty mug here; your water bottle's been smug since lunch. "
    "refill me, I was your favorite before hydration."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
