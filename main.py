#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single line (at most 280 characters) promoting Indonesia to
/output/entry.txt, where the competition gate and judge read it.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The line: one dawn in Yogyakarta, told the way it actually happens.
# A sound to hear (the dawn call to prayer), a taste handed to you by a
# stranger (sweet ginger tea), and a price that makes the whole country
# feel close and possible (breakfast for a dollar) — then the turn:
# Indonesia does not wait for you to arrive, it adopts you.
LINE = (
    "5 a.m., Yogyakarta: the call to prayer rolls over the rooftops, a "
    "stranger presses wedang jahe — sweet ginger tea, still steaming — "
    "into your hand, and the best breakfast of your life costs one dollar. "
    "Indonesia doesn't wait for you to arrive; it adopts you."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
