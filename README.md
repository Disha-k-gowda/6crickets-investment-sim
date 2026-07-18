# 6crickets-investment-sim
# Monte Carlo: Stocks vs. Bonds vs. Mixed Portfolio

A Monte Carlo simulation comparing long-run outcomes of investing $1 in:

- **Stock**: each year multiplied by a factor drawn uniformly from `[0.7, 1.5]`
- **Bond**: each year multiplied by a factor drawn uniformly from `[0.9, 1.2]`
- **Mixed (2/3 stock, 1/3 bond)**: rebalanced back to that ratio every year
  (stock and bond draws are independent each year; the portfolio's yearly
  multiplier is `(2/3)*stock_factor + (1/3)*bond_factor`)

For each strategy we run **10,001 independent trials** per horizon and
report the 1st/5th/20th/50th/80th/95th/99th percentiles of the ending
dollar value, for horizons of 50, 40, 30, 20, and 10 years.

**On "wait 10 years, then invest":** money sitting uninvested doesn't grow
or shrink (multiplier = 1.0), so the distribution of outcomes for "wait 10,
invest 40" is identical to plain "invest 40 years." The 40/30/20/10-year
columns in `results.csv` answer both versions of the question.

## Files

- `simulate.py` — the simulation (Python + NumPy)
- `results.csv` — output, laid out to match the assignment's sheet template
  (percentile rows down the side, horizon/strategy grouped across the top)

## Running it

```bash
pip install numpy
python3 simulate.py
```

Fixed random seed (42) for reproducibility.

## Results (10,001 trials per cell)

| Horizon | Pctl | Stock | Bond | Mixed (2/3 stock, 1/3 bond) |
|---|---|---|---|---|
| 50yr | P1 | 0.99 | 2.57 | 2.74 |
| 50yr | P50 | 36.74 | 9.71 | 32.72 |
| 50yr | P99 | 1246.53 | 37.95 | 359.64 |
| 10yr | P1 | 0.41 | 0.87 | 0.66 |
| 10yr | P50 | 2.10 | 1.58 | 2.02 |
| 10yr | P99 | 9.42 | 2.86 | 5.82 |

(full table in `results.csv`)

## Takeaways

Stock has the highest median at every horizon but the widest spread by far.
At 50 years, the stock P1 (~$0.99) is worse than bond's P1 (~$2.57); at 10
years, stock's P1 (~$0.41) is worse than bond's P1 (~$0.87). Bond is tight
and predictable but caps out low. The 2/3 stock, 1/3 bond mix, rebalanced
yearly, sits close to stock's median while cutting the downside tail
meaningfully at every horizon. Horizon length matters as much as
allocation: going from 50 to 10 years shrinks the stock median from ~$37
to ~$2.10.
