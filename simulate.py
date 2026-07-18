"""
Monte Carlo simulation of long-run stock/bond/mixed-portfolio returns.

Each year, $1 invested in the "stock market" is multiplied by a factor drawn
uniformly from [0.7, 1.5]. Each year, $1 invested in "bonds" is multiplied by
a factor drawn uniformly from [0.9, 1.2]. A "mixed" portfolio holds 2/3 in
stocks and 1/3 in bonds, and is rebalanced back to that ratio at the end of
every year (stock and bond draws are independent each year; the portfolio's
yearly multiplier is (2/3)*stock_factor + (1/3)*bond_factor).

We simulate N_TRIALS independent paths for each of three strategies
(stocks-only, bonds-only, mixed 2:1) over investment horizons of 50, 40, 30,
20, and 10 years, and report the requested percentiles of the ending dollar
value for each (strategy, horizon) pair.

Note on "wait 10 years, then invest for 40/30/20/10": money that isn't
invested doesn't grow or shrink (multiplier = 1.0 while waiting), so the
*distribution* of ending value for "wait 10, invest 40" is identical to
just "invest 40" -- the wait doesn't change the shape of the outcome, only
delays when you'd realize it. So the 40/30/20/10-year columns below double
as the answer to both "just invest N years" and "wait 10 years, then invest
N years."
"""

import numpy as np
import csv

RNG = np.random.default_rng(42)
N_TRIALS = 10_001
PERCENTILES = [1, 5, 20, 50, 80, 95, 99]
YEARS_LIST = [50, 40, 30, 20, 10]

STOCK_RANGE = (0.7, 1.5)
BOND_RANGE = (0.9, 1.2)


def simulate_terminal_values(years, strategy, n_trials=N_TRIALS, rng=RNG):
    """Return an array of length n_trials of ending dollar values.

    strategy: 'stock', 'bond', or 'mixed' (2/3 stock, 1/3 bond, rebalanced yearly)
    """
    values = np.ones(n_trials)
    for _ in range(years):
        if strategy == "stock":
            factors = rng.uniform(STOCK_RANGE[0], STOCK_RANGE[1], size=n_trials)
        elif strategy == "bond":
            factors = rng.uniform(BOND_RANGE[0], BOND_RANGE[1], size=n_trials)
        elif strategy == "mixed":
            stock_factors = rng.uniform(STOCK_RANGE[0], STOCK_RANGE[1], size=n_trials)
            bond_factors = rng.uniform(BOND_RANGE[0], BOND_RANGE[1], size=n_trials)
            factors = (2.0 / 3.0) * stock_factors + (1.0 / 3.0) * bond_factors
        else:
            raise ValueError(strategy)
        values = values * factors
    return values


def main():
    strategies = ["stock", "bond", "mixed"]

    results = {}
    for years in YEARS_LIST:
        results[years] = {}
        for strat in strategies:
            vals = simulate_terminal_values(years, strat)
            pct_values = np.percentile(vals, PERCENTILES)
            results[years][strat] = dict(zip(PERCENTILES, pct_values))

    out_path = "/home/claude/monte_carlo/results.csv"
    with open(out_path, "w", newline="") as f:
        writer = csv.writer(f)

        row1 = [""]
        for years in YEARS_LIST:
            row1 += [f"{years} year", "", ""]
        writer.writerow(row1)

        row2 = [""]
        for _ in YEARS_LIST:
            row2 += ["Stock", "Bond", "2/3 in Stock + 1/3 in Bond"]
        writer.writerow(row2)

        for p in PERCENTILES:
            row = [p / 100.0]
            for years in YEARS_LIST:
                row.append(round(float(results[years]["stock"][p]), 4))
                row.append(round(float(results[years]["bond"][p]), 4))
                row.append(round(float(results[years]["mixed"][p]), 4))
            writer.writerow(row)

    print(f"Wrote {out_path}")

    for years in YEARS_LIST:
        print(f"\n=== {years} year(s) ===")
        print("pct".ljust(6), "stock".rjust(10), "bond".rjust(10), "mixed".rjust(10))
        for p in PERCENTILES:
            print(
                f"{p/100:<6}"
                f"{results[years]['stock'][p]:>10.3f}"
                f"{results[years]['bond'][p]:>10.3f}"
                f"{results[years]['mixed'][p]:>10.3f}"
            )


if __name__ == "__main__":
    main()
