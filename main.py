#!/usr/bin/env python3
"""Entry for make.fun: "The Easiest Bounty in the World".

Writes exactly one word to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt). Stdlib only, no network,
fully deterministic.

The word: defenestration — the act of throwing someone or
something out of a window. One word, and it lands in a single
breath: funny, strange, vivid and a little violent, with a
whole scene packed inside it. It needs no explanation to hit,
and it is not the first word anyone reaches for — it is the
kind of word you remember the moment you hear it.
"""

import os
import sys

WORD = "defenestration"


def main() -> int:
    if not (1 <= len(WORD) <= 280):
        print(f"word length {len(WORD)} out of range 1-280", file=sys.stderr)
        return 1
    if len(WORD.split()) != 1:
        print("entry must be exactly one word", file=sys.stderr)
        return 1
    if WORD != WORD.strip() or not WORD.isalpha():
        print("entry must be a single plain word", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the word, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Read back and verify: the file must hold exactly the word.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != WORD:
        print("entry.txt does not match the word after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
