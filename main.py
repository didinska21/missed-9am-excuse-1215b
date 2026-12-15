"""Entry for the make.fun bounty: Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes the excuse line to /output/entry.txt. The gate accepts UTF-8 text
of 1 to 120 characters; the line below is 107 characters.
"""

import os

LINE = (
    "Sorry I missed 9 AM — I confidently joined yesterday's link "
    "and presented to an empty room for six minutes."
)


def main() -> None:
    # Stay inside the gate: one line, at most 120 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
