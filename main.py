import os

LINE = (
    "Ticket #4,812: I can hear my own breathing at 4:58 p.m.; "
    "support closed it as 'working as intended': ★★☆☆☆"
)


def main():
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 chars"
    assert len(LINE.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
