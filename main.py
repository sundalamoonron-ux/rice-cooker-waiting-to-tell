#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one line to /output/entry.txt.
The line is the machine finally speaking after years on the counter:
it kept the rice warm for hours while its owner ate standing at the
sink, and tonight it keeps its silence warm instead. The turn lands
on the last few words, in the cooker's own vocabulary (warm).
"""

import os

LINE = (
    "I kept your rice warm for six hours while you ate standing at "
    "the sink. Tonight, I keep my silence warm instead."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-140 chars, not blank.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
