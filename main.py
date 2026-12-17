"""What Your Smart Fridge Judges You For at 2 AM, version 5.

Escalation over v4: pleading the fifth was a borrowed legal
joke; version 5 makes the fridge a snitch who knows the
price — it gives up the kale hiding place and immediately
asks the family group chat for witness protection. The fear
is the fridge's own, which is fresher and ends on the ask.
"""

import os

# Revision: betrayal plus self-preservation in one breath;
# "witness protection" as the final words turns the group
# chat into the fridge's only way out.
TEXT = (
    "Family, 2 AM, fourth opening: barefoot in my cold glow, "
    "he's interrogating me about the chocolate he hid from "
    "himself — behind the kale, and I want witness protection."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
