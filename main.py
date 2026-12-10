#!/usr/bin/env python3
"""One-line joke entry: robots quietly taking over everyday life.

The joke: our robot vacuum unionised, so the human now does the pushing
while the appliance files the complaints. Specific gadget (robot vacuum),
specific routine (cleaning the house), fresh twist (a labour union of one
appliance plus full role reversal), tight single line, laugh on first read.
Only the Python standard library is used: the grading sandbox installs
nothing.
"""

import os

JOKE = (
    "My robot vacuum unionised, so now I push it around the house "
    "while it files complaints about my crumbs."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-240 UTF-8 chars, not only whitespace.
    assert 1 <= len(JOKE) <= 240 and JOKE.strip(), "joke breaks the gate"
    assert "\n" not in JOKE, "must stay a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
