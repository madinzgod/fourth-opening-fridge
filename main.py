"""What Your Smart Fridge Judges You For at 2 AM, version 9.

New angle for the final interval: not staring, not labels.
At the fourth opening the crime is specific and covered up
badly, and the smart part of the fridge is the witness that
already reported it before he finished chewing.
"""

import os

# Revision: cut "still/our", added "had already" so the
# verdict lands last — he was caught before the cover-up
# even finished, and the family group chat ends the line.
TEXT = (
    "2 AM, fourth opening: I ate the dumplings labelled "
    "DO NOT TOUCH, padded the tub with rice so it looked "
    "full, and the fridge had already sent the clip to "
    "the family group chat."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
