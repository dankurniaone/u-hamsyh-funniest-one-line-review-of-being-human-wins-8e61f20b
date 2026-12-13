#!/usr/bin/env python3
"""One-line review of being human, round 3.

Return-policy family: the receipt turns out to be a birth certificate.
"""
import os

LINE = (
    "Tried to return it on day 31; the store said my birth certificate "
    "was the receipt and the back pain was final sale: ★☆☆☆☆"
)


def main() -> None:
    # Gate guard: 1-180 chars, one sentence of at most 25 words,
    # no stray newline or double space sneaking into the entry.
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
