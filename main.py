"""What Your Smart Fridge Judges You For at 2 AM, version 6.

Escalation over v5: witness protection was the ask; version
6 names the exact price a fridge pays for snitching —
unplugging — then denies snitching while snitching, and
still ends on the kale. Two turns, one sentence.
"""

import os

# Revision: "snitches get unplugged" is the fridge-specific
# threat; "you didn't hear it from me" followed immediately
# by the hiding place is the contradiction that sells it.
TEXT = (
    "Family, 2 AM, fourth opening: he's interrogating me about "
    "the chocolate he hid from himself — snitches get unplugged, "
    "so you didn't hear it from me: behind the kale."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
