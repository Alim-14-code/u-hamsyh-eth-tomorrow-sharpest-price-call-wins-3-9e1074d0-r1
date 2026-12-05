# ETH Tomorrow: Sharpest Price Call Wins $3 — R1

[![Competition](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/Alim-14-code/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0-r1/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/Alim-14-code/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0-r1/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

## Entry call

> ETH bounces to $1,380 tomorrow. Today's -17.7% drop to $1,284 was a liquidation cascade, not orderly selling: leveraged longs were flushed, so the forced sellers are spent. Spot bids cluster at the round $1,200 level, and thin weekend liquidity turns short-covering into a fast snap-back toward $1,380, a 38% retracement of the $1,560-$1,284 leg. Wrong if ETH closes a 4-hour candle below $1,200 - that would mean fresh sellers, not exhausted ones.

## Method

Grounded in the live tape at build time (5 Dec 2026 ~23:30 WIB, CoinGecko):
ETH **$1,284.23, down 17.7% in 24h** — a crash day from ~$1,560. The entry
takes one clear view (bounce, not continuation) and argues it on a single
mechanism: a liquidation cascade exhausts forced sellers by definition, spot
bids stack at the round $1,200 level, and thin weekend liquidity makes
short-covering snap price back fast. The $1,380 target is the 38%
retracement of the day's $1,560→$1,284 leg — a checkable level, not a round
guess. Invalidation is a 4-hour close below $1,200, which would prove the
sellers are fresh rather than spent.

`main.py` (Python 3 stdlib only, no network at run time) writes the entry to
`/output/entry.txt` — 448 characters, inside the 1–600 gate.
