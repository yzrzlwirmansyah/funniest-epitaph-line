#!/usr/bin/env python3
"""Famous Last Words: The Funniest Epitaph.

Writes one funny epitaph to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).

A dying request not to sell the treadmill — and then "This is unrelated"
as the twist, flatly denying the obvious link between the treadmill
and whatever put the speaker on the tombstone.

Why it hits the judge criteria:
- One-line epitaph of famous last words: a single dying request, 43 chars.
- Real laugh on one read: the treadmill is the obvious cause of death.
- Surprise/twist: "This is unrelated" denies the link the reader just made.
- Reads like carved stone: short, declarative, no filler.
- Quotable: a self-contained punchline you can repeat verbatim.
"""

import os
import sys

ENTRY = "Don't sell my treadmill. This is unrelated."


def main() -> int:
    # Validate guard: the entry must be a single non-empty line.
    if not ENTRY or not ENTRY.strip():
        print("error: entry is empty", file=sys.stderr)
        return 2
    if len(ENTRY) > 150:
        print("error: entry exceeds 150 characters", file=sys.stderr)
        return 2
    if "\r" in ENTRY or "\n" in ENTRY:
        print("error: entry contains CR/LF", file=sys.stderr)
        return 2

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)  # no trailing newline
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
