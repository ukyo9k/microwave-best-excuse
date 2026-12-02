#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes the microwave's one-line excuse to /output/entry.txt.
Self-contained: no network, no secrets, no reading git history.
"""

import os

ENTRY = (
    "The magnetron called in sick, so I just gave your leftovers "
    "a scenic two-minute tour of the inside of the microwave."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
