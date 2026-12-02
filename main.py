#!/usr/bin/env python3
"""Write the competition artifact: one museum wall card, year 3026.

Reads the placard text from entry.txt (same directory as this script) and
writes it to $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt by default.
Byte-identical on every run.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


GATE_MAX_CHARS = 280


def placard() -> str:
    """The wall card text, stripped of surrounding whitespace."""
    with open(SOURCE, encoding="utf-8") as handle:
        return handle.read().strip()


def main() -> int:
    text = placard()
    # The gate wants UTF-8 text of 1..280 characters that is not only whitespace.
    if not text or len(text) > GATE_MAX_CHARS:
        print("placard fails the gate: %d characters" % len(text), file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")

    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
