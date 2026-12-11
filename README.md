# financije

Personal Python scripts for backtesting trading strategies on free Yahoo Finance data.

| File | What it does | Type |
|---|---|---|
| `trend_follow_time_series.py` | Time-series momentum (trend following) with volatility targeting | CLI script |
| `cross_sectional_momentum.py` | Monthly relative-strength rotation across a set of ETFs | CLI script |
| `mean_reversion.py` | RSI mean-reversion with a 200-day trend filter, plus a half-life estimate | CLI script |
| `pairs_trading.py` | Cointegration test and spread z-score signals for a pair of assets, KO/PEP by default (work in progress) | CLI script |
| `breakout_and_opening_range.py` | Donchian channel breakout signals (55-day high entry, 20-day low exit) with ATR position sizing; the opening-range part is not written yet (work in progress) | CLI script |
| `stats.py` | `stats(equity)` function: CAGR, Sharpe, Sortino, max drawdown | Library, not run directly |
| `backtesting/backtest_pair_trading.py` | Chan's Example 3.6: GLD/GDX pair trading backtest with a training/test split and a look-ahead check | CLI script |
| `backtesting/sweep_thresholds.py` | Entry/exit threshold grid for the GLD/GDX backtest | CLI script |

All scripts run in **WSL (Kali Linux)**, inside the project's Python virtual environment.

---

## 1. One-time setup

Skip this section if the `.venv` folder already exists in the project. It was created on 2026-11-29.

### Step 1: Open a Kali terminal in the project folder

From Windows, open the **Kali Linux** app (or run `wsl -d kali-linux` in PowerShell), then:

```bash
cd ~/financije
```

From Windows Explorer, the same folder is `\\wsl.localhost\kali-linux\home\jozeknozek\financije`.

### Step 2: Install the venv tool (system package)

Kali's Python does not include virtual-environment support by default:

```bash
sudo apt update
sudo apt install python3.13-venv
```

Check your Python version with `python3 --version`. If it isn't 3.13, change the package name to match (e.g. `python3.14-venv`).

### Step 3: Create the virtual environment

```bash
python3 -m venv .venv
```

This creates a private copy of Python in `~/financije/.venv`. Packages installed there do not touch the system Python. That matters because Kali blocks system-wide `pip install` (PEP 668, "externally-managed-environment" error).

### Step 4: Install the Python packages

```bash
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -r requirements.txt
```

`requirements.txt` lists every package below, plus `openpyxl` for local `.xlsx` price files.

| Package | Needed by |
|---|---|
| `numpy` | `stats.py`, `trend_follow_time_series.py`, `pairs_trading.py`, `backtesting/backtest_pair_trading.py` |
| `pandas` | all scripts (>= 2.2 required) |
| `yfinance` | all backtest scripts (downloads prices, needs internet) |
| `statsmodels` | `mean_reversion.py`, `pairs_trading.py` |
| `matplotlib` | `backtesting/backtest_pair_trading.py` (chart) |
| `xlrd` | `backtesting/backtest_pair_trading.py`, only to read Chan's `.xls` files (`.xlsx` files need `openpyxl`) |

### Step 5: Check the installation

```bash
.venv/bin/python -c "import numpy, pandas, yfinance, statsmodels; print('OK')"
```

It should print `OK`. Versions tested: numpy 2.5.5, pandas 3.1.1, yfinance 1.8.0, statsmodels 0.15.0.

---

## 2. Running a script (every time)

### Step 1: Go to the project folder

```bash
cd ~/financije
```

### Step 2: Activate the virtual environment

```bash
source .venv/bin/activate
```

Your prompt now starts with `(.venv)`. From now on, `python` means the venv's Python, which has all the packages. You only need to do this once per terminal window.

> **Do not skip this step.** Without it, `python3 script.py` uses the system Python and fails with
> `ModuleNotFoundError: No module named 'numpy'`.
>
> Alternative without activating: call the venv's Python directly, e.g. `.venv/bin/python trend_follow_time_series.py`.

### Step 3: Run a script

```bash
python trend_follow_time_series.py
```

Each script downloads prices from Yahoo Finance first, so it needs internet and takes a few seconds.

To see every option a script accepts:

```bash
python trend_follow_time_series.py -h
```

### Step 4: Pass your own parameters (optional)

Every option has a default, so you only pass the ones you want to change:

```bash
python trend_follow_time_series.py --ticker SXR8.DE --start 2011-01-01 --cost 0.001
```

### Step 5: Deactivate when finished (optional)

```bash
deactivate
```

Closing the terminal does the same.

---

## 3. The scripts

### `trend_follow_time_series.py`: trend following

Holds the asset when its ~12-month return (skipping the last month) is positive and holds cash otherwise. Position size is scaled to a target volatility.

```bash
python trend_follow_time_series.py                       # defaults: SPY from 2005
python trend_follow_time_series.py --ticker SXR8.DE --start 2011-01-01
python trend_follow_time_series.py --lookback 126 --skip 0 --target-vol 0.10
python trend_follow_time_series.py --allow-short         # short in downtrends instead of cash
```

