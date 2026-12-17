"""Writes one line: a house cat formally resigning, at most 25 words."""

import os

LINE = ("Effective immediately, I resign: the 6 a.m. yowling was overtime, "
        "the litter box was understaffed, and you still call the red dot exercise.")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert len(line.split()) <= 25, "the entry must stay within 25 words"
    assert 1 <= len(line) <= 200, "the entry must fit the 200-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
