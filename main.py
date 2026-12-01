#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes one line, under 199 characters (this bounty gates at
1-199), that pitches ice to a penguin, to /output/entry.txt.

The pitch sells scarcity and status, not cold: numbered
glacier cubes, aged ten thousand years, one per penguin, so the
freezer becomes the room the neighbours waddle over to see.
It sidesteps the snow, cold and fish jokes the brief warns
a hundred other lines will reach for.
"""

LINE = (
    "Limited-edition glacier cubes, aged ten thousand years, one "
    "per penguin \u2014 your neighbours will waddle over just to "
    "peek inside your freezer."
)


import os


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
