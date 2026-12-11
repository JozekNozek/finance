# backtest_pair_trading.py
# Python version of Example 3.6, "Pair Trading of GLD and GDX", from
# Ernest P. Chan, Quantitative Trading (2008), pages 55-59 (MATLAB file example3_6.m).
#
# What the script does, in the same order as Chan's MATLAB program:
#   1. Load daily adjusted closing prices of GLD (gold ETF) and GDX (gold miners ETF).
#   2. Split the days into a training set (first 252 days) and a test set (the rest).
#   3. Regress GLD on GDX over the training set only, to get the hedge ratio.
#   4. Build the spread = GLD - hedge_ratio * GDX and its z-score (mean and std from the training set).
#   5. Buy the spread at z <= -2, short it at z >= +2, close at |z| <= 1, hold in between.
#   6. Compute daily P&L and the Sharpe ratio separately on the training set and the test set.
#   7. Repeat with entry 1 / exit 0.5, Chan's second parameter set.
#   8. Run Chan's look-ahead bias check from the end of the example.
#
# Data: put Chan's GLD.xls and GDX.xls (or .xlsx / .csv files with the same Yahoo layout:
# Date first column, Adj Close last column) in the same folder as this script.
# If they are not there, the script downloads the same period from Yahoo Finance.
#
# Install once:  pip install numpy pandas matplotlib yfinance xlrd   (xlrd reads .xls, openpyxl reads .xlsx)
# Run:           python backtest_pair_trading.py                      (defaults = Chan's settings below)
#                python backtest_pair_trading.py --params 2,1 1,0.5 1.5,0.5 --cost 0.0005
#                python backtest_pair_trading.py -h                   (every option)

import argparse                                                  # command-line parameters
from pathlib import Path                                         # file paths that work on Windows, macOS and Linux

import numpy as np                                               # numerical math (square root, NaN)
import pandas as pd                                              # tables and time series
import matplotlib.pyplot as plt                                  # charts

# ------------------------------------------------------------------ settings (defaults; each can be changed on the command line)
TICKER_A = "GLD"                                                 # first leg, the y in the regression (cl1 in Chan's code)
TICKER_B = "GDX"                                                 # second leg, the x in the regression (cl2 in Chan's code)
START = "2006-05-23"                                             # first day of Chan's data (GDX began trading in May 2006)
END = "2008-01-01"                                               # data stops the day before this (Chan's data ends around end-2007)
TRAIN_DAYS = 252                                                 # training set = first 252 trading days, about one year
PARAM_SETS = [(2.0, 1.0), (1.0, 0.5)]                            # (entry z, exit z): Chan's first and second parameter sets
COST_PER_DOLLAR = 0.0                                            # one-way cost per $ traded; 0 = as in the book, 0.0005 = 5 basis points
LOOKAHEAD_CUTOFF = 60                                            # days cut from the end of the data in the look-ahead check
try:                                                             # works when run as a script ...
    DATA_DIR = Path(__file__).resolve().parent                   # ... folder that contains this script
except NameError:                                                # ... but __file__ doesn't exist in Jupyter
    DATA_DIR = Path.cwd()                                        # so use the current folder instead


# ------------------------------------------------------------------ data
def read_chan_file(path):                                        # read one Yahoo-style price file (the layout of Chan's GLD.xls)
    if path.suffix.lower() == ".csv":                            # CSV file?
        raw = pd.read_csv(path)                                  # read it as CSV
    else:                                                        # .xls or .xlsx file
        raw = pd.read_excel(path)                                # read it as Excel (.xls needs xlrd, .xlsx needs openpyxl)
    dates = pd.to_datetime(raw.iloc[:, 0])                       # first column = trading dates (txt(2:end, 1) in MATLAB)
    adj_close = raw.iloc[:, -1].astype(float)                    # last column = adjusted close (num(:, end) in MATLAB)
    return pd.Series(adj_close.values, index=dates).sort_index() # prices indexed by date, oldest first (Yahoo files are newest first)


