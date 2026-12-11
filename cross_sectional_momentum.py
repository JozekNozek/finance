import argparse                                       # command-line parameters
import pandas as pd                                   # time series
import yfinance as yf                                 # free data for learning

SECTORS = ["XLK", "XLF", "XLE", "XLV", "XLI", "XLY", "XLP", "XLU", "XLB", "XLRE", "XLC"]  # US sector ETFs (default universe)


def parse_args():                                     # read parameters from the command line
    p = argparse.ArgumentParser(description="Cross-sectional momentum backtest: every month, hold the top N assets ranked by past return.")  # help text
    p.add_argument("--tickers", nargs="+", default=SECTORS, help="Yahoo Finance symbols to rank, space- or comma-separated (default: the 11 US sector SPDR ETFs)")  # universe
    p.add_argument("--start", default="2012-01-01", help="first date of price data, YYYY-MM-DD (default: 2012-01-01)")  # data start
    p.add_argument("--end", default=None, help="end date of price data, YYYY-MM-DD, exclusive (default: today)")  # data end
    p.add_argument("--lookback", type=int, default=12, help="momentum lookback in months (default: 12)")  # momentum window
    p.add_argument("--skip", type=int, default=1, help="most recent months left out of the score (default: 1)")  # skipped recent months
    p.add_argument("--top-n", type=int, default=3, help="number of assets held each month, equally weighted (default: 3)")  # portfolio size
    p.add_argument("--cost", type=float, default=0.002, help="cost per unit of turnover as a fraction (default: 0.002 = 0.2%%)")  # trading cost
    p.add_argument("--rows", type=int, default=5, help="rows of the equity curve to print (default: 5)")  # output length
    a = p.parse_args()                                # parse sys.argv
    a.tickers = list(dict.fromkeys(s for t in a.tickers for s in t.upper().split(",") if s))  # split commas, uppercase, drop duplicates
    if len(a.tickers) < 2:                            # ranking needs something to compare
        p.error("--tickers needs at least 2 symbols")  # exit with message
    if not 0 <= a.skip < a.lookback:                  # skip must leave a non-empty window
        p.error("--skip must be >= 0 and smaller than --lookback")  # exit with message
    if not 1 <= a.top_n <= len(a.tickers):            # can't hold more assets than exist
        p.error(f"--top-n must be between 1 and the number of tickers ({len(a.tickers)})")  # exit with message
    if a.cost < 0 or a.rows < 1:                      # nonsensical values
        p.error("--cost must be >= 0 and --rows must be >= 1")  # exit with message
    return a                                          # parsed parameters


def backtest(m, lookback=12, skip=1, top_n=3, cost=0.002):  # m = month-end prices, one column per asset
    score = m.shift(skip) / m.shift(lookback) - 1     # return from `lookback` to `skip` months ago (12-1 momentum by default)
    rank = score.rank(axis=1, ascending=False, method="first")  # 1 = strongest; ties broken by column order so exactly top_n are held
    hold = (rank <= top_n).astype(float)              # 1 for the top_n assets, 0 otherwise (assets without a score are never held)
    w = hold.div(hold.sum(axis=1), axis=0)            # equal weight among holdings; NaN during warm-up (no scores yet)
    pos = w.shift(1)                                  # weights chosen at the end of LAST month are held during THIS month: no look-ahead
    ret = m / m.shift(1) - 1                          # this month's return of each asset
    turnover = pos.fillna(0).diff().abs().sum(axis=1)  # fraction of portfolio bought + sold; the first purchase from cash counts too
    strat = ((pos * ret).sum(axis=1, min_count=1) - turnover * cost).dropna()  # monthly return after costs; warm-up months dropped
    return strat, pos                                 # strategy returns and the weights behind them


def main():                                           # run the backtest
    a = parse_args()                                  # parameters
    px = yf.download(a.tickers, start=a.start, end=a.end, auto_adjust=True, progress=False)["Close"]  # adjusted closes, one column per ticker
    missing = [t for t in a.tickers if t not in px.columns or px[t].isna().all()]  # failed downloads or wrong symbols
    if missing:                                       # never backtest a smaller universe than asked for
        raise SystemExit(f"No price data for {', '.join(missing)} (network error or wrong symbol): rerun, or leave them out of --tickers")  # stop with message
    px = px[a.tickers]                                # columns in the order given
    m = px.resample("ME").last()                      # last price of each month
    m.index = px.index.to_series().resample("ME").last()  # label months by their real last trading day, so an unfinished month shows its date
    strat, pos = backtest(m, a.lookback, a.skip, a.top_n, a.cost)  # run the strategy
    if strat.empty:                                   # history shorter than the warm-up
        raise SystemExit("Not enough data: try an earlier --start or a shorter --lookback")  # stop with message
    equity = (1 + strat).cumprod()                    # growth of 1 unit; row t = value at the end of month t
    print(equity.tail(a.rows))                        # equity curve, last rows


if __name__ == "__main__":                            # only run when executed directly
    main()                                            # entry point
