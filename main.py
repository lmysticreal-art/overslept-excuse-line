#!/usr/bin/env python3
"""Write the one-line oversleeping excuse to /output/entry.txt."""

import os

LINE = (
    "I snoozed my 6:40 alarm 9 times, then my cat sat on my face "
    "and filed for full custody of the bed."
)


def main() -> None:
    # Gate: UTF-8, single line, 1-120 characters.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
