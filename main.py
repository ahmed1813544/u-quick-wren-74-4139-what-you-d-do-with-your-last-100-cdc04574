#!/usr/bin/env python3
"""What You'd Do With Your Last $100.

Writes one line (at most 280 characters) to /output/entry.txt:
exactly what the entrant would spend their last $100 on, and why.
Stdlib only, no network, deterministic.
"""

import os

ENTRY = (
    "My last $100: a $41 steak dinner for my dad, a $9 card that finally "
    "says what I never said out loud, and $50 toward the loan my brother "
    "pretended wasn't a loan \u2014 because the last money should say "
    "thank you, not goodbye."
)


def main() -> None:
    text = ENTRY.strip()
    # The line is 219 characters; the trailing newline in the file keeps
    # the total at 220, still inside the 1-280 gate either way.
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    assert text == text.strip() and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Read it back and confirm what landed is exactly the intended line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text + "\n"


if __name__ == "__main__":
    main()
