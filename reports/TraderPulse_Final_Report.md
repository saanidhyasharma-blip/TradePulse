# TraderPulse Final Report

## Project Objective

TraderPulse explores the relationship between Bitcoin market sentiment and Hyperliquid trader performance. The analysis merges historical trader executions with the Bitcoin Fear and Greed Index to compare profitability, win rate, leverage, trade direction, and trading activity across sentiment phases.

## Executive Summary

- Best average PnL sentiment phase: **Unknown**
- Weakest average PnL sentiment phase: **Unknown**
- The strategy focus is to identify when sentiment conditions are associated with stronger or weaker trader outcomes.

## Charts Generated

Charts are saved in `reports/charts/`.

## Performance By Sentiment

| sentiment | trades | total_pnl | average_pnl | median_pnl | win_rate_pct |
| --- | --- | --- | --- | --- | --- |
| Unknown | 211224 | 10296958.9434 | 48.749 | 0.0 | 41.1265 |

## Trade Side Performance By Sentiment

| sentiment | side | trades | total_pnl | average_pnl | win_rate_pct |
| --- | --- | --- | --- | --- | --- |
| Unknown | Sell | 108528 | 6589147.6382 | 60.7138 | 54.1243 |
| Unknown | Buy | 102696 | 3707811.3052 | 36.1047 | 27.3906 |

## Top Accounts

| account | trades | total_pnl | average_pnl | win_rate_pct |
| --- | --- | --- | --- | --- |
| 0xb1231a4a2dd02f2276fa3c5e2a2f3436e6bfed23 | 14733 | 2143382.5977 | 145.4817 | 33.7134 |
| 0x083384f897ee0f19899168e3b1bec365f52a9012 | 3818 | 1600229.82 | 419.1278 | 35.9612 |
| 0xbaaaf6571ab7d571043ff1e313a9609a10637864 | 21192 | 940163.8062 | 44.3641 | 46.7582 |
| 0x513b8629fe877bb581bf244e326a047b249c4ff1 | 12236 | 840422.5552 | 68.6844 | 40.1193 |
| 0xbee1707d6b44d4d52bfe19e41f8a828645437aab | 40184 | 836080.5531 | 20.8063 | 42.823 |
| 0x4acb90e786d897ecffb614dc822eb231b4ffb9f4 | 4356 | 677747.0506 | 155.5893 | 48.6226 |
| 0x72743ae2822edd658c0c50608fd7c5c501b2afbd | 1590 | 429355.5659 | 270.0349 | 34.5912 |
| 0x430f09841d65beb3f27765503d0f850b8bce7713 | 1237 | 416541.8723 | 336.7355 | 48.4236 |
| 0x72c6a4624e1dffa724e6d00d64ceae698af892a0 | 1430 | 403011.5042 | 281.8262 | 30.6294 |
| 0x75f7eeb85dc639d5e99c78f95393aa9a5f1170d4 | 9893 | 379095.4067 | 38.3196 | 81.0876 |

## Symbol Performance

| symbol | trades | total_pnl | average_pnl | win_rate_pct |
| --- | --- | --- | --- | --- |
| @107 | 29992 | 2783912.919 | 92.8218 | 46.7591 |
| HYPE | 68005 | 1948484.5998 | 28.6521 | 41.4999 |
| SOL | 10691 | 1639555.9275 | 153.3585 | 39.4631 |
| ETH | 11158 | 1319978.8389 | 118.2989 | 35.9921 |
| BTC | 26064 | 868044.7326 | 33.3044 | 35.0829 |
| MELANIA | 4428 | 390351.0699 | 88.1552 | 44.3993 |
| ENA | 990 | 217329.5036 | 219.5248 | 31.3131 |
| SUI | 1979 | 199268.8349 | 100.6917 | 42.3951 |
| ZRO | 1239 | 183777.7837 | 148.3275 | 36.7232 |
| DOGE | 826 | 147543.1565 | 178.6237 | 48.6683 |

## Strategy Recommendations

1. Compare average PnL and win rate before increasing position size in a sentiment phase.
2. Treat Extreme Greed as a possible risk-expansion phase and check leverage behavior carefully.
3. During Fear or Extreme Fear, compare long and short trade performance before assuming one direction is safer.
4. Study the top accounts that remain profitable across sentiment phases; consistent performance may indicate stronger risk management.
5. Use sentiment as a context feature, not a standalone buy or sell signal.

## Conclusion

Market sentiment provides useful context for interpreting trader behavior. By combining sentiment labels with trade-level profitability, TraderPulse helps identify conditions where traders become more profitable, more aggressive, or more exposed to downside risk.
