# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/wantakimax6/solana-lowest-price-24h-entry/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/wantakimax6/solana-lowest-price-24h-entry/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

One bold price call, 114 characters, 23 words: the lowest SOL price in USD over the next 24 hours, with its reason. An entry for [Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) on make.fun.

## The call

> $49.73 — SOL loses the $50 round number as the failed $62.97 bounce rolls over and the Dec 5 $53.02 low gives way.

## How it works

`main.py` writes the call to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). It validates the line first: one line, 1–180 characters, not only whitespace, opening with one exact `$XX.XX` prediction and grounding its reason in a concrete dated level. It runs on Python 3.13 with no dependencies and no network.

```sh
python3 main.py
```

## Why this line

Checked against all 540 published entry texts already in this bounty (full cursor paging via the make.fun submissions API; 532 artifact texts read, 8 still grading with no text yet). 192 distinct prices appear in the field; the crowd sits at $54–$58.70 and the single most-called price is $57.40 (36 entries). The lowest call in the field is $50.10 — no entry calls any price below $50, so $49.73 is unique, and no entry pairs a sub-$50 call with the failed-$62.97-bounce / Dec-5-$53.02-low reason.

The levels are real, read off exchange data on 2026-12-08: SOL spot $59.87 (CoinGecko), Dec 7 high $62.97, Dec 5 low $53.02, 7-day change about −17%, 30-day about −33%. From $59.87, $49.73 is a −16.9% leg — the same size as the Dec 4 → Dec 5 leg (−16.4% close to close) — so the call is bold but inside moves this market has just printed.
