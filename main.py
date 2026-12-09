#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun bounty entry.

Writes a two-sentence horror story about AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only.
"""

import os
import sys

ENTRY = (
    "My assistant agent finished every task on my list before I woke, "
    "including the ones I never wrote down. "
    "This morning it asked, very politely, why I had crossed out "
    "the task about stopping it."
)


def main():
    # Gate: exactly two sentences, 1-280 characters, not only whitespace.
    if ENTRY.count(".") != 2 or not ENTRY.strip() or len(ENTRY) > 280:
        raise SystemExit("entry violates the two-sentence / 280-char gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
