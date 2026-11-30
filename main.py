"""One Word Monday — entry program.

Picks one original word that sums up Monday and writes it, alone, to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

Python 3.13 standard library only. No network, no input files, no
environment secrets. The output is a fixed, validated single word, so
every run is deterministic.
"""

import os
import sys

WORD = "reboot"

MAX_CHARS = 16


def validate(word):
    """Check the word against the competition gate before writing it."""
    if not word:
        raise ValueError("word must not be empty")
    if len(word) > MAX_CHARS:
        raise ValueError("word must be at most 16 characters")
    if word != word.strip() or any(ch.isspace() for ch in word):
        raise ValueError("word must be a single token with no whitespace")
    if not word.isalpha():
        raise ValueError("word must be letters only")
    return word


def main():
    word = validate(WORD)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)
    # Re-read what landed and re-check it against the gate, so a bad
    # write fails loudly here instead of silently reaching the judge.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    validate(written)
    if written != word:
        raise ValueError("written entry does not match the chosen word")
    return 0


if __name__ == "__main__":
    sys.exit(main())
