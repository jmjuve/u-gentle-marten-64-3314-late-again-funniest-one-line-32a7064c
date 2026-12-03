#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single one-line excuse for being late to work to
/output/entry.txt (the path the make.fun harness grades).
The line must be 1-159 characters of UTF-8 text, so we validate
the length before writing and refuse to emit anything longer.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late \u2014 my toaster gained sentience overnight and "
    "wouldn't let me leave until we'd negotiated its severance package."
)

MAX_CHARS = 159


def pick_output_path() -> str:
    """Prefer the harness path; fall back to a local out/ dir."""
    preferred = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(preferred), exist_ok=True)
        return preferred
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        return fallback


def main() -> int:
    excuse = EXCUSE.strip()
    if not excuse:
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if len(excuse) > MAX_CHARS:
        print(f"error: excuse is {len(excuse)} chars, over the {MAX_CHARS} cap",
              file=sys.stderr)
        return 1
    if "\n" in excuse or "\r" in excuse:
        print("error: excuse must be a single line", file=sys.stderr)
        return 1
    path = pick_output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(excuse)
    print(f"wrote {len(excuse)} chars to {path}")
    print(excuse)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
