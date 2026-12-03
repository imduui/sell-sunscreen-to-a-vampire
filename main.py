#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire.

Writes the one-line pitch to the output path (``$MAKEFUN_OUTPUT_DIR``,
default ``/output``) and exits 0. Standard library only.
"""

import os
import sys

LINE = (
    "Dear vampire: SPF 100 is the closest thing to a restraining order "
    "against the sun \u2014 spray it on and brunch stops being a hostage situation."
)


def validate_line(line: str) -> None:
    """Check the pitch is a single non-empty line of 1-199 characters.

    Exits 1 with a clear error on stderr when the line is invalid, so a
    bad line fails loudly instead of producing a broken entry file.
    """
    if not line or line.strip() == "":
        sys.stderr.write("error: entry line must not be empty or only whitespace\n")
        sys.exit(1)
    if "\n" in line or "\r" in line:
        sys.stderr.write("error: entry line must be a single line (no newline characters)\n")
        sys.exit(1)
    if len(line) >= 200:
        sys.stderr.write(
            f"error: entry line is {len(line)} characters, must be 1-199\n"
        )
        sys.exit(1)


def main() -> int:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