Options: `--ticker`, `--start`, `--lookback`, `--skip`, `--vol-window`, `--target-vol`, `--max-leverage`, `--cost`, `--allow-short`.

**Output:** one line with the final equity (growth of 1 unit) and the Sharpe ratio after costs:

```
4.543680464171919 0.6439021989007659
```

That means 1 unit became 4.54 (+354%), with a Sharpe ratio of 0.64.

### `cross_sectional_momentum.py`: sector rotation

Each month, ranks the ETFs by their 12-1 month return and holds the top N equally weighted.

```bash
python cross_sectional_momentum.py                       # 11 SPDR sector ETFs, top 3
python cross_sectional_momentum.py --lookback 6 --top-n 2 --cost 0.001
python cross_sectional_momentum.py --tickers XLK,XLE,XLV,XLU --top-n 1 --start 2015-01-01 --end 2025-01-01
python cross_sectional_momentum.py --top-n 11            # benchmark: hold all equally
```

Options: `--tickers`, `--start`, `--end`, `--lookback`, `--skip`, `--top-n`, `--cost`, `--rows`.

**Output:** the last `--rows` months of the equity curve. The last row can be a partial month:

```
2026-10-30    5.503805
2026-11-27    5.080517
```

### `mean_reversion.py`: RSI mean reversion

Buys when the short-term RSI is oversold (below `--entry`) while the price is above its long-term moving average. Sells when RSI rises above `--exit`.

```bash
python mean_reversion.py                                 # SPY, RSI(2), entry 10, exit 70
python mean_reversion.py --ticker QQQ --entry 5 --exit 60
python mean_reversion.py --rsi-period 3 --trend-window 100 --cost 0.001
```

Options: `--ticker`, `--start`, `--rsi-period`, `--entry`, `--exit`, `--trend-window`, `--cost`, `--halflife-window`.

**Output:** two lines. The first is the final equity of the strategy. The second is the estimated half-life of price deviations from their rolling mean, i.e. how many days a deviation takes to shrink by half:

```
1.4390442001906822
half-life (days): 7.0942314287077775
```

### `pairs_trading.py`: KO/PEP pairs (work in progress)

Tests whether the log prices of two assets (Coca-Cola and PepsiCo by default) are cointegrated over a formation window (2018–2021 by default). It then fits the hedge ratio on that window and builds a rolling z-score of their spread. It does not run a backtest yet: the entry/exit signals are computed but not used.

```bash
python pairs_trading.py                                  # KO/PEP, formation 2018-2021
python pairs_trading.py --ticker-a XOM --ticker-b CVX --start 2015-01-01 --formation-end 2019-12-31
python pairs_trading.py --z-window 20 --entry 1.5 --exit 0.25
```

Options: `--ticker-a`, `--ticker-b`, `--start`, `--formation-end`, `--z-window`, `--entry`, `--exit`.

**Output:** the cointegration p-value. Below 0.05 suggests a tradable pair:

```
cointegration p-value: 0.09946559431564928
```

### `breakout_and_opening_range.py`: Donchian breakout (work in progress)

Computes Turtle-style breakout signals on daily bars. It signals entry when the close is above the highest high of the previous 55 days, and exit when the close is below the lowest low of the previous 20 days. It also sizes a position so that a stop 2 ATRs away would lose 1% of the account. It does not run a backtest yet: there are no positions or returns. Despite the name, the opening-range (intraday) part is not written yet.

```bash
python breakout_and_opening_range.py                     # QQQ from 2010, 55/20 channels
python breakout_and_opening_range.py --entry-window 20 --exit-window 10   # faster channels
python breakout_and_opening_range.py --ticker EQQQ.DE --equity 10000      # EUR listing, sizing in EUR
python breakout_and_opening_range.py --risk 0.005 --stop-atr 3 --rows 10
```

Options: `--ticker`, `--start`, `--entry-window`, `--exit-window`, `--atr-window`, `--equity`, `--risk`, `--stop-atr`, `--rows`.

**Output:** the last `--rows` days of the signal table. `entry`/`exit` are True on every day the condition holds, not only the first. `shares` is the size for a new trade entered at that day's close:

```
             close  entry_level  exit_level     tr    atr  entry   exit  shares
2026-11-27  650.99       762.86      606.23  17.41  22.78  False  False     2.0
```

`--equity` must be in the same currency as the price (USD for QQQ).

### `stats.py`: performance metrics (library)

Not a script: `python stats.py` does nothing. Import it from Python with the venv active:

```python
import pandas as pd
from stats import stats

equity = pd.Series([1.00, 1.01, 0.99, 1.03, 1.05])   # one value per trading day
print(stats(equity))   # {'CAGR': ..., 'Sharpe': ..., 'Sortino': ..., 'MaxDD': ...}
```

Use it only with **daily** equity curves. It assumes 252 trading days per year, so do not pass the monthly curve from `cross_sectional_momentum.py`.

### `backtesting/backtest_pair_trading.py`: GLD/GDX pair trading (Chan, Example 3.6)

