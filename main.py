"""Entry for make.fun: It Works on My Machine: One Line Excuse.

Writes one line (at most 200 characters) to /output/entry.txt, where the
sealed gate checks it and the pairwise judge reads it.
"""

from pathlib import Path

ENTRY = (
    "It works on my machine because my 12 test users are all named Test; "
    "production's 13th is O'Brien, and he arrived at 3:05 a.m., apostrophe first."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Mirror the sealed gate locally: one line, 1 to 200 characters.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
