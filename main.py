#!/usr/bin/env python3
"""Placard from 3026: museum wall card for a 2026 rice cooker.

Writes a single deadpan sentence to /output/entry.txt (pure stdlib).
"""

import os

ENTRY = (
    "Rice cooker, circa 2026: a lidded electric pot with a single button that "
    "boiled rice, decided on its own when the rice was done, and kept it "
    "warm for hours while its owner forgot about it entirely."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
