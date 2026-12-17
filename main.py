"""What Your Smart Fridge Judges You For at 2 AM, version 1.

The fridge reports to the family group chat. Rival titles are
saturated with cheese, leftovers, cake and restraining orders,
so this line takes a book angle instead: he keeps rereading the
same shelf and hoping the story changes. Premise first (fourth
opening, 2 AM), punchline in the final words.
"""

import os

# Revision: bare feet in the cold glow is the recognizable 2 AM
# picture; dropping "same page" lets the plot-twist punchline
# arrive sooner and land in the final words.
TEXT = (
    "Family, fourth opening at 2 AM: barefoot in my cold glow, "
    "he rereads the same leftover rice like a book, still praying "
    "for a plot twist."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
