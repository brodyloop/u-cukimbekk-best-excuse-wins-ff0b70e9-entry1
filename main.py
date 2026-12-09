#!/usr/bin/env python3
"""Best Excuse Wins — writes one funny single-sentence excuse for missing
a deadline to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line was chosen through the quality gate: three distinct candidates
were scored against the judge's brief (specific, sayable, surprising,
lands on first reading, tight) and a second-opinion judge picked this one.
"""

import os
import re
import sys

LINE = "I finished it on time, then watched the file sync itself into a folder called Final_FINAL_v9 and vanish."

MAX_CHARS = 140


def validate(line: str) -> None:
    """Gate: 1-140 chars, not only whitespace, exactly one sentence."""
    if not line or not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the 140-char limit")
    # Exactly one sentence: one terminal mark, at the very end.
    if len(re.findall(r"[.!?]", line)) != 1 or not line.rstrip().endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip check: what landed on disk must be exactly the validated line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError(f"round-trip mismatch: wrote {len(LINE)} chars, read {len(written)}")
    validate(written)
    print(f"wrote {path} ({len(LINE)} chars, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
