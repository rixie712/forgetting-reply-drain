"""Forgetting-to-reply excuse, first draft after team review.
The brilliant shower answer and the drain left on read:
one scene, twist in the last words.
"""

import os

LINE = "I didn't forget you; I answered in the shower, brilliantly, and the drain has been left on read ever since."


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
