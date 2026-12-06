#!/usr/bin/env python3
"""Cat-name entry for make.fun bounty
u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.

Writes a single line of plain text -- the cat's name and the real
reason behind it -- to /output/entry.txt, exactly as the grader reads it.
"""

import os

ENTRY = "Bagel \u2014 because she's round and brown, and I found her in a paper bag outside a bakery."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry text is empty")
    if len(text) > 280:
        raise SystemExit(f"entry is {len(text)} chars, over the 280-char gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
