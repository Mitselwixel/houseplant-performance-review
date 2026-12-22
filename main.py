#!/usr/bin/env python3
"""Write the houseplant's annual performance review of its owner."""

import os

LINE = (
    "Watering 1/5, Light 2/5, Relocation: weekly. Communication: only "
    "during your crises. Overall: PIP\u2014your replacement is a cactus, "
    "which has shown more emotional availability."
)


def main() -> None:
    # Gate: exactly one line of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
