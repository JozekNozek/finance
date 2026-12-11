import argparse                                       # command-line parameters
import numpy as np                                    # math
import pandas as pd                                   # date parsing
import yfinance as yf                                 # free data
import statsmodels.api as sm                          # regression
from statsmodels.tsa.stattools import coint           # Engle-Granger cointegration test

MIN_FORMATION_DAYS = 30                               # coint's lag selection fails or is meaningless on fewer points


def parse_args():                                     # read parameters from the command line
    p = argparse.ArgumentParser(description="Pairs trading: cointegration test, hedge ratio and z-score signals for the spread of two assets.")  # help text
    p.add_argument("--ticker-a", default="KO", help="first leg, regressed on the second (default: KO)")  # leg a
    p.add_argument("--ticker-b", default="PEP", help="second leg, the hedge (default: PEP)")  # leg b
    p.add_argument("--start", default="2018-01-01", help="first date of price data and of the formation window, YYYY-MM-DD (default: 2018-01-01)")  # data start
    p.add_argument("--formation-end", default="2021-12-31", help="last date (inclusive) of the window used to test and fit the pair (default: 2021-12-31)")  # fit window end
    p.add_argument("--z-window", type=int, default=60, help="days in the rolling mean and std of the z-score (default: 60)")  # z-score window
    p.add_argument("--entry", type=float, default=2.0, help="open a trade when |z| is above this (default: 2.0)")  # entry threshold
    p.add_argument("--exit", type=float, default=0.5, help="close the trade when |z| is below this (default: 0.5)")  # exit threshold
    args = p.parse_args()                             # parse sys.argv
    args.ticker_a, args.ticker_b = args.ticker_a.upper(), args.ticker_b.upper()  # Yahoo symbols are uppercase
    if args.ticker_a == args.ticker_b:                # a pair needs two different assets
        p.error("--ticker-a and --ticker-b must differ")  # exit with message
    try:                                              # check the dates parse
        start, end = pd.Timestamp(args.start), pd.Timestamp(args.formation_end)  # parse YYYY-MM-DD
    except ValueError:                                # not a valid date
        p.error("--start and --formation-end must be dates like 2018-01-01")  # exit with message
    if start >= end:                                  # empty formation window
        p.error("--formation-end must be after --start")  # exit with message
    if args.z_window < 2:                             # std of 1 value is undefined
        p.error("--z-window must be at least 2")      # exit with message
    if not 0 < args.exit < args.entry:                # exit band must lie inside the entry band; |z| < 0 never happens
        p.error("need 0 < --exit < --entry")          # exit with message
    return args                                       # parsed parameters


def main():                                           # run the analysis
    args = parse_args()                               # parameters
    tickers = [args.ticker_a, args.ticker_b]          # the pair, in regression order
    raw = yf.download(tickers, start=args.start, auto_adjust=True, progress=False)["Close"]  # daily closes, one column per ticker
    missing = [t for t in tickers if t not in raw or raw[t].dropna().empty]  # symbols Yahoo returned nothing for
    if missing:                                       # bad symbol or network problem
        raise SystemExit(f"No price data for {', '.join(missing)} from {args.start}")  # stop with message
    px = np.log(raw[tickers].dropna())                # log prices, only days where both legs traded
    a, b = px[args.ticker_a], px[args.ticker_b]       # the two legs

    formation = slice(args.start, args.formation_end) # fit on this window only
    n_form = len(a[formation])                        # common trading days in the formation window
    if n_form < MIN_FORMATION_DAYS or len(px) <= args.z_window:  # too little history to test or to score
        raise SystemExit(f"Not enough data: {n_form} formation days (need {MIN_FORMATION_DAYS}), {len(px)} days in total (need more than {args.z_window})")  # stop with message
    t_stat, pvalue, _ = coint(a[formation], b[formation])  # test: is a - beta*b stationary?
    print("cointegration p-value:", pvalue)           # < 0.05 -> candidate pair

    fit = sm.OLS(a[formation], sm.add_constant(b[formation])).fit()  # a = alpha + beta*b
    alpha, beta = fit.params                          # intercept and hedge ratio
    spread = a - beta * b - alpha                     # spread over the full period
    z = (spread - spread.rolling(args.z_window).mean()) / spread.rolling(args.z_window).std()  # rolling z-score

    long_spread = z < -args.entry                     # spread too low: buy a, short beta x b
    short_spread = z > args.entry                     # spread too high: short a, buy beta x b
    exit_ = z.abs() < args.exit                       # close when spread is back near its mean


if __name__ == "__main__":                            # only run when executed directly
    main()                                            # entry point
