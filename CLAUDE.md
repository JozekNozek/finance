# CLAUDE.md

Guidance for agents working in this repository.

## Project overview

`financije` is a small personal Python project for evaluating trading strategies and backtests. Files:

| File | What it is | Status |
|---|---|---|
| `trend_follow_time_series.py` | CLI backtest: time-series momentum (trend following) with volatility targeting, daily | Complete |
| `cross_sectional_momentum.py` | CLI backtest: cross-sectional momentum (relative strength rotation), monthly | Complete |
| `mean_reversion.py` | CLI backtest: RSI(2) mean reversion with a 200-day trend filter, plus a half-life estimate | Complete |
| `pairs_trading.py` | CLI: cointegration test, hedge ratio and z-score signals for two assets | Work in progress: prints only a p-value, no backtest |
| `breakout_and_opening_range.py` | CLI: Donchian channel breakout signals with ATR position sizing | Work in progress: signal table only, no backtest; the opening-range part is not written |
| `event_driven.py` | Library: `pead_signals()`, post-earnings announcement drift signals | Work in progress: no CLI, no data source, no backtest |
| `risk_managament.py` (sic) | Library: `safe_to_trade()`, pre-trade checks for a future live trading bot | Not a strategy; nothing uses it |
| `stats.py` | Library: `stats(equity)`, performance metrics for a daily equity curve | Nothing uses it yet |
| `backtesting/backtest_pair_trading.py` | CLI backtest: Chan's Example 3.6, GLD/GDX pair trading with a training/test split and a look-ahead check | Complete |
| `backtesting/sweep_thresholds.py` | CLI: entry/exit threshold grid for the GLD/GDX backtest (Chan's sensitivity analysis) | Complete |
| `backtesting/chan_example_3_6.png` | Chart written by `backtest_pair_trading.py` | Output, overwritten on every run |
| `README.md` | User-facing guide: setup, running each script, troubleshooting | Covers the seven CLI scripts and `stats.py`, not `event_driven.py` or `risk_managament.py` |

Only `backtesting/sweep_thresholds.py` imports another project file (`backtest_pair_trading`, found because both files share a folder). It is a git repository (branch `master`, initialised 2026-12-11; `.gitignore` excludes `.venv/`, `__pycache__/`, `bot.log`, `STOP` and the regenerated chart), pushed over SSH to the GitHub repo `JozekNozek/finance` so it can be used from Claude Code cloud sessions and other laptops. Dependencies are in `requirements.txt`. There are no tests. When a script's options or output change, update both this file and `README.md`.

## Dependencies and setup

| Package | Used by | Notes |
|---|---|---|
| `numpy` | `stats.py`, `trend_follow_time_series.py`, `pairs_trading.py` | |
| `pandas` | every file except `risk_managament.py` (standard library only) | `cross_sectional_momentum.py` uses the `"ME"` resample alias, which needs pandas >= 2.2 |
| `yfinance` | the CLI scripts | Downloads daily prices from Yahoo Finance, so it needs internet. Needs a recent version: older ones reject the `multi_level_index=False` argument. |
| `statsmodels` | `mean_reversion.py` (OLS for the half-life), `pairs_trading.py` (Engle-Granger `coint`, OLS) | |
| `matplotlib` | `backtesting/backtest_pair_trading.py` | Imported at the top, so the script fails without it even though the chart comes last |
| `xlrd` / `openpyxl` | `backtesting/backtest_pair_trading.py`, only for local `.xls` / `.xlsx` price files | Not needed for the Yahoo download |

Install them with `pip install -r requirements.txt` (unpinned apart from minimum pandas and yfinance versions; no `pyproject.toml`). Current state of the two Python installs (checked 2026-11-29):

- **Windows Python 3.14.0** has `numpy` and `pandas`, but not `yfinance` or `statsmodels`, so it cannot run any of the CLI scripts. Use the Kali venv.
- **Kali in WSL**: project virtual environment `.venv`. On 2026-11-29 it was Python 3.13.15 with `numpy` 2.5.5, `pandas` 3.1.1, `yfinance` 1.8.0 and `statsmodels` 0.15.0, and all five root CLI scripts ran with their defaults. **Since 2026-12-09 it runs Python 3.14.10** with `numpy` 2.5.5, `pandas` 3.1.2, `yfinance` 1.8.0, `matplotlib` 3.11.2 and `xlrd`, but **no `statsmodels`** (and no `openpyxl`), so `mean_reversion.py` and `pairs_trading.py` fail with `ModuleNotFoundError` until `pip install statsmodels` (checked 2026-12-09; the unused `lib/python3.13` folder is still inside `.venv`). Kali blocks system-wide `pip install` (PEP 668), and `python3 -m venv` needs the `python3.X-venv` apt package matching `python3 --version`. Activate it with `source .venv/bin/activate`, or run `.venv/bin/python <script>` directly. To recreate it:
  ```bash
  sudo apt install python3.14-venv          # match python3 --version
  python3 -m venv .venv && source .venv/bin/activate
  pip install -r requirements.txt
  ```

### Running from the agent's shell

The agent's Bash tool is Git Bash on Windows, which cannot run the Linux `.venv` directly. Go through WSL:

```bash
MSYS_NO_PATHCONV=1 wsl.exe -d kali-linux --cd /home/jozeknozek/financije -- .venv/bin/python -B mean_reversion.py --entry 5
```

- `MSYS_NO_PATHCONV=1` stops Git Bash rewriting `/home/...` as a Windows path.
- With `wsl.exe ... -- bash -c '...'`, an extra shell expands `$variables` before `bash -c` sees them. Put multi-step commands in a script file (e.g. in the scratchpad) and run `wsl.exe -d kali-linux -- bash /mnt/c/<path>/script.sh`.
- `-B` stops Python writing `__pycache__/*.pyc` into the project when project modules are imported.
- Importing `risk_managament.py` creates `bot.log` in the working directory, so import it from a scratch directory.

## `stats.py`: performance metrics for an equity curve

A library module, not a script. It defines one function and has no `__main__` block or CLI, so `python stats.py` does nothing visible. Nothing in the project imports it yet.

### API

```python
stats(equity: pd.Series) -> dict
```

**Input:** `equity` is a `pd.Series` of account values, **one per trading day**, in date order. The index (usually dates) is never read.

**Output:** a dict with four floats, all expressed as fractions (0.12 means 12%):

| Key | Meaning | Formula in code |
|---|---|---|
| `CAGR` | Compound annual growth rate: the fixed yearly rate that turns the first value into the last | `(last / first) ** (1 / years) - 1`, where `years = len(returns) / 252` |
| `Sharpe` | Annualised return per unit of volatility. The risk-free rate is treated as 0. | `mean(r) / std(r) * sqrt(252)` |
| `Sortino` | Like Sharpe, but only losing days count as risk | `mean(r) / std(r[r < 0]) * sqrt(252)` |
| `MaxDD` | Worst fall from a running peak. Always ≤ 0, e.g. -0.25 is a 25% drawdown. | `min(equity / equity.cummax() - 1)` |

`r` is the series of daily simple returns, `equity.pct_change().dropna()`. 252 is the number of trading days in a year, used both to annualise (multiply by √252) and to measure the test's length in years.

### Usage

```python
import pandas as pd
from stats import stats

equity = pd.read_csv("equity.csv", index_col=0, parse_dates=True)["equity"]
print(stats(equity))
# {'CAGR': 0.143, 'Sharpe': 1.21, 'Sortino': 1.78, 'MaxDD': -0.187}
```

### Known assumptions and pitfalls

- **Daily data only.** The 252 factor is hard-coded. Weekly or monthly series give wrong CAGR, Sharpe and Sortino values (they would need 52 or 12).
- **Sortino is non-standard.** It uses the standard deviation of negative returns only. The textbook version uses downside deviation: the RMS of `min(r, 0)` over *all* days. The two give different values. Keep this in mind before "fixing" it or comparing it with other tools. Because zero-return days drop out of the downside term but stay in the mean, it understates strategies that are often in cash: `mean_reversion.py` on SPY (2005–2026) gets Sortino 0.15 against Sharpe 0.27.
- **No risk-free rate** in Sharpe or Sortino.
- **Edge cases are not handled.** With fewer than 2 values, or no losing days, the result contains `NaN` or `inf`. Zero or negative equity breaks the returns and CAGR. NaNs in the middle of the series pass through `pct_change`.
- `std` is pandas' sample standard deviation (`ddof=1`).

## `trend_follow_time_series.py`: trend following backtest

A script with an argparse CLI and a `main()` under `if __name__ == "__main__":`, so importing it does not start a download. It does not use `stats.py` yet.

### Strategy

1. **Signal (time-series momentum):** `mom = px.shift(skip) / px.shift(lookback) - 1`, the return over roughly the last year with the most recent month left out. `sign(mom)` gives +1 (uptrend) or -1 (downtrend). By default -1 is clipped to 0, so the strategy holds cash in downtrends (long-only, because Trading 212 Invest cannot short).
2. **Sizing (volatility targeting):** `weight = signal * target_vol / vol`, where `vol` is the rolling annualised standard deviation of daily returns. The weight is clipped to `[-max_leverage, max_leverage]`.
3. **Execution:** `pos = weight.shift(1)` avoids look-ahead bias. Costs are `|Δpos| * cost`. Daily strategy returns are `pos * ret - cost`, and `equity = (1 + strat).cumprod()` is the growth of 1 unit.

### Running

```bash
python trend_follow_time_series.py                       # defaults = original hardcoded values
python trend_follow_time_series.py --ticker SXR8.DE --start 2011-01-01 --cost 0.001
python trend_follow_time_series.py --lookback 126 --skip 0 --target-vol 0.10
python trend_follow_time_series.py --allow-short
python trend_follow_time_series.py -h
```

### Parameters

| Option | Default | Meaning |
|---|---|---|
| `--ticker` | `SPY` | Yahoo Finance symbol |
| `--start` | `2005-01-01` | First date of price data. Results begin about `lookback` trading days later (warm-up). |
| `--lookback` | `252` | Trend window in trading days (~12 months) |
| `--skip` | `21` | Most recent days left out of the trend (~1 month). Must satisfy `0 <= skip < lookback`. |
| `--vol-window` | `60` | Days in the rolling volatility estimate. Must be at least 2. |
| `--target-vol` | `0.15` | Target annual volatility as a fraction. Must be > 0. |
| `--max-leverage` | `1.0` | Largest absolute position (1.0 = 100% invested). Must be > 0. Keep it at 1.0 for Trading 212 Invest, which has no margin. |
| `--cost` | `0.002` | Cost per unit of turnover (0.2%: FX fee + spread). Must be >= 0. |
| `--allow-short` | off | Go short in downtrends instead of holding cash |

The `252` in the volatility annualisation (`* np.sqrt(252)`) is a constant, not a parameter.

### Output

One printed line with two numbers: the final equity value (growth of 1 unit, e.g. `2.87` = +187%) and the annualised Sharpe ratio after costs (risk-free rate 0). The script exits with a message when parameters are invalid (argparse, exit code 2), when there is no price data for the ticker, or when the history is shorter than the warm-up.

### Known assumptions and pitfalls

- **Currency:** returns are in the asset's own currency and nothing is converted. SPY results are in USD, not EUR.
- **Instrument availability:** EU retail investors generally cannot buy US-listed ETFs such as SPY (PRIIPs). A UCITS listing such as `SXR8.DE` (EUR, Xetra, history from about 2010) matches what can actually be traded on Trading 212 and avoids the FX fee.
- **Daily rebalancing:** the weight changes slightly every day, and every change pays `cost`. Real use would rebalance less often or only above a threshold.
- **The initial entry cost is never charged**, because `pos.diff()` is NaN on the first valid day.
- **Execution timing is slightly optimistic:** the signal uses the close of day t, and returns are earned from that same close.
- **Cash earns 0%,** which is pessimistic compared with a broker that pays interest on cash.
- **There is no benchmark comparison.** To get full metrics, pass `equity` to `stats()`, and compare with buy-and-hold `(1 + ret.dropna()).cumprod()`.

## `cross_sectional_momentum.py`: cross-sectional momentum backtest

A script with an argparse CLI and a `main()` under `if __name__ == "__main__":`. It also exposes `backtest(m, lookback=12, skip=1, top_n=3, cost=0.002) -> (strat, pos)`, which takes a DataFrame of month-end prices (one column per asset) and returns monthly strategy returns and the weights held. It does not use `stats.py`.

### Strategy

1. **Monthly data:** daily adjusted closes are reduced to the last price of each month. Each month is labelled by its real last trading day, so an unfinished final month shows up as, for example, `2026-11-27`.
2. **Score:** `score = m.shift(skip) / m.shift(lookback) - 1` per asset, the "12-1" momentum by default (return from 12 to 1 months ago).
3. **Cross-sectional ranking:** each month the assets are ranked against each other (`rank(axis=1, method="first")`), and the `top_n` best are held with equal weights. The portfolio is always fully invested in the winners, even when every score is negative: this is relative momentum with no absolute (trend) filter. It is long-only.
4. **Execution:** `pos = w.shift(1)`, so weights chosen at the end of month t-1 are held during month t. Turnover is `|Δpos|` summed over assets, including the first purchase from cash. Monthly returns are `Σ pos * ret - turnover * cost`. Warm-up months, before the first score exists, are dropped.

### Running

```bash
python cross_sectional_momentum.py                                   # defaults = original hardcoded values
python cross_sectional_momentum.py --lookback 6 --top-n 2 --cost 0.001
python cross_sectional_momentum.py --tickers XLK,XLE,XLV,XLU --top-n 1 --start 2015-01-01 --end 2025-01-01
python cross_sectional_momentum.py --top-n 11                       # equal-weight benchmark: hold every ticker
python cross_sectional_momentum.py -h
```

### Parameters

| Option | Default | Meaning |
|---|---|---|
| `--tickers` | 11 SPDR sector ETFs (`XLK XLF XLE XLV XLI XLY XLP XLU XLB XLRE XLC`) | Universe to rank. Space- or comma-separated, uppercased, duplicates dropped. At least 2. |
| `--start` | `2012-01-01` | First date of price data. Results begin `lookback` months later (warm-up). |
| `--end` | today | End date of price data, exclusive (yfinance convention). |
| `--lookback` | `12` | Momentum window in months. |
| `--skip` | `1` | Most recent months left out of the score. Must satisfy `0 <= skip < lookback`. |
| `--top-n` | `3` | Number of assets held, equally weighted. Must be between 1 and the number of tickers. |
| `--cost` | `0.002` | Cost per unit of turnover (0.2%). Swapping one of 3 holdings is 2/3 turnover (sell 1/3, buy 1/3). Must be >= 0. |
| `--rows` | `5` | Rows of the equity curve to print. |

### Output

The last `--rows` rows of the monthly equity curve (growth of 1 unit). The row for month t is the value at the end of month t. The script exits with argparse code 2 for invalid parameters, and with a message (code 1) when any ticker has no data or the history is shorter than the warm-up. yfinance prints "possibly delisted" for network failures and rate limits too, so rerun before assuming a symbol is wrong.

### Known assumptions and pitfalls

- **Monthly returns:** do not pass the equity curve to `stats()`, which assumes 252 daily values a year. Annualise with 12 instead.
- **Drift is ignored:** turnover only counts changes in target weights, so rebalancing unchanged holdings back to equal weight costs nothing in the model.
- **Changing universe:** XLRE (from 2015-10) and XLC (from 2018-06) join the ranking once they have `lookback` months of history, so the default universe grows from 9 to 11.
- **The last row may be a partial month** (month to date). Its date shows this.
- **Currency and availability:** returns are in USD. These US-listed ETFs are generally not buyable by EU retail investors (PRIIPs). UCITS versions trade on Xetra in EUR and have Yahoo data: `ZPDT.DE ZPDF.DE ZPDE.DE ZPDH.DE ZPDI.DE ZPDD.DE ZPDS.DE ZPDU.DE ZPDM.DE` (State Street SPDR US sector UCITS ETFs for technology, financials, energy, health care, industrials, consumer discretionary, consumer staples, utilities and materials, from 2015-07-07) and `ZPDK.DE` (communication services, from 2018-08-16). There is no real-estate one. `ZPDX.DE` and `ZPDJ.DE` look like part of the family but are a Europe 600 SRI fund and MSCI Japan.
- **Check against equal weight (`--top-n 11`):** with defaults over 2013-02 to 2026-11 the strategy ended at 5.08 and equal weight at 5.03 (Sharpe 0.92 against 0.93). The ranking added almost no return; it mainly reduced the worst month-end drawdown (-16% against -23%).
- The backtest was checked against the original hardcoded version: monthly returns are identical apart from the one-month label shift, the first-entry cost and the removed final cost-only row.

## `mean_reversion.py`: RSI mean reversion backtest

A script with an argparse CLI and a `main()` under `if __name__ == "__main__":`. Needs `statsmodels`. It does not use `stats.py`.

### Strategy

1. **RSI:** `delta = px.diff()`. Average gains and losses are smoothed with `ewm(alpha=1/rsi_period)` (pandas' default `adjust=True`, so early values differ slightly from Wilder's RSI), and `rsi = 100 - 100 / (1 + gain / loss)`. RSI(2) by default: a very short-term oversold measure.
2. **Trend filter:** `uptrend = px > px.rolling(trend_window).mean()`, the 200-day simple moving average by default. No entries are possible during its warm-up.
3. **Position (a loop, because exits depend on being in a trade):** flat → long when `rsi < entry` and `uptrend`; long → flat when `rsi > exit`; otherwise keep yesterday's position. Long-only and 100% invested while in a trade. The trend filter is checked only at entry: an open trade is kept even if the price falls below the average. There is no stop loss or time stop.
4. **Execution:** `held = pos.shift(1)`. Returns are `held * ret - |Δheld| * cost`, so each entry and each exit pays `cost` once (a round trip pays twice).
5. **Half-life (separate, not used by the strategy):** `z = px - px.rolling(halflife_window).mean()`, then OLS of `Δz` on yesterday's `z`; half-life = `-0.693 / slope` days.

### Running

```bash
python mean_reversion.py                                 # SPY from 2005, RSI(2), entry 10, exit 70
python mean_reversion.py --ticker QQQ --entry 5 --exit 60
python mean_reversion.py --rsi-period 3 --trend-window 100 --cost 0.001
python mean_reversion.py -h
```

### Parameters

| Option | Default | Meaning |
|---|---|---|
| `--ticker` | `SPY` | Yahoo Finance symbol |
| `--start` | `2005-01-01` | First date of price data. Entries start once the trend average exists, `trend_window` days later. |
| `--rsi-period` | `2` | RSI smoothing period in days (a float; `alpha = 1/period`). Must be at least 1. |
| `--entry` | `10` | Buy when RSI is below this. 0 to 100. |
| `--exit` | `70` | Sell when RSI is above this. 0 to 100. Not checked against `--entry`. |
| `--trend-window` | `200` | Days in the trend-filter moving average. At least 2. |
| `--cost` | `0.002` | Cost per unit of turnover, paid on every entry and every exit. Must be >= 0. |
| `--halflife-window` | `20` | Days in the rolling mean used for the half-life. At least 2. |

### Output

Two lines: the final equity (growth of 1 unit, in the asset's currency) and `half-life (days): <value>`. The script exits with argparse code 2 for invalid parameters, and with a message (code 1) when the history is not longer than `max(trend_window, halflife_window)`, which also catches unknown tickers.

### Known assumptions and pitfalls

- **Costs dominate.** On SPY from 2013-02 to 2026-11 it was invested on about 15% of days, with about 8 round trips a year. Sharpe was 0.99 at `--cost 0`, 0.36 at 0.002 and negative at 0.005. The cost estimate matters more than any signal parameter, so a EUR-listed instrument without the FX fee changes the result a lot.
- **Mostly in cash at 0%,** so its final equity and CAGR (1.7% a year over 2005–2026) are not comparable with fully invested strategies. Compare Sharpe and drawdown instead.
- **The half-life is mechanical.** A deviation from a rolling mean always shrinks as the mean catches up, so the estimate mostly reflects `--halflife-window`. On SPY it was 1.8, 3.6, 7.1, 14, 25 and 49 days for windows 5, 10, 20, 40, 80 and 160, and a simulated random walk (no mean reversion at all) gave 2.2, 4.5, 9.0, 17, 34 and 65. Do not read it as evidence of mean reversion or use it to set holding periods.
- Prints only the final equity: no Sharpe, drawdown, trade count, benchmark or current position. There is no `--end`.
- **Execution timing** is the same as in the trend script: the signal uses the close of day t, and returns are earned from that same close.

## `pairs_trading.py`: pairs trading (work in progress)

A script with an argparse CLI and a `main()` under `if __name__ == "__main__":`. Needs `statsmodels`. It computes trading signals but does not use them: there are no positions, returns or backtest yet, and the only output is a p-value.

### Logic

1. Downloads both legs, keeps only days on which both traded, and takes log prices.
2. **Formation window** (`--start` to `--formation-end`, inclusive): Engle-Granger cointegration test `coint(a, b)`. A p-value below 0.05 suggests the spread is stationary.
3. **Hedge ratio:** OLS on the formation window, `a = alpha + beta * b`.
4. **Spread and z-score** over the whole download (the formation window and everything after it, up to today): `spread = a - beta * b - alpha`, standardised with a rolling mean and standard deviation over `--z-window` days. `alpha` and `beta` stay fixed from the formation window.
5. **Signals (computed, then discarded):** long the spread (buy a, short `beta` × b) when `z < -entry`, short the spread when `z > entry`, close when `|z| < exit`.

### Running

```bash
python pairs_trading.py                                  # KO/PEP, formation 2018-2021
python pairs_trading.py --ticker-a XOM --ticker-b CVX --start 2015-01-01 --formation-end 2019-12-31
python pairs_trading.py --z-window 20 --entry 1.5 --exit 0.25
```

### Parameters

| Option | Default | Meaning |
|---|---|---|
| `--ticker-a` | `KO` | First leg, regressed on the second. Uppercased. |
| `--ticker-b` | `PEP` | Second leg, the hedge. Must differ from `--ticker-a`. |
| `--start` | `2018-01-01` | First date of the download and of the formation window. |
| `--formation-end` | `2021-12-31` | Last date (inclusive) of the window used to test and fit the pair. Must be after `--start`. |
| `--z-window` | `60` | Days in the rolling mean and standard deviation of the z-score. At least 2. |
| `--entry` | `2.0` | Open a trade when the absolute z-score is above this. |
| `--exit` | `0.5` | Close the trade when the absolute z-score is below this. Needs `0 < exit < entry`. |

### Output

One line: `cointegration p-value: <value>`. The script exits with argparse code 2 for invalid parameters, and with a message (code 1) when a ticker has no data, when the formation window has fewer than 30 common trading days (`MIN_FORMATION_DAYS`), or when the whole history is not longer than `--z-window`.

### Known assumptions and pitfalls

- **No backtest yet:** `long_spread`, `short_spread` and `exit_` are computed and thrown away. There is no `--end`.
- **Needs shorting.** Both trade directions short one leg, which Trading 212 Invest cannot do. A long-only version (for example, hold whichever leg is cheap relative to the other) needs a different design.
- **KO/PEP is not reliably cointegrated.** The default window gives p = 0.099. Over 4-year windows: 2005–08 0.61, 2009–12 0.45, 2013–16 0.046, 2015–18 0.45, 2018–21 0.099, 2020–23 0.042, 2022–25 0.17, 2023–26 0.85, while `beta` moved between 1.53 and -1.00 (checked 2026-11-29).
- **Multiple testing:** screening many pairs at the 5% level passes about 1 in 20 unrelated pairs by chance. Confirm a candidate on a later window before trusting it.
- The z-score also covers the formation window, where the fit is in-sample. Only dates after `--formation-end` are out of sample.

## `breakout_and_opening_range.py`: Donchian breakout (work in progress)

A script with an argparse CLI and a `main()` under `if __name__ == "__main__":`. It also exposes `signals(df, entry_window=55, exit_window=20, atr_window=20, equity=10_000, risk=0.01, stop_atr=2.0) -> pd.DataFrame`, which takes daily OHLC bars (`High`, `Low` and `Close` columns) and returns the signal table. There are no positions, returns or backtest yet, and despite the file name the opening-range (intraday) part is not written.

### Logic (Turtle-style)

1. **Channels:** `entry_level` is the highest `High` of the previous `entry_window` days and `exit_level` the lowest `Low` of the previous `exit_window` days. Both are shifted by one day, so today's bar is excluded.
2. **Volatility:** true range `tr = max(High - Low, |High - prev Close|, |Low - prev Close|)`, and `atr = tr.ewm(span=atr_window).mean()` (an exponential average, not Wilder's smoothing).
3. **Signals:** `entry = Close > entry_level`, `exit = Close < exit_level`. Each is True on *every* day the condition holds, not only the first. They are never both True, because `entry_level >= exit_level`.
4. **Sizing:** `shares = round(risk * equity / (stop_atr * atr))`, the size at which a stop `stop_atr` ATRs below the entry would lose `risk` of `equity`.

### Running

```bash
python breakout_and_opening_range.py                     # QQQ from 2010, 55/20 channels
python breakout_and_opening_range.py --entry-window 20 --exit-window 10   # faster channels
python breakout_and_opening_range.py --ticker EQQQ.DE --equity 10000      # EUR listing, sizing in EUR
python breakout_and_opening_range.py --risk 0.005 --stop-atr 3 --rows 10
```

### Parameters

| Option | Default | Meaning |
|---|---|---|
| `--ticker` | `QQQ` | Yahoo Finance symbol |
| `--start` | `2010-01-01` | First date of price data |
| `--entry-window` | `55` | Enter when the close is above the highest high of this many previous days. At least 1. |
| `--exit-window` | `20` | Exit when the close is below the lowest low of this many previous days. At least 1. |
| `--atr-window` | `20` | Span in days of the exponential average of the true range. At least 1. |
| `--equity` | `10000` | Account size, in the same currency as the price. Must be > 0. |
| `--risk` | `0.01` | Fraction of equity lost if the stop is hit. Must be > 0. |
| `--stop-atr` | `2.0` | Stop distance below the entry, in ATRs. Must be > 0. |
| `--rows` | `5` | Rows of the table to print. At least 1. |

### Output

The last `--rows` rows of the table, rounded to 2 decimals, with columns `close`, `entry_level`, `exit_level`, `tr`, `atr`, `entry`, `exit` and `shares`. `shares` is the size for a new trade entered at that day's close. The script exits with argparse code 2 for invalid parameters, and with a message (code 1) when there is no data or the history is not longer than both channel windows.

### Known assumptions and pitfalls

- **No backtest yet.** It needs a state machine (enter on the first `entry` day while flat, exit on the first `exit` day or at the stop), returns and costs. A scratch version (100% invested while in a trade, no stop, cost 0.002, same timing as the other scripts) on QQQ from 2013-02 to 2026-11 ended at 2.26 (CAGR 6.1%, Sharpe 0.56, month-end max drawdown -19%, invested on 59% of days, about 2.5 trades a year), against 10.9 for QQQ buy and hold.
- **The stop only sizes the trade:** nothing exits at it.
- **Sizing:** `--equity` is fixed (no compounding) and in the price's currency. Nothing caps the position at 100% of equity, which matters for low-volatility assets and for Trading 212 Invest (no margin). Shares are rounded to whole numbers, although Trading 212 allows fractional shares.
- **The opening range needs intraday data,** and Yahoo serves only the last 60 days of bars shorter than 1 hour and the last 730 days of hourly bars (checked 2026-11-29). That is too little history for a backtest.

## `event_driven.py`: post-earnings drift signals (library, work in progress)

A library module with no CLI or `__main__` block, and nothing imports it. It defines one function for post-earnings announcement drift (PEAD): buy stocks whose price jumped on their earnings report, on the idea that the move continues.

### API

```python
pead_signals(prices: pd.DataFrame, market: pd.Series, earnings: pd.DataFrame, threshold: float = 0.05) -> pd.DataFrame
```

| Input | Meaning |
|---|---|
| `prices` | Daily closes, one column per ticker, with a `DatetimeIndex` |
| `market` | Daily closes of a market index on the same dates |
| `earnings` | One row per report, with columns `ticker` and `date` |
| `threshold` | Smallest abnormal return that counts as a buy signal (0.05 = 5 percentage points above the market) |

For each report whose `date` is in the price index, `abnormal = stock return - market return` on that day. This is a market-adjusted return, which assumes beta = 1. The result has one row per matched report, with columns `ticker`, `date`, `abnormal` and `signal` (`abnormal > threshold`). Reports on dates without prices are skipped silently.

```python
from event_driven import pead_signals
sig = pead_signals(prices, market, earnings)   # earnings: DataFrame with columns "ticker" and "date"
```

### Known assumptions and pitfalls

- **No data source and no backtest.** Earnings dates must come from elsewhere. The holding rule ("enter next day, hold ~40 trading days") exists only as a comment.
- **Crashes when nothing matches:** with no matched report, the internal DataFrame has no columns and the function raises `KeyError: 'abnormal'`.
- **Dates must be plain dates that match the price index.** `yf.Ticker(t).get_earnings_dates()` returns time-zone-aware timestamps such as `2026-11-02 16:00:00-05:00`, which never match, so they trigger the crash above. Normalise them first, e.g. `idx.tz_localize(None).normalize()`. That source only goes back about 5 years (AAPL's oldest row: 2021-01-27) and includes future dates with empty EPS.
- **Report timing:** for reports released after the close (16:00 timestamps), the price reaction comes on the next trading day, but the function measures the report day itself. Shift those reports one trading day forward.
- A ticker missing from `prices` raises `KeyError`. Only the price reaction is used, not the EPS surprise, and there is no short side.

## `risk_managament.py`: pre-trade safety checks (library)

The filename is misspelled ("managament"), so import it as `risk_managament`. It is not a strategy and nothing uses it: it is a guard to call before sending each order from a future live trading bot.

### API

```python
safe_to_trade(order_value, day_pnl_pct, killswitch_file="STOP", max_position_eur=2000, max_daily_loss=-0.02) -> bool
```

`order_value` is the order size in EUR (the sign is ignored, so sells are checked too), and `day_pnl_pct` is today's P&L as a fraction (-0.02 = -2%). The defaults come from the module constants `MAX_POSITION_EUR = 2_000` and `MAX_DAILY_LOSS = -0.02`. The checks run in this order, and the first one that fails returns `False`:

1. **Kill switch:** a file named `STOP` exists in the current working directory.
2. **Order size:** `|order_value| > max_position_eur`.
3. **Daily loss limit:** `day_pnl_pct <= max_daily_loss`, so exactly -2% already stops trading.

```python
from risk_managament import safe_to_trade
safe_to_trade(1500, -0.01)   # True
safe_to_trade(2500, 0.0)     # False: order too large (logged)
```

### Known assumptions and pitfalls

- **Import side effect:** the module calls `logging.basicConfig(filename="bot.log", level=logging.INFO)`, which creates an empty `bot.log` in the current working directory as soon as it is imported. If logging was configured earlier in the process, the call does nothing and no messages reach `bot.log`.
- **The log is a weak audit trail:** it records only refusals (allowed orders are not logged), and the lines have no timestamps (`WARNING:root:kill switch active`).
- **`max_daily_loss` must be negative.** Passing `0.02` refuses every day with P&L at or below +2%, including -1% and +1% days.
- `STOP` and `bot.log` are relative to the working directory, not to the script's folder. Amounts are in EUR, while the backtests on US tickers are in USD.

## `backtesting/backtest_pair_trading.py`: Chan's GLD/GDX pair trading backtest

A Python version of Example 3.6 in Ernest P. Chan, *Quantitative Trading* (2008), pages 55–59. It is a script with an argparse CLI and a `main()` under `if __name__ == "__main__":`. Unlike `pairs_trading.py` it runs a full backtest, but it has no cointegration test and uses fixed (not rolling) z-score statistics. Needs `matplotlib`. It does not use `stats.py`. It was renamed from `chan_example_3_6.py`, a name that the chart file still uses. Functions: `read_chan_file(path)`, `find_local_file(ticker)`, `load_prices(ticker_a, ticker_b, start, end)`, `sharpe(daily_pnl)`, `backtest(prices, entry_z, exit_z, train_days, cost) -> dict`, `lookahead_check(prices, entry_z, exit_z, cutoff, train_days) -> bool`, `plot_results(...)`, `parse_entry_exit(text)`, `parse_args()`, `main()`. Every argument after the required ones defaults to the module constants, so `load_prices()` and `backtest(prices, 2, 1)` reproduce the book setup when imported.

### Strategy

1. **Prices:** if both `<TICKER>.xls`, `.xlsx` or `.csv` files are next to the script, read them (dates in the first column, adjusted close in the last); otherwise download from Yahoo with `auto_adjust=True`. Keep the days on which both legs have a price, within `[start, end)`.
2. **Split:** the first `train_days` rows are the training set, the rest the test set.
3. **Hedge ratio:** OLS of leg a on leg b **without an intercept**, training set only: `Σ(a·b) / Σ(b²)`.
4. **Spread and z-score:** `spread = a - hedge_ratio * b`, `z = (spread - mean) / std`, with the mean and standard deviation (ddof=1) of the training set, fixed for all days.
5. **Positions, in dollars per leg:** `z <= -entry` → +$1 of a and -$1 of b; `z >= entry` → -$1 of a and +$1 of b; `|z| <= exit` → flat (written last, so it wins); otherwise the previous position is carried forward (`ffill`), flat before the first signal. The legs are equal dollar amounts, not hedge-ratio shares.
6. **P&L:** `Σ positions.shift(1) * pct_change` over both legs, minus `cost * Σ|Δpositions|`. Sharpe = `√252 * mean / std` of the daily P&L, computed on the training set (skipping its first, NaN, day) and on the test set separately. The chart's cumulative P&L is a sum, not compounded.
7. **Look-ahead check:** rerun on the data without the last `lookahead_cutoff` days and compare the positions on the shared days with `.equals`.

### Running

```bash
python backtesting/backtest_pair_trading.py                                   # Chan's setup: GLD/GDX, 2006-05-23 to 2007-12-31
python backtesting/backtest_pair_trading.py --params 2,1 1,0.5 1.5,0.5 --cost 0.0005
python backtesting/backtest_pair_trading.py --ticker-a XOM --ticker-b CVX --start 2015-01-01 --end 2020-01-01
python backtesting/backtest_pair_trading.py -h
```

### Parameters

| Option | Default | Meaning |
|---|---|---|
| `--ticker-a` | `GLD` | First leg, the y of the regression. Uppercased. |
| `--ticker-b` | `GDX` | Second leg, the hedge. Must differ from `--ticker-a`. |
| `--start` | `2006-05-23` | First date of price data (also applied to local files). |
| `--end` | `2008-01-01` | End date, exclusive. Must be after `--start`. |
| `--train-days` | `252` | Trading days in the training set. At least 2. |
| `--params` | `2,1 1,0.5` | One or more `ENTRY,EXIT` z-score pairs, each with `0 <= exit < entry`. Repeated pairs are dropped. The first pair is charted. |
| `--cost` | `0.0` | One-way cost per dollar traded (0.0005 = 5 bp). Must be >= 0. A reversal costs 4× (2 per leg). |
| `--lookahead-cutoff` | `60` | Days removed in the look-ahead check. At least 1. |

### Output

Printed: the data period and split date, the hedge ratio, the average dollar value of `hedge_ratio` shares of b per share of a, then one row per parameter pair with `Entry`, `Exit`, `Trades` (days on which the position changed: an entry, exit or reversal each count 1), `Sharpe train`, `Sharpe test` and `Look-ahead bias` (`none found` / `FOUND`). The book's numbers are printed only when the tickers, dates and `--train-days` are the defaults. Then a 3-panel chart (spread, z-score with the bands, cumulative P&L, with a line at the split) is saved to `backtesting/chan_example_3_6.png`, overwriting it, and shown with `plt.show()`, which blocks until the window is closed. Exit code 2 for invalid options, 1 (with a message) when Yahoo returns no data for a ticker or there are not more than `train_days + lookahead_cutoff` days.

Defaults with Yahoo data (checked 2026-12-09): 405 days, test set from 2007-05-24, hedge ratio 1.9164 (book: 1.6766), 1.92 GDX shares worth 0.99× one GLD share. Entry 2 / exit 1: 14 trades, Sharpe 2.33 train / 0.93 test (book 2.3 / 1.5). Entry 1 / exit 0.5: 40 trades, 2.87 / 1.39 (book 2.9 / 2.1). With `--cost 0.0005`: 2.28 / 0.85 and 2.73 / 1.28.

### Known assumptions and pitfalls

- **Yahoo's adjusted history differs from Chan's 2007 files** (dividends paid since then are adjusted back into old prices), so the hedge ratio is higher. The training Sharpe matches the book, but the test Sharpe is lower.
- **Short, drifting test set:** 153 days. The spread's mean was 1.69 in the test set against 0.05 in training (std 2.98 against 1.95), z reached 4.6, and the short opened on 2007-12-04 is still open at the end. The fixed training statistics go stale.
- **The first day's position is free and uncounted:** z was 2.36 on 2006-05-23, so the default run starts short, but `positions.diff()` is NaN on row 0, so that entry pays no cost and is not in `Trades`.
- **The training Sharpe is in-sample** (hedge ratio, mean and std are fitted on the same days). Only the test Sharpe is out of sample, and choosing `--params` by test Sharpe makes it in-sample too.
- **The look-ahead check is narrow:** it only shows that later data does not change earlier positions. It cannot catch the timing assumption shared with the other scripts (signal from the close of day t, traded at that same close).
- **Equal dollars per leg:** P&L is per $1 long plus $1 short ($2 gross). Sharpe does not depend on that scale. Cash and short proceeds earn 0%, and borrow costs are ignored.
- **Fixed stake, reset daily, never compounded:** every trade uses ±$1 per leg, whatever earlier trades made, and P&L is summed (`cumsum`), so the curve starts at 0, not 1. Because each day's P&L is `±1 × return`, the model rebalances each leg back to exactly $1 at every close of an open trade, for free. Real trades keep their share counts, so each leg's dollar value drifts (on 2006-05-25 the model earns +0.0394 against about +0.0379 without top-ups).
- **Return depends on the capital base:** the default run's +0.282 is 28% of one $1 leg over 1.6 years, 14% of the $2 gross, or about 19% of ~$1.5 (cash for the long plus 50% short margin). Only the test part (+0.085 in about 7 months, about 14% a year on $1, 7% on $2) is out of sample. When the user asks "how much did it make", give the base.
- **How the test works:** there is no separate test run. One pass over all days uses the hedge ratio, mean and std frozen from the training rows. Positions carry across the split (the default run happens to be flat there), and `sharpe_test` is `sharpe(pnl.iloc[train_days:])`, flat days included. Default test set: 40 of 153 days in a position, Sharpe 0.93 (1.81 counting only days in a position).
- **Needs shorting**, which Trading 212 Invest cannot do.
- **Local files must end with the adjusted close.** Current Yahoo CSVs end with `Volume`, which would be read as the price without any error.
- `MPLBACKEND=Agg python backtesting/backtest_pair_trading.py ...` saves the PNG without opening a window. From the agent's shell, also run a copy from the scratchpad, or the project's PNG is overwritten.

### Reading the chart and results on other periods (checked 2026-12-09, Yahoo data)

**Default run, entry 2 / exit 1:** the whole P&L curve comes from 8 trades. In the bottom panel, flat stretches are days without a position and each step is one trade.

| Trade | Held (P&L days) | Curve | Trade P&L |
|---|---|---|---|
| short | 2006-05-24 to 05-31 | 0 → 0.057 | +0.057 |
| short | 2006-06-13 to 06-14 | → 0.110 | +0.053 |
| long | 2006-09-05 to 09-11 | → 0.163 | +0.053 |
| long | 2006-12-01 to 12-22 | → 0.198 | +0.034 |
| none | Dec 2006 to Aug 2007 (across the split) | flat | 0 |
| short | 2007-08-15 to 09-11 | dips to 0.126 (z rose to 4.3), → 0.243 | +0.045 |
| long | 2007-11-01 | → 0.269 | +0.026 |
| short | 2007-11-27 to 11-28 | → 0.308 | +0.039 |
| short, still open | from 2007-12-05 | peak 0.325 (12-10), low 0.241 (12-19), end 0.282 | −0.026 |

- The maximum drawdown is −0.084 (2007-12-10 to 12-19), larger than the whole test profit.
- There is no stop loss.
- The final value falls from 0.282 to 0.268 at `--cost 0.0005` and to 0.226 at 0.002.

**Unseen 2008–2009** (`--end 2010-01-01`, same first-year training set): every pair tested (1.5/1, 2/1, 1/0.5, 1.5/0.5, 2/0.5) had a Sharpe of only 0.08–0.14 over 2008–09. 1.5/1, the best pair on the default test set (2.99), got 0.13. Several pairs never changed position: a trade opened in 2007 stayed open for two years, because the spread drifted away from the frozen training mean.

**2023–2025** (`--start 2023-01-01 --end 2026-01-01`): 752 days. `--train-days 252` puts the test set at 2024-01-04 to 2025-12-31 (500 days); `--train-days 502` puts it at 2025-01-02 to 2025-12-31 (250 days). Prefer 502 (two-thirds training, one-third test).
- With 502, every pair in the sweep lost money on the test year (test Sharpe −0.13 to −1.41). The best on training, 1/0.5 (1.53), got −0.27.
- With 252, the best on training, 1/0.5 (2.66), got 0.57, and the other pairs got −0.22 to 0.57.

The likely cause is the gold rally of 2024–25, in which the miners moved more than gold and the frozen fit stopped matching.

**Conclusion so far:** the fixed-statistics version works in Chan's period but not later. Threshold choice matters much less than refitting the hedge ratio and z-score statistics (rolling or walk-forward), which is the next thing to build. Offered to the user on 2026-12-09, not started.

### `backtesting/sweep_thresholds.py`

A script with an argparse CLI and a `main()` under `if __name__ == "__main__":`. It imports `backtest_pair_trading as ce` (Python finds it because the script's own folder is on the import path, so it runs from any directory). It loads the prices once with `ce.load_prices()`, then calls `ce.backtest()` for every entry × exit pair, skipping pairs with exit >= entry, and prints:
- the full table (`entry`, `exit`, `trades`, `sharpe_train`, `sharpe_test`);
- training and test Sharpe grids (rows = entry, columns = exit);
- the best pair by **training** Sharpe, next to its test Sharpe.

`np.errstate` silences the 0/0 warning when a pair never trades in a period, which shows as `NaN`. It does not run the look-ahead check or draw a chart.

```bash
python backtesting/sweep_thresholds.py                                   # original grid: entries 1 1.5 2 2.5 3, exits 0 0.5 1
python backtesting/sweep_thresholds.py --entries 1 1.5 2 --exits 0 0.5 --cost 0.0005
```

| Option | Default | Meaning |
|---|---|---|
| `--entries` | `1 1.5 2 2.5 3` | Entry thresholds to try. Duplicates dropped, sorted. >= 0. |
| `--exits` | `0 0.5 1` | Exit thresholds to try. >= 0. At least one must be below an entry. |
| `--ticker-a`, `--ticker-b`, `--start`, `--end`, `--train-days`, `--cost` | as in `backtest_pair_trading.py` | Passed to `load_prices()` and `backtest()` |

Exit code 2 for invalid options, 1 when there are not more than `train_days + 1` days.

Defaults with Yahoo data (checked 2026-12-09): 14 pairs. The best on training, entry 1 / exit 0.5 (train 2.87), got test 1.39. The best on test, entry 1.5 / exit 1 (test 2.99), had train 2.38. Entry 3 never trades in the training set (z peaked at 2.59 there), so its training Sharpe is `NaN`. Exit 0 closes only on a flip to the other side or when z is exactly 0, so those rows have few trades. Test Sharpe ranks very differently from training Sharpe, and each test value rests on a handful of trades, so the test grid is noise-prone. Never pick parameters from it: choosing by test Sharpe makes the test in-sample, and the maximum of 14 noisy values is biased upwards (1.5/1 fell from 2.99 to 0.13 on 2008–09). Choose a region that is good on training (here entries 1–2 with exits 0.5–1, training Sharpe 2.3–2.9), and look at the test result once as a pass/fail check.

**Same run in the main script:** the shared options (`--ticker-a`, `--ticker-b`, `--start`, `--end`, `--train-days`, `--cost`) mean the same and give the same Sharpe values. The grid has to be listed as `--params` pairs, and only the first pair is charted:

```bash
python backtesting/backtest_pair_trading.py --start 2023-01-01 --end 2026-01-01 --train-days 502 \
  --params 1,0 1,0.5 1.5,0 1.5,0.5 1.5,1 2,0 2,0.5 2,1 2.5,0 2.5,0.5 2.5,1 3,0 3,0.5 3,1
```

## Comparing strategies

The printed outputs cannot be compared with each other as they stand:

- **Different outputs:** final equity and Sharpe (trend), the tail of a monthly equity curve (cross-sectional), final equity and a half-life (mean reversion), a p-value (pairs), a signal table (breakout). None calls `stats.py` or prints a buy-and-hold benchmark, the time in the market, a trade count, or the position to hold now (the breakout table comes closest).
- **Different defaults:** the assets (SPY, the sector ETFs, KO/PEP, QQQ) and start dates (2005, 2012, 2018, 2010) all differ.
- **Only `cross_sectional_momentum.py` and `backtesting/backtest_pair_trading.py` have `--end`,** so the other scripts cannot hold out recent data for an out-of-sample test from the command line. The GLD/GDX backtest is the only one with a built-in training/test split.
- **Cash earns 0% everywhere,** which penalises strategies that are often flat.

Baseline with default parameters over a common window, 2013-02 to 2026-11 (166 months, from monthly returns). It was checked on 2026-11-29 with a scratch harness that reproduced the scripts' printed numbers.

| Strategy | Final (1 →) | CAGR | Sharpe | Max DD (month-end) | Invested |
|---|---|---|---|---|---|
| SPY buy and hold | 6.14 | 14.0% | 1.00 | -23.9% | 100% |
| QQQ buy and hold | 10.90 | 18.8% | 1.07 | -32.6% | 100% |
| Trend, SPY | 3.27 | 8.9% | 0.82 | -14.5% | 89% of days, average weight 0.84 |
| Cross-sectional, top 3 sectors | 5.08 | 12.5% | 0.92 | -16.1% | 100% |
| Equal-weight sectors (`--top-n 11`) | 5.03 | 12.4% | 0.93 | -22.6% | 100% |
| Mean reversion, SPY | 1.25 | 1.6% | 0.36 | -15.9% | 15% of days |
| Breakout 55/20, QQQ (scratch backtest) | 2.26 | 6.1% | 0.56 | -18.5% | 59% of days |

Daily drawdowns are deeper (SPY -33.7%, trend -21.7%). Over each script's full default period, `stats()` gives trend CAGR 7.5%, Sharpe 0.64 and MaxDD -22% (2006–2026), against 10.6%, 0.63 and -55% for SPY buy and hold (2005–2026). Trend following's edge is the smaller crash, not the return.

**Calibration overfits easily.** On small grids, the best in-sample parameters did poorly out of sample, while the defaults held up:

| Grid | In-sample / out-of-sample | Best in-sample: rank out of sample | Default: rank out of sample |
|---|---|---|---|
| Trend: lookback × skip, 10 combinations | 2007–2015 / 2016–2026 | 9 of 10 | 4 of 10 |
| Mean reversion: entry × exit, 25 | 2006–2015 / 2016–2026 | 18 of 25 | 5 of 25 |
| Cross-sectional: lookback × skip × top-n, 32 | 2013-02–2019 / 2020–2026 | 26 of 32 | 5 of 32 |

When calibrating, hold out recent data, keep the grid small and log every run, and prefer a region of good parameters over the single best cell.

## Explaining a script

When asked to explain a script (e.g. "Explain this script <script_name>"), answer like this:

1. **Purpose:** analyze `<script_name>.py` and say what it does (the name should indicate it).
2. **Inputs:** list every input parameter. If any are hardcoded, first ask the user whether to modify the script so they can be passed in, keeping the current values as defaults (see "Ask before changing a script" under Conventions). Change the script only if the user confirms; otherwise list the hardcoded values as they are and continue.
3. **Outputs:** list every output parameter.
4. **Parameters:** prompt the user if he knows the parameter, and if not follow the steps in 5.
5. **For each input and output parameter,** explain in detail:
   - what it is
   - how it is calculated (for inputs: how it is used in the calculations)
   - how it affects other relevant parameters, including how inputs change the outputs
6. **Examples:** give illustrative examples wherever possible.

## Conventions

- **Ask before changing a script.** Whenever an instruction in this file means a Python file has to change (for example step 2 of "Explaining a script", or fixing a known problem listed above, such as the import in `backtesting/sweep_thresholds.py`), do not edit it straight away. First tell the user which file would change, what would change and why, then ask them to confirm, and wait for the answer. Edit the file only after they say yes; if they say no, carry on without the change. A change the user asked for directly in their own message counts as already confirmed.
- The existing code puts a short trailing comment on every line explaining what it does. Follow that style when editing any of the Python files.
- The user works on Windows and opens the project through WSL (Kali Linux) at `\\wsl.localhost\kali-linux\home\jozeknozek\financije`.
