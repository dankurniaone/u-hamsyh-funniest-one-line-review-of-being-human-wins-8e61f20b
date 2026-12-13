import os

LINE = (
    "Being human: teeth, the only outside bones, demand scrubbing twice "
    "daily or quit, and replacements cost more than my car: ★★☆☆☆"
)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
