#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — entry program.

Writes the review to /output/entry.txt.
Gate: /output/entry.txt must be UTF-8 text of 1 to 130 characters,
not only white space.
"""

import os

ENTRY = "One star. He waves at a screen and calls it work. I sat on the keyboard mid-call. His boss saw my butt. Five stars for that."

def main() -> None:
    assert 1 <= len(ENTRY) <= 130, f"entry is {len(ENTRY)} chars, must be 1-130"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
