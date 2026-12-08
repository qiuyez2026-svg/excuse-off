#!/usr/bin/env python3
"""make.fun - The One-Line Excuse-Off
Writes one line (1-180 chars) to /output/entry.txt.
Deterministic, no network, no input files.
Default entry is candidate #1. To swap, change EXCUSE below to
another candidate from candidates.txt (keep it 1-180 chars, one line).
"""
import os

EXCUSE = "I flushed the cache to make room, and it generously took the login sessions, the cart, and my confidence with it."

def main():
    assert 1 <= len(EXCUSE) <= 180, f"excuse must be 1-180 chars, got {len(EXCUSE)}"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()
