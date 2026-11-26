#!/usr/bin/env python3
"""Deadpan forecast for Brumpletown, a city that does not exist.

One line, at most 160 characters, written to sound like a straight-faced
TV meteorologist reading off the map: concrete numbers (11 mm, 42 km/h,
12 degrees) make the invented place feel real, and the deadpan twist is
that the official advice is given to the umbrellas, not the people —
the rain falls sideways, so the umbrellas are told to stay indoors.
"""

from pathlib import Path

ENTRY = (
    "In Brumpletown, expect 11 mm of rain falling sideways at 42 km/h, "
    "a high of 12 degrees, and umbrellas officially advised to stay "
    "indoors tonight."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
