#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one line to /output/entry.txt.

The line is the machine finally speaking after years on the counter:
every night its owner scrapes the burnt crust off the bottom of the
pot and calls it the best part, so tonight the cooker confesses the
crust was no accident. The turn lands on the last few words, in the
cookers own dry vocabulary (burnt, crust, bottom, scrape).
"""

import os

LINE = (
    "You scrape the burnt crust off the bottom and call it the best part. "
    "I burned it on purpose once \u2014 you've been asking for it ever since."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-140 chars, not blank.
    # The line must also be exactly one line with no surrounding whitespace,
    # so the file the grader reads is byte-identical to LINE.
    assert 1 <= len(LINE) <= 140, "entry fails the gate"
    assert LINE == LINE.strip() and "\n" not in LINE, "entry must be one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
