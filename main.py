#!/usr/bin/env python3
"""Write a dog's one-line Yelp review of living with its owner."""

import os

LINE = (
    "★★★★☆ Management apologizes to the Roomba he trips over, throws my "
    "ball twice, then declares us 'both tired' — but he cries at dog movies "
    "and his left sock is my pillow, so I'll renew the lease."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("./out", exist_ok=True)
        with open("./out/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
