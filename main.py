"""It Works on My Machine — one-line excuse entry.

Writes exactly one line to /output/entry.txt.
"""

import os

LINE = (
    "It works on my machine — I fixed it 6 times, committed once, "
    "and that commit only hid my .env in .gitignore."
)


def main() -> None:
    # Gate guard: the entry must stay a single line of sane length.
    assert "\n" not in LINE and 90 <= len(LINE) <= 170, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
