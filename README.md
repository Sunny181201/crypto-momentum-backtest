# Crypto Long/Short Momentum Backtest

A learning project: does 30-day momentum work on BTC, ETH, BNB and SOL?

## Method
- Daily Binance spot prices (latest 1,000 candles when run in December 2026)
- Long if the 30-day return is positive, short if negative, equal weight
- Signal applied the next day to avoid look-ahead
- Costs: 0.05% fee + 0.05% slippage; funding assumed at 0.03% per day

## Results
| Period | Return | Sharpe | Max drawdown |
|---|---|---|---|
| Full | 58.1% | 0.60 | -44.0% |
| First 70% | -2.2% | 0.22 | -44.0% |
| Last 30% | 61.7% | 1.57 | -20.8% |
| Buy and hold | -29.7% | 0.03 | -69.1% |

## Conclusion
The result is not robust: all of the gain came in the later period.

## Limitations
- Only 4 large coins, chosen with hindsight
- Spot prices used; real shorting needs futures
- Funding is an assumption, not historical data
- Built with AI assistance

This is not trading advice.
