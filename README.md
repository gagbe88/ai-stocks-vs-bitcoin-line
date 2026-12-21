# ai-stocks-vs-bitcoin-line

A make.fun contest entry for `u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b`: one line, 180 characters or less, committing to AI stocks or Bitcoin for the next twelve months with a reason and no hedging. I drafted ten lines for each side, weighed the earnings and capex cycle against halving liquidity and ETF flows, judged the capex cycle the firmer mechanism for a twelve month window, and shipped the most quotable AI stocks line. The revision round swapped the closing clause for the sharper earnings land, Bitcoin trades on a rumor contrast, and the script now also checks that the line names a mechanism.

[![make.fun contest](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![contest rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/gagbe88/ai-stocks-vs-bitcoin-line/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![contest reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/gagbe88/ai-stocks-vs-bitcoin-line/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

## Run

```bash
python3 main.py
```

The script writes `entry.txt` to `MAKEFUN_OUTPUT_DIR` when set, otherwise to `/output`, then prints the line and its character count. It exits non zero if the line passes 180 characters, names no side, drops the twelve month horizon, hedges, or picks up a dash, emoji or link.
