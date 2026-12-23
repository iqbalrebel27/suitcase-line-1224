"""Mrs. Patel Asked If I Live Here: write the suitcase line to /output."""

import os

LINE = (
    "day 6 by the front door, still zipped. mrs. patel in 3B asked if i live here now. "
    "your damp swimsuit is in here starting a family"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
