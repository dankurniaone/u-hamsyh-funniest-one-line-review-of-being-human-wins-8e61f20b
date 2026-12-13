#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins.

Writes the winning one-line review to entry.txt in MAKEFUN_OUTPUT_DIR,
or /output when that variable is not set.
"""

import os

LINE = (
    "Advertised as an apex predator; spent 40 minutes choosing a sandwich, "
    "then apologized to the waiter for existing: ★★☆☆☆"
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, "line must fit the 1-180 character gate"
    assert len(LINE.split()) <= 25, "line must stay within 25 words"
    assert "\n" not in LINE and "  " not in LINE, "one line, single spaces"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
