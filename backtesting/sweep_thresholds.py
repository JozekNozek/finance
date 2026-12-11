# sweep_thresholds.py
# Chan's "sensitivity analysis" (Quantitative Trading, page 60) for Example 3.6:
# runs the GLD/GDX backtest for many entry/exit thresholds and prints the
# training-set and test-set Sharpe ratios side by side.
#
# Keep this file in the same folder as backtest_pair_trading.py. It uses that script's
# data loading and backtest(), with the same defaults (tickers, dates, TRAIN_DAYS, COST_PER_DOLLAR).
# Run:  python sweep_thresholds.py                                    (defaults = the original grid)
#       python sweep_thresholds.py --entries 1 1.5 2 --exits 0 0.5 --cost 0.0005
#       python sweep_thresholds.py -h                                 (every option)

import argparse                                                # command-line parameters
import itertools                                               # every combination of two lists

import numpy as np                                             # used to silence warnings when a setting never trades
import pandas as pd                                            # tables

import backtest_pair_trading as ce                             # the main script: its settings, data loading and backtest()

ENTRIES = [1.0, 1.5, 2.0, 2.5, 3.0]                            # entry thresholds to try, in z units
EXITS = [0.0, 0.5, 1.0]                                        # exit thresholds to try, in z units


def parse_args():                                              # read parameters from the command line
    p = argparse.ArgumentParser(description="Entry/exit threshold sweep for Chan's GLD/GDX pair trading backtest.")  # help text
    p.add_argument("--entries", type=float, nargs="+", default=ENTRIES, help="entry thresholds to try, in z units (default: 1 1.5 2 2.5 3)")  # entry grid
    p.add_argument("--exits", type=float, nargs="+", default=EXITS, help="exit thresholds to try, in z units (default: 0 0.5 1)")  # exit grid
    p.add_argument("--ticker-a", default=ce.TICKER_A, help=f"first leg (default: {ce.TICKER_A})")  # leg a
    p.add_argument("--ticker-b", default=ce.TICKER_B, help=f"second leg, the hedge (default: {ce.TICKER_B})")  # leg b
    p.add_argument("--start", default=ce.START, help=f"first date of price data (default: {ce.START})")  # data start
    p.add_argument("--end", default=ce.END, help=f"end date of price data, exclusive (default: {ce.END})")  # data end
    p.add_argument("--train-days", type=int, default=ce.TRAIN_DAYS, help=f"trading days in the training set (default: {ce.TRAIN_DAYS})")  # split
    p.add_argument("--cost", type=float, default=ce.COST_PER_DOLLAR, help=f"one-way cost per $ traded (default: {ce.COST_PER_DOLLAR})")  # costs
    args = p.parse_args()                                      # parse sys.argv
    args.ticker_a, args.ticker_b = args.ticker_a.upper(), args.ticker_b.upper()  # Yahoo symbols are uppercase
    if args.ticker_a == args.ticker_b:                         # a pair needs two different assets
        p.error("--ticker-a and --ticker-b must differ")       # exit with message
    if min(args.entries + args.exits) < 0:                     # thresholds are distances from the mean
        p.error("--entries and --exits must be >= 0")          # exit with message
    if not any(x < e for e in args.entries for x in args.exits):  # every pair would be skipped
        p.error("need at least one exit below an entry")       # exit with message
    if args.train_days < 2:                                    # std of 1 value is undefined
        p.error("--train-days must be at least 2")             # exit with message
    if args.cost < 0:                                          # a negative cost would be a rebate
        p.error("--cost must be >= 0")                         # exit with message
    return args                                                # parsed parameters


def main():                                                    # run the sweep
    args = parse_args()                                        # parameters (defaults = the original grid and settings)
    prices = ce.load_prices(args.ticker_a, args.ticker_b, args.start, args.end)  # same data the main script uses
    if len(prices) <= args.train_days + 1:                     # need a training set and at least 2 test days
        raise SystemExit(f"Only {len(prices)} days of data; need more than {args.train_days + 1}.")  # stop with a clear message
    rows = []                                                  # one result per combination
    with np.errstate(divide="ignore", invalid="ignore"):       # a setting with no trades gives Sharpe = nan, quietly
        for entry_z, exit_z in itertools.product(sorted(set(args.entries)), sorted(set(args.exits))):  # every (entry, exit) pair
            if exit_z >= entry_z:                              # exit must be below entry (the main script's rule too)
                continue                                       # so skip that combination
            res = ce.backtest(prices, entry_z, exit_z, args.train_days, args.cost)  # run the strategy with these thresholds
            rows.append({"entry": entry_z,                     # entry threshold
                         "exit": exit_z,                       # exit threshold
                         "trades": res["trades"],              # days on which the position changed
                         "sharpe_train": res["sharpe_train"],  # Sharpe ratio on the training set
                         "sharpe_test": res["sharpe_test"]})   # Sharpe ratio on the test set

    table = pd.DataFrame(rows)                                 # list of results -> table
    pd.set_option("display.precision", 2)                      # print numbers with 2 decimals
    print("\nAll combinations:")                               # heading
    print(table.to_string(index=False))                        # the full table, without row numbers
    print("\nTraining-set Sharpe (rows = entry, columns = exit):")  # heading
    print(table.pivot(index="entry", columns="exit", values="sharpe_train"))  # grid of training-set Sharpe ratios
    print("\nTest-set Sharpe (rows = entry, columns = exit):")  # heading
    print(table.pivot(index="entry", columns="exit", values="sharpe_test"))   # grid of test-set Sharpe ratios
    if table["sharpe_train"].notna().any():                    # at least one setting traded
        best = table.loc[table["sharpe_train"].idxmax()]       # best combination judged on the TRAINING set only
        print(f"\nBest on the training set: entry {best['entry']}, exit {best['exit']} "  # report it ...
              f"-> train {best['sharpe_train']:.2f}, test {best['sharpe_test']:.2f}")     # ... together with its test result


if __name__ == "__main__":                                     # only when the file is run directly, not imported
    main()                                                     # run the sweep