def find_local_file(ticker):                                     # look for a data file for this ticker next to the script
    for suffix in (".xls", ".xlsx", ".csv"):                     # accepted file types, in order of preference
        path = DATA_DIR / f"{ticker}{suffix}"                    # e.g. .../GLD.xls
        if path.exists():                                        # is the file there?
            return path                                          # use it
    return None                                                  # no file for this ticker


def load_prices(ticker_a=TICKER_A, ticker_b=TICKER_B, start=START, end=END):  # daily adjusted closes of both legs, one row per day
    file_a = find_local_file(ticker_a)                           # local file for the first leg, if any
    file_b = find_local_file(ticker_b)                           # local file for the second leg, if any
    if file_a and file_b:                                        # both files present: use them (Chan's own data)
        print(f"Reading {file_a.name} and {file_b.name}")        # say which files are used
        a = read_chan_file(file_a)                               # first-leg prices
        b = read_chan_file(file_b)                               # second-leg prices
    else:                                                        # otherwise download from Yahoo Finance
        import yfinance as yf                                    # imported here, so it's only needed when downloading
        print(f"Downloading {ticker_a} and {ticker_b} from Yahoo Finance")  # say where the data comes from
        data = yf.download([ticker_a, ticker_b], start=start, end=end,     # daily bars for both tickers
                           auto_adjust=True, progress=False)               # prices adjusted for dividends and splits
        close = data["Close"] if "Close" in data else pd.DataFrame()       # closing prices, or nothing if the download failed
        missing = [t for t in (ticker_a, ticker_b) if t not in close or close[t].dropna().empty]  # tickers Yahoo returned nothing for
        if missing:                                              # bad symbol, wrong dates or a network problem
            raise SystemExit(f"No price data for {', '.join(missing)} from {start} to {end}")  # stop with a clear message
        a = close[ticker_a]                                      # first-leg adjusted close
        b = close[ticker_b]                                      # second-leg adjusted close
    prices = pd.concat([a, b], axis=1, join="inner").dropna()    # keep only days where both have a price (MATLAB's intersect)
    prices.columns = [ticker_a, ticker_b]                        # name the columns after the tickers
    in_window = (prices.index >= pd.Timestamp(start)) & (prices.index < pd.Timestamp(end))  # start inclusive, end exclusive
    return prices[in_window]                                     # the price table (local files are cut to the same dates)


# ------------------------------------------------------------------ strategy
def sharpe(daily_pnl):                                           # annualized Sharpe ratio of a daily P&L series
    return np.sqrt(252) * daily_pnl.mean() / daily_pnl.std()     # no risk-free rate subtracted: the strategy is dollar-neutral


