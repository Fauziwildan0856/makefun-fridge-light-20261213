#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Fridge Light Saw Everything at 3 A.M.

Writes one line spoken by the fridge light to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output), then reads it
back and verifies the gate: UTF-8, 1-160 characters, one line.
"""

import os
import sys

ENTRY = (
    "Night 14, 3 a.m.: I lit you eating Dad's taped meatloaf, "
    "whispering 'just evening the edges.' Blame Biscuit at "
    "breakfast and I testify \u2014 cats have no thumbs."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()

    if written != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 160:
        print(f"length {len(written)} outside 1-160", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("entry must be one line", file=sys.stderr)
        return 1

    print(written)
    print(f"{len(written)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
