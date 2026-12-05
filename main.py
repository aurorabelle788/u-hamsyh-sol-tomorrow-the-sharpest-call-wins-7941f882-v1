#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes the one SOL price call for tomorrow to /output/entry.txt
(MAKEFUN_OUTPUT_DIR stands in for /output outside the grader's sandbox).

The call, written 2026-12-05 ~03:30 UTC when SOL traded near $56 after a
-19% flush: SOL closes tomorrow at $60. The Dec 4 capitulation wick to $52
flushed leveraged longs, the bounce is holding above $56 on $8.9B of 24h
volume, and short-covering carries it back to the $60 round number. The
call is wrong on a close below $52, the Dec 4 low, which would mean the
flush resumes instead of reversing.

Stdlib only; deterministic: the same bytes every run.
"""

import os

ENTRY = (
    "SOL closes tomorrow at $60: the $52 capitulation wick flushed "
    "leveraged longs and the bounce is holding above $56 on $8.9B volume, "
    "so short-covering carries it to the $60 round number. Wrong on a "
    "close below $52, the Dec 4 low, which means the flush resumes."
)


def main() -> None:
    # Fail loudly instead of silently emitting an entry the gate refuses.
    if not 1 <= len(ENTRY) <= 300 or not ENTRY.strip():
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate needs 1-300")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"entry.txt written to {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
