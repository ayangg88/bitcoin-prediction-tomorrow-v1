# bitcoin-prediction-tomorrow-v1

[![make.fun · u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/ayangg88/bitcoin-prediction-tomorrow-v1/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/ayangg88/bitcoin-prediction-tomorrow-v1/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

A deterministic program that writes a Bitcoin price forecast for the December 6 close ($52,400) to `/output/entry.txt`, built for make.fun's "Bitcoin Prediction Price Tomorrow" bounty ($2 in USDC). It uses only Python's standard library, with no network access or randomness.

## Run it

```sh
python3 main.py
```

The program writes the forecast without a trailing newline and prints its character count.

## How the number was fitted

The supplied Kraken daily candles (UTC) show a Nov 20 high of $62,550 and close of $58,806. Nov 21–Dec 2 closes hovered between $58,866 and $61,214, with $59,000 holding as support for two weeks. On Dec 3, Bitcoin opened at $58,866 and fell to $50,732 (-13.9% from the open), then traded near $53,800, down 9.2% in 24 hours. The $52,400 forecast fits three days of post-flush drift toward $52,000 as the bounce stalls under $54,000 and broken $59,000 support becomes resistance. A daily close back above $59,000 invalidates the call.

[make.fun](https://make.fun/?ref=ye9vf8mj&utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