def backtest(prices, entry_z, exit_z, train_days=TRAIN_DAYS, cost=COST_PER_DOLLAR):  # run Chan's pair strategy once
    a = prices.iloc[:, 0]                                        # first leg, GLD by default (cl1)
    b = prices.iloc[:, 1]                                        # second leg, GDX by default (cl2)
    train = slice(0, train_days)                                 # rows of the training set (trainset = 1:252)
    test = slice(train_days, len(prices))                        # rows of the test set (testset = 253:end)

    a_tr, b_tr = a.iloc[train], b.iloc[train]                    # training-set prices only: the test set is never used to fit
    hedge_ratio = (a_tr * b_tr).sum() / (b_tr ** 2).sum()        # OLS slope of a on b with no intercept, like Chan's ols(cl1, cl2)

    spread = a - hedge_ratio * b                                 # spread = GLD - hedgeRatio * GDX, for every day
    spread_mean = spread.iloc[train].mean()                      # average spread, training set only
    spread_std = spread.iloc[train].std()                        # standard deviation, training set only (N-1, as MATLAB's std)
    z = (spread - spread_mean) / spread_std                      # z-score of the spread

    longs = z <= -entry_z                                        # spread unusually low: buy the spread
    shorts = z >= entry_z                                        # spread unusually high: short the spread
    exits = z.abs() <= exit_z                                    # spread back near its mean: close any position

    positions = pd.DataFrame(np.nan, index=prices.index,         # dollars held in each leg; NaN = "no new instruction today"
                             columns=prices.columns)             # one column per leg
    positions.loc[shorts] = [-1.0, 1.0]                          # short the spread: -$1 of GLD, +$1 of GDX
    positions.loc[longs] = [1.0, -1.0]                           # buy the spread: +$1 of GLD, -$1 of GDX
    positions.loc[exits] = [0.0, 0.0]                            # exit signal: hold nothing (set last, so it wins)
    positions = positions.ffill().fillna(0.0)                    # carry yesterday's position forward (fillMissingData); flat before the first signal

    daily_ret = prices.pct_change()                              # daily % return of each leg: (cl - lag1(cl)) ./ lag1(cl)
    pnl = (positions.shift(1) * daily_ret).sum(axis=1, min_count=1)  # yesterday's positions x today's returns, both legs added
    trading_cost = cost * positions.diff().abs().sum(axis=1)     # cost of every dollar bought or sold that day (0 by default)
    pnl = pnl - trading_cost                                     # P&L after costs

    return {                                                     # everything the rest of the script needs
        "hedge_ratio": hedge_ratio,                              # shares of the second leg per share of the first
        "spread": spread,                                        # spread in dollars
        "z": z,                                                  # z-score of the spread
        "positions": positions,                                  # daily positions in dollars per leg
        "pnl": pnl,                                              # daily P&L per $1 in each leg
        "trades": int((positions.diff().abs().sum(axis=1) > 0).sum()),  # number of days on which the position changed
        "sharpe_train": sharpe(pnl.iloc[train].iloc[1:]),        # Sharpe on the training set, skipping day 1 (trainset(2:end))
        "sharpe_test": sharpe(pnl.iloc[test]),                   # Sharpe on the test set
    }                                                            # end of the results dictionary


def lookahead_check(prices, entry_z, exit_z, cutoff=LOOKAHEAD_CUTOFF, train_days=TRAIN_DAYS):  # Chan's look-ahead bias test (example3_6_1.m)
    full = backtest(prices, entry_z, exit_z, train_days)["positions"]                # positions computed from all the data
    cut = backtest(prices.iloc[:-cutoff], entry_z, exit_z, train_days)["positions"]  # positions with the last `cutoff` days removed
    return full.iloc[:-cutoff].equals(cut)                                           # same positions on the shared days = no look-ahead bias


# ------------------------------------------------------------------ charts
def plot_results(prices, res, params, train_days=TRAIN_DAYS, cost=COST_PER_DOLLAR):  # spread, z-score and cumulative P&L, one under another
    entry_z, exit_z = params                                             # thresholds used for this run
    ticker_a, ticker_b = prices.columns                                  # names of the two legs
    split_date = prices.index[train_days]                                # first day of the test set
    fig, axes = plt.subplots(3, 1, figsize=(11, 10), sharex=True)        # three charts sharing the date axis

    axes[0].plot(res["spread"], color="tab:purple")                      # the spread in dollars
    axes[0].set_title(f"Spread = {ticker_a} - {res['hedge_ratio']:.4f} x {ticker_b}")  # chart title with the hedge ratio
    axes[0].set_ylabel("Spread ($)")                                     # y-axis label

    axes[1].plot(res["z"], color="tab:blue")                             # the z-score
    for level in (entry_z, -entry_z):                                    # the two entry thresholds
        axes[1].axhline(level, color="tab:red", linestyle="--", linewidth=1)  # dashed red line at +entry and -entry
    for level in (exit_z, -exit_z):                                      # the two exit thresholds
        axes[1].axhline(level, color="gray", linestyle=":", linewidth=1) # dotted gray line at +exit and -exit
    axes[1].set_title(f"Z-score of the spread (enter at +/-{entry_z}, exit at +/-{exit_z})")  # chart title
    axes[1].set_ylabel("z")                                              # y-axis label

    axes[2].plot(res["pnl"].cumsum(), color="tab:green")                 # cumulative P&L over time
    axes[2].set_title(f"Cumulative P&L per $1 in each leg (cost per $ traded: {cost:g})")  # chart title
    axes[2].set_ylabel("P&L ($)")                                        # y-axis label

    for ax in axes:                                                      # on every chart ...
        ax.axvline(split_date, color="black", linewidth=1)               # ... a vertical line where the test set starts
        ax.grid(alpha=0.3)                                               # ... and a light grid
    axes[0].text(split_date, axes[0].get_ylim()[1], "  test set ->", va="top")  # label the split on the top chart
    fig.tight_layout()                                                   # stop titles and labels from overlapping
    out = DATA_DIR / "chan_example_3_6.png"                              # file name for the chart
    fig.savefig(out, dpi=120)                                            # save the chart as a PNG next to the script
    print(f"\nChart saved to {out}")                                     # say where it went
    plt.show()                                                           # open the chart window