A Python version of Example 3.6 in Ernest Chan's *Quantitative Trading*. It fits a hedge ratio between GLD (gold) and GDX (gold miners) on the first 252 days (training set). It then buys the spread `GLD - hedge_ratio × GDX` when its z-score is at or below -2, shorts it at +2 or above, and closes at |z| ≤ 1. Finally it reports the Sharpe ratio separately on the training set and on the remaining days (test set). It also checks that the backtest does not peek at future data. If Chan's `GLD.xls` and `GDX.xls` are in the `backtesting` folder, it uses them; otherwise it downloads the same period from Yahoo.

```bash
python backtesting/backtest_pair_trading.py                                   # Chan's setup
python backtesting/backtest_pair_trading.py --params 2,1 1,0.5 1.5,0.5 --cost 0.0005
python backtesting/backtest_pair_trading.py --ticker-a XOM --ticker-b CVX --start 2015-01-01 --end 2020-01-01
```

Options: `--ticker-a`, `--ticker-b`, `--start`, `--end`, `--train-days`, `--params` (one or more `entry,exit` pairs), `--cost`, `--lookahead-cutoff`.

**Output:** the hedge ratio and one row per `entry,exit` pair:

```
Hedge ratio: 1.9164 shares of GDX per share of GLD (book: 1.6766 with Chan's files; today's Yahoo prices give a higher number)
 Entry   Exit  Trades  Sharpe train  Sharpe test  Look-ahead bias
   2.0    1.0      14          2.33         0.93       none found
   1.0    0.5      40          2.87         1.39       none found
```

It then saves a chart to `backtesting/chan_example_3_6.png` (overwriting it) and opens it in a window. The script ends when you close the window. Both trade directions short one ETF, which Trading 212 Invest cannot do.

### `backtesting/sweep_thresholds.py`: threshold sweep for the GLD/GDX backtest

Runs the backtest above for every combination of entry and exit thresholds, and prints training and test Sharpe ratios side by side (Chan's "sensitivity analysis"). Keep it in the same folder as `backtest_pair_trading.py`.

```bash
python backtesting/sweep_thresholds.py                                   # entries 1 1.5 2 2.5 3, exits 0 0.5 1
python backtesting/sweep_thresholds.py --entries 1 1.5 2 --exits 0 0.5 --cost 0.0005
```

Options: `--entries`, `--exits`, `--ticker-a`, `--ticker-b`, `--start`, `--end`, `--train-days`, `--cost`.

**Output:** a table of every pair, a grid of training Sharpe and a grid of test Sharpe (rows = entry, columns = exit), and the best pair chosen on the training set together with its test Sharpe:

```
Best on the training set: entry 1.0, exit 0.5 -> train 2.87, test 1.39
```

Choose parameters from the training grid only. The test grid shows how the choice would have held up.

---

## 4. Running from VS Code

1. Open the folder in VS Code through WSL: in a Kali terminal, run `cd ~/financije && code .`
   (or use **WSL: Connect to WSL** in Windows VS Code, then **File → Open Folder**).
2. Press `Ctrl+Shift+P`, choose **Python: Select Interpreter**, and pick `./.venv/bin/python`.
3. The ▶ Run button and new integrated terminals now use the venv automatically.
   To pass options, run the script from the integrated terminal (e.g. `python mean_reversion.py --entry 5`).

---

## 5. Troubleshooting

| Problem | Cause and fix |
|---|---|
| `ModuleNotFoundError: No module named 'numpy'` (or `pandas`, `yfinance`, `statsmodels`) | The venv is not active. Run `source .venv/bin/activate`, or use `.venv/bin/python`. If a package is really missing, run `pip install <name>` with the venv active. |
| `error: externally-managed-environment` | You ran `pip install` outside the venv. Activate it first. |
| `The virtual environment was not created successfully because ensurepip is not available` | Run `sudo apt install python3.13-venv`, delete the half-made folder with `rm -rf .venv`, and redo setup step 3. |
| `possibly delisted; no price data found` | Wrong symbol, **or** a network problem / Yahoo rate limit. Check your internet and rerun before changing the ticker. UCITS ETFs need an exchange suffix, e.g. `SXR8.DE`. |
| `Not enough price data ...` | The history after `--start` is shorter than the warm-up window. Use an earlier `--start` or a shorter lookback/window. |
| `error: argument ...` / `must be ...` (exit code 2) | An invalid option value. Run the script with `-h` to see the allowed values. |
| `TypeError: download() got an unexpected keyword argument 'multi_level_index'` | yfinance is too old. Run `pip install --upgrade yfinance`. |

---

## 6. Notes on interpreting results

- Returns are in the **asset's own currency** (USD for SPY, the sector ETFs and GLD/GDX), with no FX conversion.
- US-listed ETFs such as SPY are generally **not buyable by EU retail investors** (PRIIPs). UCITS listings such as `SXR8.DE` match what can actually be traded on Trading 212.
- Cash earns 0% in every backtest, and costs are a flat fraction of turnover (`--cost`).
- Past backtest performance does not predict future returns.
