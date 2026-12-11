import argparse                                       # command-line parameters
import pandas as pd                                   # time series
import statsmodels.api as sm                          # regression for half-life
import yfinance as yf                                 # free data


def parse_args():                                     # read parameters from the command line
    p = argparse.ArgumentParser(description="RSI mean-reversion backtest with a long-term trend filter.")  # help text
    p.add_argument("--ticker", default="SPY", help="Yahoo Finance symbol to trade (default: SPY)")  # asset
    p.add_argument("--start", default="2005-01-01", help="first date of price data, YYYY-MM-DD (default: 2005-01-01)")  # data start
    p.add_argument("--rsi-period", type=float, default=2, help="RSI smoothing period in days, alpha = 1/period (default: 2)")  # RSI speed
    p.add_argument("--entry", type=float, default=10, help="buy when RSI is below this level (default: 10)")  # oversold level
    p.add_argument("--exit", type=float, default=70, help="sell when RSI is above this level (default: 70)")  # bounce level
    p.add_argument("--trend-window", type=int, default=200, help="days in the trend-filter moving average (default: 200)")  # trend filter
    p.add_argument("--cost", type=float, default=0.002, help="cost per trade as a fraction (default: 0.002 = 0.2%%)")  # trading cost
    p.add_argument("--halflife-window", type=int, default=20, help="days in the mean used for the half-life estimate (default: 20)")  # half-life mean
    a = p.parse_args()                                # parse sys.argv
    if a.rsi_period < 1:                              # alpha = 1/period must not exceed 1
        p.error("--rsi-period must be at least 1")    # exit with message
    if not 0 <= a.entry <= 100 or not 0 <= a.exit <= 100:  # RSI only takes values 0..100
        p.error("--entry and --exit must be between 0 and 100")  # exit with message
    if a.trend_window < 2 or a.halflife_window < 2:   # a 1-day mean equals the price itself
        p.error("--trend-window and --halflife-window must be at least 2")  # exit with message
    if a.cost < 0:                                    # negative cost makes no sense
        p.error("--cost must be >= 0")                # exit with message
    return a                                          # parsed parameters


def main():                                           # run the backtest
    a = parse_args()                                  # parameters
    px = yf.download(a.ticker, start=a.start, auto_adjust=True, multi_level_index=False, progress=False)["Close"]  # daily closes
    if len(px.dropna()) <= max(a.trend_window, a.halflife_window):  # bad ticker or too little history
        raise SystemExit(f"Not enough price data for {a.ticker!r} from {a.start}")  # stop with message
    ret = px.pct_change()                             # daily returns

    delta = px.diff()                                 # day-over-day price change
    gain = delta.clip(lower=0).ewm(alpha=1/a.rsi_period).mean()  # smoothed average gain
    loss = (-delta.clip(upper=0)).ewm(alpha=1/a.rsi_period).mean()  # smoothed average loss
    rsi = 100 - 100 / (1 + gain / loss)               # relative strength index
    uptrend = px > px.rolling(a.trend_window).mean()  # long-term trend filter

    pos = pd.Series(0.0, index=px.index)              # position: 0 = flat, 1 = long
    for i in range(1, len(px)):                       # loop because exits depend on being in a trade
        prev = pos.iloc[i - 1]                        # yesterday's position
        if prev == 0 and rsi.iloc[i] < a.entry and uptrend.iloc[i]:
            pos.iloc[i] = 1.0                         # entry: oversold inside an uptrend
        elif prev == 1 and rsi.iloc[i] > a.exit:
            pos.iloc[i] = 0.0                         # exit: bounce happened
        else:
            pos.iloc[i] = prev                        # otherwise keep yesterday's position

    held = pos.shift(1)                               # signal at today's close, earn from tomorrow
    strat = held * ret - held.diff().abs() * a.cost   # returns after costs
    print((1 + strat.dropna()).cumprod().iloc[-1])    # final equity of 1 unit of the asset's currency

    z = px - px.rolling(a.halflife_window).mean()     # deviation from the rolling mean
    dz = z.diff().dropna()                            # change in deviation
    fit = sm.OLS(dz, sm.add_constant(z.shift(1).loc[dz.index])).fit()  # dz = a + b * z_prev
    print("half-life (days):", -0.693 / fit.params.iloc[1])  # how fast deviations decay


if __name__ == "__main__":                            # only run when executed directly
    main()                                            # entry point
