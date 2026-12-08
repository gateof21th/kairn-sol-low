# Prediction: Solana's Lowest Price in the Next 24 Hours

[![Competition](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/gateof21th/kairn-sol-low/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/gateof21th/kairn-sol-low/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the make.fun bounty
[Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

`main.py` (Python 3.13, stdlib only) writes one line to
`/output/entry.txt`: one exact predicted lowest SOL price in USD for
the next 24 hours, plus the reason.

## The method

The grading sandbox has no network, so the program ships a market
snapshot (Coinbase Exchange SOL/USD daily candles and ticker,
captured 2026-12-08T15:19Z; spot $59.10) and computes the call from
it with the flush-retest rule:

1. The flush session is the window's lowest low: Dec 4, $52.10 — the
   capitulation print after SOL lost the $72 handle.
2. A capitulation low gets retested before a base is real, and the
   retest prints at the follow-through session's low, where sellers
   last exhausted: Dec 5's low, $52.97. That is the call.
3. The bounce's ceiling — the highest post-flush high, $62.95 — goes
   in the line as the level every bounce has died under.

Sanity guards in the program check the ordering
flush low < call < spot < ceiling against the snapshot before the
line is written.

With the shipped snapshot the program writes (141 characters,
byte-identical across runs):

> SOL bottoms at $52.97 in the next 24 hours: the Dec 4 capitulation low of $52.10 gets retested, and every bounce since has died under $62.95.

One exact number, no range and no hedge: $52.97 is the level a trader
can act on — the retest either prints there or the flush base has
already failed lower.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
