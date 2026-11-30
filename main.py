"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defence of a strange food pairing to /output/entry.txt.
"""

import os
import shutil

LINE = (
    "Hot jollof rice under cold vanilla ice cream is genius: the rice melts "
    "it into a smoky cream sauce, and my cousin Ada scraped the plate clean "
    "with her thumb at 2 a.m. \u2014 twice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
