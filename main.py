#!/usr/bin/env python3
"""One-line recipe for the perfect pancakes (make.fun entry).

Writes exactly one line of UTF-8 text (<=200 chars) to /output/entry.txt,
falling back to ./entry.txt when /output is not writable. Deterministic:
the same bytes on every run. Pure stdlib, no network, no randomness,
no file reads outside the repo.
"""

import os
import sys

os.umask(0o022)

LINE = (
    "Whisk 1 cup flour, 1 cup buttermilk, 1 egg and 2 tsp baking powder "
    "barely mixed, lumps welcome, rest 10 minutes, then ladle onto a medium-low "
    "buttered pan and flip when bubbles pop and the edges set."
)


def main() -> int:
    text = LINE.strip()
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    data = (text + "\n").encode("utf-8")
    for path in ("/output/entry.txt", "entry.txt"):
        try:
            with open(path, "wb") as f:
                f.write(data)
            return 0
        except OSError:
            continue
    return 1


if __name__ == "__main__":
    sys.exit(main())
