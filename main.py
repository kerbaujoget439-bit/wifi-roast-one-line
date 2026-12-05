#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single original roast of the entrant's own Wi-Fi network
to /output/entry.txt. Deterministic: no network, no files outside
this repository.
"""

import os

# REVISED: the one-corner router angle — more concrete, fresher
# comparison, and the punchline reverses at the end instead of
# explaining. The flat is split into internet vs. hope.
ENTRY = (
    "My Wi-Fi only works in the corner by the plant, so I pay full rent "
    "for a flat where one square metre has internet and the rest has hope."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} code points"
    assert text == text.strip() and "\n" not in text
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
