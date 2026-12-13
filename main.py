#!/usr/bin/env python3
"""One-line review of being human, round 5: assembly family."""

import os

LINE = (
    "Assembly took nine months and 40% of the buttons are decorative; "
    "I found the crying one by accident at a wedding: ★★☆☆☆"
)


def main() -> None:
    # Gate: 1-180 chars, one sentence, max 25 words, rating included.
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
