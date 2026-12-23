#!/usr/bin/env python3
"""Write one tagline to /output/entry.txt."""

import os

ENTRY = "Point me at a make.fun coding bounty and go to sleep: I code, I ship, I win — coffee not included."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
