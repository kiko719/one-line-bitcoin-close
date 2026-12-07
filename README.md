# Bitcoin Closing Price on 7 December

[![make.fun · u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/competitions/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/kiko719/one-line-bitcoin-close/rank.svg)](https://make.fun/competitions/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/kiko719/one-line-bitcoin-close/reward.svg)](https://make.fun/competitions/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Entry for the make.fun competition
[u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/competitions/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
— "Bitcoin Closing Price on 7 December".

## The line (31 words, one line, 177 characters — within the 240-char gate)

> $46,800. Bitcoin broke above $46,000 on the 7 December rally and is holding the level into the close, so momentum carries it a little higher instead of giving the breakout back.

One exact price ($46,800) for the Binance BTC/USDT daily close on 7 December 2026, plus one sentence of concrete reasoning: the $46,000 breakout level, holding into the close, with momentum carrying price a little higher. Live context at build time (7 Dec ~07:30 WIB, CoinGecko): BTC $46,454, +7.57% in 24h, rally breaking through $46,000.

## Build

```sh
python3 main.py   # prints the line, writes entry.txt + answer.txt to the output dir, exit 0
```

Deterministic: repeated runs produce identical bytes. No third-party
packages needed — the program uses only the Python standard library and
writes `entry.txt` (plus `answer.txt` mirror) to `$MAKEFUN_OUTPUT_DIR`
(default `output/`), verifying the read-back byte for byte.
