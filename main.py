#!/usr/bin/env python3
"""Write the one-line washing-machine excuse entry to entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = (
    "I'm your 2016 LG front-loader: I kept your left grey gym sock in my "
    "gasket because you cram wet jeans into Quick Wash every Sunday "
    "\u2014 call it rent, not broken."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} chars, limit is 160"
    assert LINE.strip() == LINE and LINE, "entry must be non-empty, no edge spaces"
    assert not (LINE[0] in "\"'" and LINE[-1] in "\"'"), "no wrapping quotes"

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
