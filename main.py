"""What Your Smart Fridge Judges You For at 2 AM, version 8.

Staged for the final interval. Version 7 (screensaver) took
the round-2 slot; version 8 changes the angle completely:
at the fourth 2 AM opening he reads every sauce label the
way nobody reads terms and conditions, skips everything,
eats plain rice standing up, and the fridge closes the
report with the two words that finish the joke.
"""

import os

# Revision: premise first, family moved next to the verdict,
# and "he accepted" left as the final two words so the
# terms-and-conditions turn lands at the very end.
TEXT = (
    "2 AM, fourth opening: he read every sauce label like "
    "terms and conditions, skipped everything, ate plain "
    "rice standing up — family, he accepted."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
