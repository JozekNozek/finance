import argparse                                       # command-line parameters
import pandas as pd                                   # time series
import yfinance as yf                                 # free data


def parse_args():                                     # read parameters from the command line
    p = argparse.ArgumentParser(description="Donchian channel breakout signals (enter above the N-day high, exit below the M-day low) with ATR-based position sizing.")  # help text
    p.add_argument("--ticker", default="QQQ", help="Yahoo Finance symbol (default: QQQ)")  # asset
    p.add_argument("--start", default="2010-01-01", help="first date of price data, YYYY-MM-DD (default: 2010-01-01)")  # data start
    p.add_argument("--entry-window", type=int, default=55, help="enter when the close breaks above the highest high of this many previous days (default: 55)")  # breakout channel
    p.add_argument("--exit-window", type=int, default=20, help="exit when the close breaks below the lowest low of this many previous days (default: 20)")  # exit channel
    p.add_argument("--atr-window", type=int, default=20, help="span in days of the exponential average of the true range (default: 20)")  # ATR smoothing
    p.add_argument("--equity", type=float, default=10_000, help="account size, in the same currency as the price (default: 10000)")  # account size
    p.add_argument("--risk", type=float, default=0.01, help="fraction of equity lost if the stop is hit (default: 0.01 = 1%%)")  # risk per trade
    p.add_argument("--stop-atr", type=float, default=2.0, help="stop distance below the entry, in ATRs (default: 2)")  # stop width
    p.add_argument("--rows", type=int, default=5, help="rows of the result to print (default: 5)")  # output length
    a = p.parse_args()                                # parse sys.argv
    if min(a.entry_window, a.exit_window, a.atr_window) < 1:  # a window needs at least one day
        p.error("--entry-window, --exit-window and --atr-window must be at least 1")  # exit with message
    if a.equity <= 0 or a.risk <= 0 or a.stop_atr <= 0:  # sizing inputs must be positive
        p.error("--equity, --risk and --stop-atr must be > 0")  # exit with message
    if a.rows < 1:                                    # nothing to print otherwise
        p.error("--rows must be at least 1")          # exit with message
    return a                                          # parsed parameters


def signals(df, entry_window=55, exit_window=20, atr_window=20, equity=10_000, risk=0.01, stop_atr=2.0):  # df = daily OHLC bars
    entry_level = df["High"].rolling(entry_window).max().shift(1)  # highest high of the PREVIOUS entry_window days (high55 by default)
    exit_level = df["Low"].rolling(exit_window).min().shift(1)  # lowest low of the previous exit_window days (low20 by default)

    prev_close = df["Close"].shift(1)                 # yesterday's close
    tr = pd.concat([df["High"] - df["Low"],           # today's range
                    (df["High"] - prev_close).abs(),  # gap up component
                    (df["Low"] - prev_close).abs()], axis=1).max(axis=1)  # gap down component
    atr = tr.ewm(span=atr_window).mean()              # average true range (20-day by default)

    entry = df["Close"] > entry_level                 # close breaks above the entry channel
    exit_ = df["Close"] < exit_level                  # close breaks below the exit channel
    shares = (risk * equity / (stop_atr * atr)).round()  # risk 1% of equity with a 2-ATR stop by default
    return pd.DataFrame({"close": df["Close"], "entry_level": entry_level, "exit_level": exit_level,  # channel levels
                         "tr": tr, "atr": atr, "entry": entry, "exit": exit_, "shares": shares})  # volatility, signals and size per day


def main():                                           # compute and print the signals
    a = parse_args()                                  # parameters
    df = yf.download(a.ticker, start=a.start, auto_adjust=True, multi_level_index=False, progress=False)  # OHLC bars
    if df.empty or df["Close"].dropna().empty:        # bad ticker or no data
        raise SystemExit(f"No price data for {a.ticker!r} from {a.start}")  # stop with message
    if len(df) <= max(a.entry_window, a.exit_window):  # channels need a full window before the first signal
        raise SystemExit("Not enough data: try an earlier --start or shorter --entry-window / --exit-window")  # stop with message
    out = signals(df, a.entry_window, a.exit_window, a.atr_window, a.equity, a.risk, a.stop_atr)  # run the calculations
    print(out.tail(a.rows).round(2).to_string())      # last rows, every output column


if __name__ == "__main__":                            # only run when executed directly
    main()                                            # entry point
