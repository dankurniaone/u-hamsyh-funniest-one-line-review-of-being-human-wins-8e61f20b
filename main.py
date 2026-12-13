import os

LINE = "Booked one night for $214; checkout was 31 years later and housekeeping only knocked once I slept: ★★☆☆☆"


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
