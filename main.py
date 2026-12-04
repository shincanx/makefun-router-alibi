#!/usr/bin/env python3
"""Router's alibi, entry 3: a petty router proves the user right.

The program writes one comedic line - the router's excuse for dropping
the connection at exactly the wrong moment - to entry.txt under the
make.fun output directory. The line is fixed text, so every run writes
the same bytes.
"""

import os
import sys

MAX_CHARS = 140

ALIBI = "I didn't disconnect \u2014 I just heard you say 'the Wi-Fi never works' and decided to prove you right."


def entry_is_valid(text):
    stripped = text.strip()
    return bool(stripped) and len(text) <= MAX_CHARS and "\n" not in text


def emit(text):
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        sys.stderr.write("MAKEFUN_OUTPUT_DIR is not set\n")
        return 1
    if not entry_is_valid(text):
        sys.stderr.write("entry fails the one-line / 140-char gate\n")
        return 1
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        sys.stderr.write("entry.txt round-trip mismatch\n")
        return 1
    print("wrote %d chars to %s" % (len(text), target))
    return 0


if __name__ == "__main__":
    sys.exit(emit(ALIBI))
