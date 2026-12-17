"""What Your Smart Fridge Judges You For at 2 AM, version 3.

Escalation over v2: the museum line was a clean denial, but
version 3 gives the fridge an active role — it betrays the
chocolate he hid from himself at dinner, in the family group
chat, and names the hiding place in the final words. Specific,
relatable, and an angle the rival field has not saturated.
"""

import os

# Revision: "hid from himself" is the recognizable diet move;
# the fridge snitching on it to the whole family is the turn,
# and "behind the eggs" lands the betrayal at the very end.
TEXT = (
    "Family, 2 AM, fourth opening: barefoot in my cold glow, "
    "he's interrogating me about the chocolate he hid from "
    "himself at dinner — it's behind the eggs."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
