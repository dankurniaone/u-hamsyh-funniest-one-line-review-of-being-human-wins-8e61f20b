import os

LINE = (
    "Rented this body sight unseen; landlord calls the back pain "
    "'character,' the insomnia 'open-plan,' and keeps raising the rent: "
    "★☆☆☆☆"
)


def main():
    # Gate: 1-180 chars, one sentence of at most 25 words, no newlines.
    assert 1 <= len(LINE) <= 180
    assert len(LINE.split()) <= 25
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
