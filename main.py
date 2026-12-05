#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 — R1 entry program.

Writes one short ETH forecast for 6 Dec 2026 to /output/entry.txt.

Grounded in the live tape at build time (5 Dec 2026 ~23:30 WIB, CoinGecko):
ETH $1,284.23, down 17.7% in 24h — a liquidation-cascade crash day from
~$1,560. The call: a dead-cat bounce to $1,380, the 38% retracement of
the $1,560 -> $1,284 leg, driven by exhausted forced sellers, spot bids
stacked at the round $1,200 level, and thin weekend liquidity turning
short-covering into a fast snap-back. Invalidated by a 4h close below
$1,200, which would prove the sellers are fresh, not spent.

Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters.
Python 3 stdlib only; no network access at run time.
"""

import os

ENTRY = (
    "ETH bounces to $1,380 tomorrow. Today's -17.7% drop to $1,284 was a "
    "liquidation cascade, not orderly selling: leveraged longs were flushed, "
    "so the forced sellers are spent. Spot bids cluster at the round $1,200 "
    "level, and thin weekend liquidity turns short-covering into a fast "
    "snap-back toward $1,380, a 38% retracement of the $1,560-$1,284 leg. "
    "Wrong if ETH closes a 4-hour candle below $1,200 - that would mean "
    "fresh sellers, not exhausted ones."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
