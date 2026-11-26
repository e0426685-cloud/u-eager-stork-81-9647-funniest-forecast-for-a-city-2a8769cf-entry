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


def output_path():
    """Resolve the entry file path.

    Honors MAKEFUN_OUTPUT_DIR so the entry can be written to a custom
    location (e.g. a scratch dir in CI); defaults to /output.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Verify the write round-tripped byte-identically before reporting.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("entry.txt does not match the intended line")
    print(f"wrote {len(written)} chars to {path}")


if __name__ == "__main__":
    main()
