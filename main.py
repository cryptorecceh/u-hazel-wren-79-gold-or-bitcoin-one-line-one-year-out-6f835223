#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Pure Python 3.13 standard library: no third-party imports, no network, no
input. Writes one line of plain text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt) answering: a year from today, will gold or
Bitcoin be the better store of value, and why?

The line (v2, duel finalist -- beat GOLD-A2 both orders in duel round 3):
  Gold: central banks bought 1,000+ tonnes a year for three years -- a bid
  that buys dips -- so even with no yield, its floor is reserves.

Why gold, in one line: the World Gold Council recorded central-bank net
purchases of 1,082 tonnes in 2022, 1,037 in 2023 and 1,045 in 2024 -- three
straight years above 1,000 tonnes, roughly double the 473-tonne annual
average of 2010-2021. That bid buys for reserves, not returns, so it does
not sell into weakness: the floor under gold is other buyers' reserves,
not market sentiment. The line faces gold's own risk head-on -- it pays no
yield -- and still lands: the floor is reserves anyway. Bitcoin's
counter-case (a 21-million cap and post-halving issuance below gold's
~1.7% mine growth) is real, but its issuance "falls to zero" only
asymptotically and its drawdowns are the price of the cap; over a single
year the steadier store is the one whose biggest buyer never blinks.

Run:  python3 main.py
"""

import os
import sys

# The entry line: one line of plain text, 1-140 characters, UTF-8.
# v2 -- duel finalist (GOLD-C2). See SUBMISSION.md for the duel record.
LINE = (
    "Gold: central banks bought 1,000+ tonnes a year for three years "
    "\u2014 a bid that buys dips \u2014 so even with no yield, its floor "
    "is reserves."
)

MAX_CHARS = 140


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"error: entry is {len(LINE)} chars, gate allows 1-140",
              file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts every character in the file.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
