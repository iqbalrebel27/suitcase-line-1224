"""Leo Wants a Pillow: write the suitcase line to /output."""

import os

LINE = (
    "leo, 6, hid inside me at 4:30 with a torch and your airport mints. "
    "his mum found everyone else an hour ago. he wants a pillow now"
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