# ------------------------------------------------------------------ command line
def parse_entry_exit(text):                                              # turn "2,1" into (2.0, 1.0)
    try:                                                                 # the text must be two numbers
        entry_z, exit_z = (float(x) for x in text.split(","))            # split at the comma
    except ValueError:                                                   # not two numbers
        raise argparse.ArgumentTypeError(f"expected ENTRY,EXIT such as 2,1; got {text!r}")  # argparse prints this and exits
    if not 0 <= exit_z < entry_z:                                        # exit band must lie inside the entry band
        raise argparse.ArgumentTypeError(f"need 0 <= exit < entry; got {text!r}")  # argparse prints this and exits
    return (entry_z, exit_z)                                             # one (entry, exit) pair


def parse_args():                                                        # read parameters from the command line
    p = argparse.ArgumentParser(description="Chan's Example 3.6: pair trading backtest of GLD and GDX with a training/test split.")  # help text
    p.add_argument("--ticker-a", default=TICKER_A, help=f"first leg, regressed on the second (default: {TICKER_A})")  # leg a
    p.add_argument("--ticker-b", default=TICKER_B, help=f"second leg, the hedge (default: {TICKER_B})")  # leg b
    p.add_argument("--start", default=START, help=f"first date of price data, YYYY-MM-DD (default: {START})")  # data start
    p.add_argument("--end", default=END, help=f"end date of price data, exclusive (default: {END})")  # data end
    p.add_argument("--train-days", type=int, default=TRAIN_DAYS, help=f"trading days in the training set; the rest is the test set (default: {TRAIN_DAYS})")  # split
    p.add_argument("--params", type=parse_entry_exit, nargs="+", default=PARAM_SETS, metavar="ENTRY,EXIT",  # thresholds
                   help="one or more entry,exit z-score pairs; the first is charted (default: 2,1 1,0.5)")  # help text
    p.add_argument("--cost", type=float, default=COST_PER_DOLLAR, help=f"one-way cost per $ traded, e.g. 0.0005 = 5 bp (default: {COST_PER_DOLLAR})")  # costs
    p.add_argument("--lookahead-cutoff", type=int, default=LOOKAHEAD_CUTOFF, help=f"days cut from the end in the look-ahead check (default: {LOOKAHEAD_CUTOFF})")  # check size
    args = p.parse_args()                                                # parse sys.argv
    args.ticker_a, args.ticker_b = args.ticker_a.upper(), args.ticker_b.upper()  # Yahoo symbols and Chan's file names are uppercase
    if args.ticker_a == args.ticker_b:                                   # a pair needs two different assets
        p.error("--ticker-a and --ticker-b must differ")                 # exit with message
    try:                                                                 # check the dates parse
        start, end = pd.Timestamp(args.start), pd.Timestamp(args.end)    # parse YYYY-MM-DD
    except ValueError:                                                   # not a valid date
        p.error("--start and --end must be dates like 2006-05-23")       # exit with message
    if start >= end:                                                     # empty period
        p.error("--end must be after --start")                           # exit with message
    if args.train_days < 2:                                              # std of 1 value is undefined
        p.error("--train-days must be at least 2")                       # exit with message
    if args.cost < 0:                                                    # a negative cost would be a rebate
        p.error("--cost must be >= 0")                                   # exit with message
    if args.lookahead_cutoff < 1:                                        # prices.iloc[:-0] would be empty
        p.error("--lookahead-cutoff must be at least 1")                 # exit with message
    args.params = list(dict.fromkeys(args.params))                       # drop repeated pairs, keep the order
    return args                                                          # parsed parameters


