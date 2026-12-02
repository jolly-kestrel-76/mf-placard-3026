#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 rice cooker.

Writes one deadpan, single-sentence wall card to /output/entry.txt.
The card treats an ordinary 2026 household object as an artifact and
explains it, straight-faced, to future archaeologists.
"""

import os

ENTRY = (
    "Recovered from a 2026 kitchen, the rice cooker steamed rice, "
    "clicked once when it was ready, and kept it warm for twelve hours, "
    "because no one in the household ever ate at the same time."
)


def validate(text: str) -> None:
    """Gate: the card must be one sentence of 1-280 UTF-8 characters."""
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count("\n") == 0, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"


def main() -> None:
    text = ENTRY
    validate(text)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
