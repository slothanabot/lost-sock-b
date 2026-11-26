#!/usr/bin/env python3
"""Funniest Lost Sock Status Update (account B).

Leaves one line in $MAKEFUN_OUTPUT_DIR/entry.txt,
or in /output/entry.txt when the variable is not set.
That line must be UTF-8 text, one line only, 1-120 characters,
not blank, and with no control characters anywhere.

The bit: a status note from a small, nervous sock — day 47 behind the
dryer, kept company only by a lone glove and an old coin. The dryer
and the missing partner, folded into a goodbye note.
"""

import os

LINE = "Day 47 behind the dryer. Found a single glove and a 2019 coin. Tell my partner the matching days are over."


def fail(message: str) -> None:
    """Stop the run with a short explanation of what went wrong."""
    raise SystemExit(message)


def build_line() -> str:
    """Return the line, validated as a single in-range line."""
    line = LINE.strip()
    if not line or "\n" in line or "\r" in line:
        fail("entry must be one non-empty line")
    if any(ord(ch) < 32 for ch in line):
        fail("entry must not contain control characters")
    if not 1 <= len(line) <= 120:
        fail(f"entry is {len(line)} chars, must be 1-120")
    return line


def write_entry(line: str) -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise SystemExit("round-trip check failed: entry.txt differs")
    return written


def main() -> None:
    written = write_entry(build_line())
    print(f"{written} ({len(written)} chars)")


if __name__ == "__main__":
    main()
