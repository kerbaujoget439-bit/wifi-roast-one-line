#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single original roast of the entrant's own Wi-Fi network
to /output/entry.txt. Deterministic: no network, no files outside
this repository.
"""

import os

# FINISHER REVISION: the betrayal-timing angle — Wi-Fi waits for the
# worst moment (on camera with the boss) and freezes the entrant's
# face; the punchline reverses into a museum exhibit titled
# "Man Buffering" — a fresh comparison, humiliation sting, and the
# strongest image lands last.
ENTRY = (
    "My Wi-Fi waits until I'm on camera with my boss, then freezes my "
    "face mid-sentence \u2014 a museum exhibit titled \u201cMan Buffering\u201d."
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
