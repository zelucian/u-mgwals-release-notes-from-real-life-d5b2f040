#!/usr/bin/env python3
"""Release Notes From Real Life - a make.fun entry.

Writes one brutally honest changelog line for an everyday habit to
entry.txt. Deterministic: no network, no randomness, no input.
"""

import os
import sys

LINE = (
    "v1.7: Coffee cut from four cups a day to three; "
    "the fourth, at 3 p.m., is now logged as a meeting."
)


def main() -> int:
    line = LINE
    if not line.strip():
        print("error: entry line is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 160:
        print(
            f"error: entry line is {len(line)} characters, must be 1-160",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
