"""What Your Smart Fridge Judges You For at 2 AM, version 4.

Escalation over v3: same interrogation, two upgrades. The
fridge now pleads the fifth and betrays him in the same
breath, and the chocolate hides behind the kale — health-food
camouflage is funnier than eggs and makes the final word the
punchline. Premise, specificity and turn all stay.
"""

import os

# Revision: "I plead the fifth, but" is a second joke stacked
# on the interrogation; ending on "kale" instead of "eggs"
# makes the hiding place itself the laugh.
TEXT = (
    "Family, 2 AM, fourth opening: barefoot in my cold glow, "
    "he's interrogating me about the chocolate he hid from "
    "himself — I plead the fifth, but it's behind the kale."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
