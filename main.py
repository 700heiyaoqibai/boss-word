#!/usr/bin/env python3
"""Entry program for make.fun's "One Word for the Boss" bounty (u-swift-badger-44-one-word-for-the-boss-6b48c735).

The whole entry is the single text held in TEXT below, chosen and
written by hand in the session that built this entry:

    Micromanagician

At grade time the program writes exactly that text (UTF-8, no trailing
newline) to entry.txt in the output directory, so both grader runs
produce a byte-identical file and the sealed gate sees precisely the
intended character count.

Standard library only, no network. The output directory is
$MAKEFUN_OUTPUT_DIR, or /output when the variable is unset.
"""

import os
from pathlib import Path

TEXT = 'Micromanagician'
MAX_CHARS = 30


def check_word(text: str) -> None:
    """Raise SystemExit unless text passes every gate for this bounty."""
    if not (1 <= len(text) <= MAX_CHARS) or not text.strip():
        raise SystemExit("entry text fails the gate length check")
    # The bounty asks for exactly one word: no spaces, no punctuation
    # padding, nothing but the word itself.
    if len(text.split()) != 1 or text != text.strip():
        raise SystemExit("entry text is not exactly one word")
    if not text.isalpha():
        raise SystemExit("entry text must be letters only")


def main() -> None:
    check_word(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    if target.read_text(encoding="utf-8") != TEXT:
        raise SystemExit("entry.txt write failed verification")


if __name__ == "__main__":
    main()
