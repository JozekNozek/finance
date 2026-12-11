import argparse                                       # command-line parameters
import numpy as np                                    # math
import pandas as pd                                   # time series
import yfinance as yf                                 # free daily data for learning


def parse_args():                                     # read parameters from the command line
    p = argparse.ArgumentParser(description="Time-series momentum (trend following) backtest with volatility targeting.")  # help text
    p.add_argument("--ticker", default="SPY", help="Yahoo Finance symbol to trade (default: SPY)")  # asset
    p.add_argument("--start", default="2005-01-01", help="first date of price data, YYYY-MM-DD (default: 2005-01-01)")  # data start
    p.add_argument("--lookback", type=int, default=252, help="trend lookback in trading days (default: 252 = ~12 months)")  # momentum window
    p.add_argument("--skip", type=int, default=21, help="most recent days left out of the trend (default: 21 = ~1 month)")  # skipped recent days
    p.add_argument("--vol-window", type=int, default=60, help="days used to estimate volatility (default: 60)")  # vol estimation window
    p.add_argument("--target-vol", type=float, default=0.15, help="target annual volatility as a fraction (default: 0.15 = 15%%)")  # risk target
    p.add_argument("--max-leverage", type=float, default=1.0, help="largest allowed position, 1.0 = 100%% invested (default: 1.0)")  # position cap
    p.add_argument("--cost", type=float, default=0.002, help="cost per unit of turnover as a fraction (default: 0.002 = 0.2%%)")  # trading cost
    p.add_argument("--allow-short", action="store_true", help="go short in downtrends instead of holding cash (default: long-only)")  # shorting switch
    a = p.parse_args()                                # parse sys.argv
    if not 0 <= a.skip < a.lookback:                  # skip must leave a non-empty window
        p.error("--skip must be >= 0 and smaller than --lookback")  # exit with message
    if a.vol_window < 2:                              # std needs at least 2 points
        p.error("--vol-window must be at least 2")    # exit with message
    if a.target_vol <= 0 or a.max_leverage <= 0 or a.cost < 0:  # nonsensical values
        p.error("--target-vol and --max-leverage must be > 0, --cost must be >= 0")  # exit with message
    return a                                          # parsed parameters


def main():                                           # run the backtest
    a = parse_args()                                  # parameters
    px = yf.download(a.ticker, start=a.start, auto_adjust=True, multi_level_index=False, progress=False)["Close"]  # adjusted closes
    if px.dropna().empty:                             # bad ticker or no data
        raise SystemExit(f"No price data for {a.ticker!r} from {a.start}")  # stop with message
    ret = px.pct_change()                             # daily returns

    mom = px.shift(a.skip) / px.shift(a.lookback) - 1  # return over the lookback, skipping the most recent days
    signal = np.sign(mom)                             # +1 long, -1 short, 0 flat
    if not a.allow_short:                             # long-only by default
        signal = signal.clip(lower=0)                 # Trading 212 Invest can't short

    vol = ret.rolling(a.vol_window).std() * np.sqrt(252)  # annualised volatility estimate
    weight = (signal * a.target_vol / vol).clip(-a.max_leverage, a.max_leverage)  # vol-targeted size, capped both ways

    pos = weight.shift(1)                             # trade on the NEXT day: avoids look-ahead bias
    cost = pos.diff().abs() * a.cost                  # cost per unit of turnover (FX fee + spread)
    strat = (pos * ret - cost).dropna()               # daily strategy returns after costs
    if strat.empty:                                   # history shorter than the warm-up
        raise SystemExit("Not enough data: try an earlier --start or shorter --lookback / --vol-window")  # stop with message
    equity = (1 + strat).cumprod()                    # growth of 1 unit of the asset's currency
    print(equity.iloc[-1], strat.mean() / strat.std() * np.sqrt(252))  # final value and Sharpe


if __name__ == "__main__":                            # only run when executed directly
    main()                                            # entry point
