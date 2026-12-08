#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes one short English Bitcoin outlook to /output/entry.txt.
No network, no git history, no files outside this repository are read.
"""

import os
import sys

ENTRY = (
    "Bitcoin trades near $47,000 today, rebounding from a $40,875 low on "
    "6 December \u2014 its weakest since January 2024 \u2014 after losing "
    "roughly 20% in four days. Down about 46% on the year; the market is in "
    "extreme fear, not euphoria.\n"
    "\n"
    "Three drivers decide the next 17 days. First, spot ETF flows: "
    "redemptions drove the slide, and sustained inflows are the clearest sign "
    "forced selling is done. Second, the $50,000 level: a daily close above "
    "flips momentum; losing $45,000 reopens the December lows. Third, "
    "year-end liquidity: thin holiday books amplify every move \u2014 a quiet "
    "Fed week helps bulls, a hawkish surprise hits twice as hard.\n"
    "\n"
    "Christmas Day call: $44,000\u2013$52,000, central $48,000, confidence 55%. "
    "Base case: a choppy hold \u2014 the crash flushed leverage, but buyers "
    "are not back in size yet."
)

MIN_CHARS = 1
MAX_CHARS = 800


def main() -> int:
    os.umask(0o022)
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
