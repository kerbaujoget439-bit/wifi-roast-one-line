#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single original roast of the entrant's own Wi-Fi network
to /output/entry.txt. Deterministic: no network, no files outside
this repository.
"""

import os

# DRAFT: full bars that lie, then the freeze mid-sentence.
ENTRY = (
    "My Wi-Fi shows full bars, then freezes mid-sentence \u2014 a weatherman "
    "in a thunderstorm: all confidence, no signal, and I'm the one standing "
    "in the rain."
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
