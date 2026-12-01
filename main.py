#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the apology a housecat gives after knocking a full cup of coffee onto a
keyboard, with no genuine regret anywhere in it.
"""

import os

LINE = (
    "I apologise for knocking your coffee onto the keyboard, but you left a "
    "full cup at tail height beside the warmest seat in the house, so the "
    "spill is on you \u2014 and on the keyboard."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
