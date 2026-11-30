#!/usr/bin/env python3
"""Your Fridge's Worst Advice - make.fun entry (program/v1).

Writes one line of terrible advice from a fridge to its owner to
/output/entry.txt. Deterministic, stdlib only: no network, no input,
no randomness, no environment reads. The line is fixed in this file.
"""

import os

LINE = (
    "The light in here died months ago, so eat the leftovers in the "
    "dark \u2014 food tastes braver when you can\u2019t see what you\u2019re "
    "doing."
)

MAX_CHARS = 280


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "entry is %d chars, over the %d limit" % (len(line), MAX_CHARS)
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
