#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't.

Writes a single-line funny weather forecast for the invented city of
Drizzleford to /output/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "In Drizzleford, expect light rain, heavy sighs, and a 100% chance "
    "your umbrella files for divorce by noon."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
