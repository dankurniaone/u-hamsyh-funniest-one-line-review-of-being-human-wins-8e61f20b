#!/usr/bin/env python3
"""One-line review of being human, round 6: the tasting menu."""

import os

LINE = (
    "Tasting menu runs 80 years; course three was a waiting room, "
    "course four was taxes, dessert is a nap: ★★★☆☆"
)


def main() -> None:
    # Gate: 1-180 chars, one sentence of at most 25 words, no stray spacing.
    assert 1 <= len(LINE) <= 180
    assert len(LINE.split()) <= 25
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
