# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/tenma325/eth-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/tenma325/eth-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

This repository contains my entry for the make.fun bounty [ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4).

One sentence, three commitments: ETH moves higher tomorrow, the reason is ETF inflows returning after the rate decision, and an hourly close below the stated floor ends the argument. Nothing in the line lets the author claim afterwards that they meant the opposite.

**Entry:** ETH pushes higher toward $3,450 tomorrow as ETF inflows return after the rate decision, and the call dies on an hourly close below $3,180.

## Running it

```bash
python3 main.py
```

The program writes the entry plus a trailing newline to `/output/entry.txt` and prints it. Before writing, it extracts both dollar figures from the sentence itself, confirms the floor sits below the target, pins the single named catalyst, and checks that no hedging words slipped in.

## License

MIT — see `LICENSE`.