# ------------------------------------------------------------------ main
def main():                                                              # run the whole example
    args = parse_args()                                                  # parameters (defaults = the settings above)
    ta, tb = args.ticker_a, args.ticker_b                                # short names for the two legs
    book_setup = (ta, tb, args.start, args.end, args.train_days) == (TICKER_A, TICKER_B, START, END, TRAIN_DAYS)  # Chan's data and split?
    prices = load_prices(ta, tb, args.start, args.end)                   # daily prices of both legs
    if len(prices) <= args.train_days + args.lookahead_cutoff:           # need a training set, a test set and room for the check
        raise SystemExit(f"Only {len(prices)} days of data; need more than {args.train_days + args.lookahead_cutoff} "  # stop with a clear message
                         f"(--train-days + --lookahead-cutoff).")        # which options set the minimum
    print(f"Data: {prices.index[0].date()} to {prices.index[-1].date()}, {len(prices)} trading days")  # the period loaded
    print(f"Training set: first {args.train_days} days; test set: {prices.index[args.train_days].date()} onwards\n")  # where the split is

    results = {p: backtest(prices, *p, args.train_days, args.cost) for p in args.params}  # run the strategy once per (entry, exit) pair
    first = results[args.params[0]]                                      # the first pair (entry 2 / exit 1 by default)
    book_note = " (book: 1.6766 with Chan's files; today's Yahoo prices give a higher number)" if book_setup else ""  # only for Chan's setup
    print(f"Hedge ratio: {first['hedge_ratio']:.4f} shares of {tb} per share of {ta}{book_note}")  # the fitted hedge ratio
    value_ratio = (first["hedge_ratio"] * prices[tb] / prices[ta]).mean()  # $ value of hedge_ratio second-leg shares per $1 of the first leg
    print(f"On average, {first['hedge_ratio']:.2f} {tb} shares were worth {value_ratio:.2f}x one {ta} share\n")  # near 1 = equal dollars

    print(f"{'Entry':>6} {'Exit':>6} {'Trades':>7} {'Sharpe train':>13} {'Sharpe test':>12} {'Look-ahead bias':>16}")  # table header
    for (entry_z, exit_z), res in results.items():                       # one row per parameter set
        clean = lookahead_check(prices, entry_z, exit_z, args.lookahead_cutoff, args.train_days)  # Chan's truncation test
        print(f"{entry_z:>6.1f} {exit_z:>6.1f} {res['trades']:>7d} {res['sharpe_train']:>13.2f} "   # thresholds, trades, train Sharpe
              f"{res['sharpe_test']:>12.2f} {'none found' if clean else 'FOUND':>16}")             # test Sharpe and check result
    if book_setup:                                                       # Chan's numbers apply only to his data and split
        print("\nBook: entry 2 / exit 1 -> about 2.3 (train) and 1.5 (test); entry 1 / exit 0.5 -> 2.9 and 2.1.")  # Chan's numbers

    plot_results(prices, first, args.params[0], args.train_days, args.cost)  # charts for the first pair


if __name__ == "__main__":                                               # only when the file is run directly, not imported
    main()                                                               # run the example
