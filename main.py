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


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
