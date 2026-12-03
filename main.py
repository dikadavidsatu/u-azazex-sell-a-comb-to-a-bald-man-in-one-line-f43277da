#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry program.

Writes a single sales line to /output/entry.txt.

The pitch sells sunscreen to a vampire: the person who needs it least,
because sunlight is lethal to him. The line is played dead straight as a
real offer — product named, price given, reason given — and the laugh
lands in the last few words.
"""

import os

ENTRY = (
    "SPF 100 sunscreen for vampires, $9.99 a bottle \u2014 because even the "
    "undead burn, and your coffin has a window; sunrise never knocks."
)


def main() -> None:
    # The gate refuses anything outside 1-199 characters or only
    # whitespace, so validate here and fail loudly instead of writing
    # an entry the judge would never see.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199 or not text.strip():
        raise SystemExit(
            "entry fails the gate: %d characters" % len(text)
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print("characters: %d" % len(text))


if __name__ == "__main__":
    main()
