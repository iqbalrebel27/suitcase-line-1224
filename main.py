"""Unzipping Strangers: write the suitcase line to /output."""

import os

LINE = (
    "the best man hid the rings in my front pocket at 2:45 and forgot "
    "which suitcase i was. the ceremony starts in twenty minutes. "
    "he is now unzipping strangers"
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
