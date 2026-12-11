import numpy as np                                   # numerical arrays
import pandas as pd                                  # time series handling

def stats(equity: pd.Series) -> dict:                # equity = daily account value
    r = equity.pct_change().dropna()                 # daily simple returns
    sharpe = r.mean() / r.std() * np.sqrt(252)       # annualised Sharpe (risk-free rate ignored)
    downside = r[r < 0].std()                        # volatility of losing days only
    sortino = r.mean() / downside * np.sqrt(252)     # annualised Sortino
    dd = equity / equity.cummax() - 1                # drawdown series (0 at new highs)
    years = len(r) / 252                             # length of the test in years
    cagr = (equity.iloc[-1] / equity.iloc[0]) ** (1 / years) - 1   # compound annual growth rate
    return {"CAGR": cagr, "Sharpe": sharpe, "Sortino": sortino, "MaxDD": dd.min()}  # summary