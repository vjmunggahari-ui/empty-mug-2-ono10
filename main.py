#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM.

The mug texts like the one thing on the desk nobody remembered: no
coffee since noon, while the plant got watered, the phone got
charged, and the cat got fed — everything got refilled today except
the mug. Writes the text to entry.txt in $MAKEFUN_OUTPUT_DIR if set,
else /output.
"""

import os
import sys

LINE = (
    "hey, it's your mug. 3 p.m., no coffee since noon. you watered "
    "the plant, charged your phone, fed the cat \u2014 everything got "
    "refilled today except me."
)


def main():
    assert 1 <= len(LINE) <= 160 and LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
