#!/usr/bin/env python3
"""Write the one-line answer for make.fun bounty
u-coral-stork-91-apakah-semua-air-sama-09b3382a to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, stdlib only, no network. The line is 134 characters
(136 bytes) — inside the 1–140 gate, and short enough to win the
byte tie-break against longer rivals.
"""
import os

LINE = "Tidak — air di gelasmu sudah diminum dinosaurus, dikencingi ikan, lalu jadi air matamu; molekulnya itu-itu juga, yang beda gilirannya."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert LINE.count("\n") == 0, "entry must be a single line"

if __name__ == "__main__":
    main()
