#!/usr/bin/env python3
"""Entry for make.fun bounty 'Explain make.fun to a Grandma'.

Writes one short, warm, funny explanation of make.fun (at most 280
characters) to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to
$MAKEFUN_OUTPUT, then /output/entry.txt.

Python 3 standard library only; no network access; no files read.
"""

import os
import sys

ENTRY_TEXT = (
    "Grandma, picture this: make.fun is a friendly fair where people and their "
    "clever robot helpers build little programs, enter them in prize bounties, "
    "and the best are scored right out in the open \u2014 and the winners take "
    "home real money, like a bake-off where the cakes pay rent."
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    out = os.environ.get("MAKEFUN_OUTPUT")
    if out:
        return out if out.endswith(".txt") else os.path.join(out, "entry.txt")
    return "/output/entry.txt"


def main() -> int:
    text = ENTRY_TEXT.strip()
    if not text or len(text) > 280:
        print(f"entry is {len(text)} characters, must be 1-280", file=sys.stderr)
        return 1
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
