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


def fetch_entry_line() -> str:
    """Work out which copy of the entry line to use, then sanity-check it.

    A file living next to this script takes priority whenever it can
    actually be opened; the ENTRY value baked into the code is only a
    spare for runs where that file did not come along. Whichever copy
    wins, it still has to hold real text and stay inside the scorer's
    length cap.
    """
    candidate = Path(__file__).resolve().parent.joinpath("entry.txt")
    if candidate.is_file():
        try:
            picked = candidate.read_text(encoding="utf-8").strip()
        except OSError:
            picked = ENTRY.strip()
    else:
        picked = ENTRY.strip()
    if len(picked) == 0:
        raise SystemExit("no entry text found")
    if len(picked) > MAX_CHARS:
        raise SystemExit(
            f"entry runs to {len(picked)} chars, past the {MAX_CHARS} cap"
        )
    return picked


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    text = fetch_entry_line()
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
