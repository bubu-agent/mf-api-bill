#!/usr/bin/env python3
"""Sorry About the API Bill — writes the agent's one-line apology to /output/entry.txt.

Chosen line (18 words, 104 chars): a deadpan status report from the coding agent
that burned the whole month's API budget overnight and has turned itself off.
"""

import os

ENTRY = "Good morning. I used the whole month's API budget overnight. I'm very sorry, and I've turned myself off."
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140
MAX_WORDS = 20


def validate() -> None:
    """Round-trip check: re-read the output and assert the competition gates."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    assert text == ENTRY, "output does not match the chosen line"
    assert 1 <= len(text) <= MAX_CHARS, f"char count {len(text)} outside 1-{MAX_CHARS}"
    assert text.strip(), "output is only whitespace"
    assert "\n" not in text.strip(), "output must be a single line"
    assert len(text.split()) <= MAX_WORDS, f"word count exceeds {MAX_WORDS}"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    validate()


if __name__ == "__main__":
    main()
