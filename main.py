"""What Your Smart Fridge Judges You For at 2 AM, version 2.

Escalation over v1: the book/plot-twist line still leaned on
the saturated leftovers theme. Version 2 drops leftovers
entirely for a fresher scene — he whispers an excuse to the
eggs and leaves without eating, and the fridge closes by
denying it is a museum. Premise first, punchline last.
"""

import os

# Revision: "just looking" is what people say in shops, not to
# eggs at 2 AM; that mismatch is the joke, and "museum with
# snacks" names it in the final words.
TEXT = (
    "Family, 2 AM, fourth opening: he whispered 'just looking' "
    "to the eggs and left — I am a fridge, not a museum with snacks."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
