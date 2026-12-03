#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single line -- the funniest excuse for being late to work --
to entry.txt in the output directory.

The output directory honours the MAKEFUN_OUTPUT_DIR environment variable
when set (the harness points it at /output); otherwise it defaults to
./out relative to the current working directory.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my robot vacuum escaped overnight and I spent "
    "the morning negotiating its return from the neighbours' garden."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
