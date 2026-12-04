#!/usr/bin/env python3
"""make.fun bounty entry: Turn $25 Into More in 7 Days: One Line.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network calls, deterministic output.
"""
import os
from pathlib import Path

ENTRY = "Use $25 to buy 50 cold-water bottles at $0.50 each, sell them for $2 each at busy construction sites, reinvest the profits and repeat daily \u2014 $200 net by day 7; if a site is slow, move to the next one."

# The sealed scorer requires /output/entry.txt to be 1-240 characters.
MAX_CHARS = 240


def load_entry() -> str:
    """Return the entry line, preferring entry.txt next to this file.

    entry.txt is the single source of truth; the ENTRY constant is only
    a fallback when the file cannot be read (e.g. packaged runs).
    """
    entry_file = Path(__file__).resolve().parent / "entry.txt"
    try:
        text = entry_file.read_text(encoding="utf-8").strip()
    except OSError:
        text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    return text


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    text = load_entry()
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
