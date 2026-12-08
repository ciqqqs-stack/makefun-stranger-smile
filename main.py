#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile to /output/entry.txt."""

import os

SENTENCE = (
    "You look like the kind of person who returns the shopping cart, "
    "and honestly, that one small habit is exactly why the world still works."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(SENTENCE) <= 280, "sentence must be 1-280 characters"
    assert SENTENCE.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == SENTENCE, "entry.txt content does not match the sentence"
    print(f"Wrote {len(SENTENCE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
