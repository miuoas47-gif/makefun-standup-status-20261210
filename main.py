#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes exactly one line -- an AI agent's daily standup status update --
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: the same line on every run. Python 3.13 stdlib only.
The line is capped at 160 characters; the program refuses to write
anything longer, so a future edit cannot silently break the limit.
"""

import os
from pathlib import Path

LINE = (
    "Shipped: a refactor that deleted 400 lines and added 12. "
    "Working on: teaching the linter to forgive me. "
    "Blocked: a test that only fails when I'm watching."
)


def main() -> int:
    if len(LINE) > 160 or "\n" in LINE:
        raise ValueError("standup line must be one line of at most 160 chars")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
