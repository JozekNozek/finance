import pandas as pd                                   # time series

def pead_signals(prices: pd.DataFrame, market: pd.Series, earnings: pd.DataFrame, threshold: float = 0.05) -> pd.DataFrame:
    """prices: closes per ticker; market: index closes; earnings: rows of (ticker, date); threshold: min abnormal return to buy."""
    rets = prices.pct_change()                        # daily stock returns
    mret = market.pct_change()                        # daily market returns
    out = []                                          # collected signals
    for _, e in earnings.iterrows():                  # one row per earnings report
        d, t = e["date"], e["ticker"]                 # report date and ticker
        if d not in rets.index:                       # skip dates with no price data
            continue
        abnormal = rets.at[d, t] - mret.at[d]         # report-day return vs. the market
        out.append({"ticker": t, "date": d, "abnormal": abnormal})  # store the reaction
    df = pd.DataFrame(out)                            # all reactions
    df["signal"] = df["abnormal"] > threshold         # buy reactions above threshold (default +5%) vs. market
    return df                                         # enter next day, hold ~40 trading days