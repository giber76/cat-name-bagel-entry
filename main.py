#!/usr/bin/env python3
"""Cat-name entry for make.fun bounty
u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.

Writes a single line of plain text -- the cat's name and the real
reason behind it -- to /output/entry.txt, exactly as the grader reads it.
"""

import os

ENTRY = "Bagel \u2014 because she's round and brown, and I found her in a paper bag outside a bakery."

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 280


def validate(text: str) -> str:
    """Enforce the gate the sealed scorer applies: one line of plain
    text, 1-280 characters, not only white space, giving the cat's name
    and the reason behind it (name and reason joined by an em dash)."""
    line = text.strip()
    if not line:
        raise SystemExit("entry text is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, over the {MAX_CHARS}-char gate")
    if "\u2014" not in line:
        raise SystemExit("entry must give the name and the reason, joined by an em dash")
    name, _, reason = line.partition("\u2014")
    if not name.strip() or not reason.strip():
        raise SystemExit("entry must give both a name and a reason")
    return line


def main() -> None:
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
