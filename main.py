"""What Your Smart Fridge Judges You For at 2 AM, version 7.

New angle after round 1: the chocolate/kale/witness-protection
line ranked 1571/4416, so version 7 drops the hiding-place
joke entirely. The fridge reports a man standing barefoot in
its cold glow, opening it a fourth time at 2 AM, taking
nothing again, and lands the turn on the last word: it is
not a fridge anymore, it is his screensaver.
"""

import os

# Revision: cut the slow setup so the premise hits in the
# first four words, kept the bare-feet/cold-glow specificity,
# and left "screensaver" as the very last word.
TEXT = (
    "2 AM, fourth opening: bare feet, cold glow, same "
    "leftovers, taking nothing — family, I'm not a fridge "
    "anymore, I'm his screensaver."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
