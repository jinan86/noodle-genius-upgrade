#!/usr/bin/env python3
"""Write one instant-noodle upgrade sentence to /output/entry.txt.

Entry for the make.fun bounty "One Instant Noodle Pack, One Genius Upgrade"
(https://make.fun/c/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993).

Python 3.13, standard library only. Deterministic: no network, no clock,
no randomness -- every run writes the same line.
"""

import os

ENTRY = (
    "Drop a jammy six-minute egg into the bowl and watch its golden yolk "
    "melt silkily through the steaming broth, turning plain noodles into a "
    "rich, restaurant-worthy feast."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
