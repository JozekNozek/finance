# The `financije` scripts explained from scratch

A beginner's guide to every Python file in this project: what each one does, every input and output, the variables that matter, and every calculation, with worked examples.

**No previous knowledge is assumed.** Every finance, statistics and Python term is explained where it first appears, and the [glossary](#glossary) at the end lists them all. The small worked examples use made-up numbers, chosen so you can check them with a calculator; each one was verified by running the scripts' own formulas. The real-data examples come from running every script on 2026-12-12, with Yahoo Finance prices up to 2026-12-11. A few results come from `CLAUDE.md`, the project's technical notes, and say so. When you rerun a script you will get slightly different numbers, because new days are added and Yahoo sometimes revises old prices.

<a id="contents"></a>
## Contents

- [1. Foundations: the ideas every script uses](#ch1)
  - [1.1 What a backtest is](#s1-1)
  - [1.2 Market data: tickers, funds and prices](#s1-2)
  - [1.3 pandas in ten minutes](#s1-3)
  - [1.4 Returns, compounding and the equity curve](#s1-4)
  - [1.5 Positions: long, short, cash, weight and leverage](#s1-5)
  - [1.6 Signals, timing and look-ahead bias](#s1-6)
  - [1.7 Trading costs and turnover](#s1-7)
  - [1.8 Average, standard deviation and volatility](#s1-8)
  - [1.9 Judging results](#s1-9)
  - [1.10 Parameters, overfitting and out-of-sample tests](#s1-10)
  - [1.11 Running a script](#s1-11)
- [2. `stats.py`: the report card of an equity curve](#ch2)
  - [2.1 The idea](#s2-1)
  - [2.2 The code and how to use it](#s2-2)
  - [2.3 Input](#s2-3)
  - [2.4 Output](#s2-4)
  - [2.5 The calculation, step by step](#s2-5)
  - [2.6 Real example: the trend strategy against SPY](#s2-6)
  - [2.7 Pitfalls](#s2-7)
- [3. `trend_follow_time_series.py`: trend following with volatility targeting](#ch3)
  - [3.1 The idea](#s3-1)
  - [3.2 How to run it](#s3-2)
  - [3.3 Inputs](#s3-3)
  - [3.4 Values written into the code](#s3-4)
  - [3.5 The calculation, step by step](#s3-5)
  - [3.6 Variables](#s3-6)
  - [3.7 Output](#s3-7)
  - [3.8 How the inputs move the outputs](#s3-8)
  - [3.9 Pitfalls](#s3-9)
- [4. `cross_sectional_momentum.py`: monthly sector rotation](#ch4)
  - [4.1 The idea](#s4-1)
  - [4.2 How to run it](#s4-2)
  - [4.3 Inputs](#s4-3)
  - [4.4 Values written into the code](#s4-4)
  - [4.5 The calculation, step by step](#s4-5)
  - [4.6 Variables](#s4-6)
  - [4.7 Output](#s4-7)
  - [4.8 How the inputs move the outputs](#s4-8)
  - [4.9 Pitfalls](#s4-9)
- [5. `mean_reversion.py`: buying short dips in an uptrend (RSI(2))](#ch5)
  - [5.1 The idea](#s5-1)
  - [5.2 The RSI, explained](#s5-2)
  - [5.3 How to run it](#s5-3)
  - [5.4 Inputs](#s5-4)
  - [5.5 The calculation, step by step](#s5-5)
  - [5.6 Variables](#s5-6)
  - [5.7 Output](#s5-7)
  - [5.8 How the inputs move the outputs](#s5-8)
  - [5.9 Pitfalls](#s5-9)
- [6. `breakout_and_opening_range.py`: Donchian channel breakout signals (work in progress)](#ch6)
  - [6.1 The idea](#s6-1)
  - [6.2 New terms](#s6-2)
  - [6.3 How to run it](#s6-3)
  - [6.4 Inputs](#s6-4)
  - [6.5 Values written into the code](#s6-5)
  - [6.6 The calculation, step by step](#s6-6)
  - [6.7 Output](#s6-7)
  - [6.8 Variables](#s6-8)
  - [6.9 How the inputs move the outputs](#s6-9)
  - [6.10 Pitfalls and what is missing](#s6-10)
- [7. `pairs_trading.py`: is Coca-Cola tied to PepsiCo? (work in progress)](#ch7)
  - [7.1 The idea](#s7-1)
  - [7.2 New terms](#s7-2)
  - [7.3 How to run it](#s7-3)
  - [7.4 Inputs](#s7-4)
  - [7.5 Values written into the code](#s7-5)
  - [7.6 The calculation, step by step (real numbers, defaults)](#s7-6)
  - [7.7 Variables](#s7-7)
  - [7.8 Output](#s7-8)
  - [7.9 Pitfalls](#s7-9)
- [8. `backtesting/backtest_pair_trading.py`: Chan's gold pair trade (GLD/GDX)](#ch8)
  - [8.1 The idea](#s8-1)
  - [8.2 How to run it](#s8-2)
  - [8.3 Inputs](#s8-3)
  - [8.4 Values written into the code](#s8-4)
  - [8.5 The functions](#s8-5)
  - [8.6 The calculation, step by step (real numbers, defaults)](#s8-6)
  - [8.7 Output](#s8-7)
  - [8.8 Reading the chart](#s8-8)
  - [8.9 Variables: the dictionary returned by `backtest()`](#s8-9)
  - [8.10 How the inputs move the outputs](#s8-10)
  - [8.11 Pitfalls](#s8-11)
- [9. `backtesting/sweep_thresholds.py`: testing many entry/exit thresholds](#ch9)
  - [9.1 The idea](#s9-1)
  - [9.2 How to run it](#s9-2)
  - [9.3 Inputs](#s9-3)
  - [9.4 The calculation](#s9-4)
  - [9.5 Output (run of 2026-12-12, defaults)](#s9-5)
  - [9.6 Pitfalls](#s9-6)
- [10. `event_driven.py`: post-earnings drift signals (library, work in progress)](#ch10)
  - [10.1 The idea](#s10-1)
  - [10.2 How to call it](#s10-2)
  - [10.3 The calculation, with an example](#s10-3)
  - [10.4 Pitfalls](#s10-4)
- [11. `risk_managament.py`: safety checks before an order (library)](#ch11)
  - [11.1 The idea](#s11-1)
  - [11.2 How to call it](#s11-2)
  - [11.3 The calculation](#s11-3)
  - [11.4 Pitfalls](#s11-4)
- [12. Comparing the strategies](#ch12)
- [Glossary](#glossary)

The chapters are ordered so that each builds on the previous ones: read chapter 1 first. Each script chapter follows the same pattern: the idea in plain words, how to run it, the inputs, the calculation step by step, the variables, the outputs, how the inputs change the outputs, and the pitfalls.

**Conventions**

- The code works with **fractions**: 0.02 means 2%, 0.15 means 15%, -0.25 means -25%.
- The backtests start with **1 unit of money** (1 US dollar for US tickers). A final value of 4.44 means every dollar became 4.44 dollars.
- Code is shown in `monospace`. A line such as `ret = px.pct_change()` means "the variable `ret` gets the daily percentage changes of `px`". The comments after `#` are copied from the scripts.
- Section references such as "see 1.6" point to the numbered sections of this guide.

---

<a id="ch1"></a>
## 1. Foundations: the ideas every script uses

<a id="s1-1"></a>
### 1.1 What a backtest is

A **trading strategy** is a fixed set of rules that decides how much of something to own, for example: "Own the S&P 500 when its price is higher than a year ago; otherwise keep the money in cash." The rules must be precise enough for a computer to follow without any judgement.

A **backtest** applies those rules to past prices, as if you had followed them day by day, and records what would have happened to the money. It answers questions like: "If I had used this rule since 2005, how much would 1 dollar have grown to, and how bad were the worst losses along the way?" Think of it as a flight simulator: you fly through real past weather, but no real money is at risk.

What a backtest cannot do is tell the future. A rule that worked in the past can stop working, and a rule tuned to fit the past too closely usually fails later (overfitting, see 1.10).

Every complete backtest in this project follows the same six steps:

1. **Download** daily prices from Yahoo Finance.
2. **Compute a signal** from the prices, for example "the trend is up".
3. **Turn the signal into a position**: how much of the asset to hold.
4. **Shift the position by one day**, so that a decision made with today's prices only earns tomorrow's return (1.6).
5. **Strategy return** of each day = position × the asset's return − trading costs.
6. **Compound** the daily returns into an equity curve and summarise it.

<a id="s1-2"></a>
### 1.2 Market data: tickers, funds and prices

**Ticker (symbol):** a short code for something traded on an exchange: `SPY`, `QQQ`, `KO`. Yahoo adds a suffix for non-US exchanges: `SXR8.DE` is an S&P 500 fund on Xetra, the German exchange (`.DE`), priced in euros.

**Stock (share):** a small piece of ownership of one company. `KO` is Coca-Cola, `PEP` is PepsiCo.

**Index:** a number that tracks a basket of stocks. The S&P 500 tracks 500 large US companies. You cannot buy an index directly, but you can buy a fund that copies it.

**ETF (exchange-traded fund):** a fund that holds a basket of assets and trades on an exchange like a single stock. One share of `SPY` gives you a small slice of all 500 companies in the S&P 500. The ETFs used in this project:

| Ticker | What it holds | Used in |
|---|---|---|
| `SPY` | the S&P 500: 500 large US companies | trend following, mean reversion |
| `QQQ` | the Nasdaq-100: the 100 largest non-financial companies listed on the Nasdaq exchange, mostly technology | breakout |
| `XLK`, `XLF`, `XLE`, `XLV`, `XLI`, `XLY`, `XLP`, `XLU`, `XLB`, `XLRE`, `XLC` | the S&P 500 split into its 11 sectors: technology, financials, energy, health care, industrials, consumer discretionary (cars, shops, restaurants), consumer staples (food, household goods), utilities (electricity, water), materials (chemicals, mining), real estate, communication services (telecoms, media, internet) | cross-sectional momentum |
| `GLD` | physical gold kept in a vault | Chan's pair trade |
| `GDX` | shares of gold-mining companies | Chan's pair trade |

**UCITS and PRIIPs:** European rules for funds sold to private investors. US-listed ETFs such as `SPY` generally cannot be bought by EU retail investors, because PRIIPs requires a key information document that US funds do not publish. European versions exist, for example `SXR8.DE` for the S&P 500. All results in this guide are for the US tickers, in US dollars.

**Daily bar.** Yahoo provides one row per trading day with five numbers, often abbreviated **OHLCV**:

| Field | Meaning | QQQ on 2026-12-11 |
|---|---|---|
| Open | price of the first trade of the day | 633.65 |
| High | highest price during the day | 645.28 |
| Low | lowest price during the day | 631.67 |
| Close | price at the end of the day (16:00 New York time) | 640.57 |
| Volume | number of shares traded | 54,139,329 |

Most scripts use only the close. The breakout script (chapter 6) also uses the high and the low.

**Adjusted prices.** Companies pay **dividends** (cash paid to shareholders, often every quarter) and sometimes do **splits** (each share becomes two, and the price halves). Both make the raw price jump although nobody gained or lost anything. Example: a stock trades at 100 and pays a dividend of 2 per share. The next morning it opens at 98. You have not lost money (you hold 98 of stock plus 2 of cash), but a chart of raw prices shows a 2% fall. **Adjusted prices** fix this by scaling all earlier prices down, as if the dividend had been reinvested. Returns calculated from adjusted prices are **total returns**: price change plus dividends. Every script downloads with `auto_adjust=True`, so the `Close` column is already adjusted.

A side effect: past adjusted prices change slightly every time a new dividend is paid, so a 2006 price downloaded today differs from the same price downloaded in 2007. Chapter 8 shows the consequence.

**Trading days.** Exchanges are closed at weekends and on public holidays, so a year has about **252 trading days** (365 days, minus 104 weekend days, minus about 9 holidays), a month about **21** and a week **5**. All windows in the scripts are counted in trading days: "lookback 252" means one year, not 252 calendar days. The number 252 also converts daily numbers into yearly ones (1.8).

**yfinance:** the free Python package that downloads prices from Yahoo Finance. It needs internet, and it sometimes fails. Yahoo answers "possibly delisted" also for network problems and rate limits (too many requests in a short time), so rerun before assuming that a ticker is wrong.

**Currency:** every price is in the currency of its exchange (`SPY` in US dollars). No script converts currencies, so a result in USD says nothing about what a euro investor earned after exchange-rate moves.

<a id="s1-3"></a>
### 1.3 pandas in ten minutes

The scripts are written with **pandas**, a Python library for tables of numbers, and **numpy** (`np`), a library for maths on arrays of numbers. Two pandas objects appear everywhere:

- A **Series** is one column of values with labels, called the **index**. Here the index is almost always dates: one closing price per trading day.
- A **DataFrame** is a table: several Series side by side, sharing the same index. For example the closing prices of 11 ETFs, one column per ETF.

**NaN** ("not a number") is pandas' marker for a missing value. The return on the very first day is NaN because there is no previous day to compare with. Any calculation with a NaN gives NaN, and `dropna()` removes rows containing NaN.

Here is almost every pandas operation the scripts use, applied to five days of made-up prices:

| Date | `px` | `px.shift(1)` | `px.diff()` | `px.pct_change()` | `px.rolling(3).mean()` | `px.rolling(3).max()` | `px.cummax()` | `px / px.cummax() - 1` |
|---|---|---|---|---|---|---|---|---|
| Mon 2 Mar | 100 | NaN | NaN | NaN | NaN | NaN | 100 | 0 |
| Tue 3 Mar | 102 | 100 | 2 | 0.0200 | NaN | NaN | 102 | 0 |
| Wed 4 Mar | 99 | 102 | -3 | -0.0294 | 100.33 | 102 | 102 | -0.0294 |
| Thu 5 Mar | 101 | 99 | 2 | 0.0202 | 100.67 | 102 | 102 | -0.0098 |
| Fri 6 Mar | 104 | 101 | 3 | 0.0297 | 101.33 | 104 | 104 | 0 |

- **`shift(1)`** moves every value one row down, so each row sees **yesterday's** value. `shift(21)` gives the value 21 trading days earlier. The first rows become NaN. This is the most important operation in the project: it is how the scripts avoid using future information (1.6).
- **`diff()`** is today minus yesterday: `102 - 100 = 2`.
- **`pct_change()`** is today divided by yesterday, minus 1: `102 / 100 - 1 = 0.02`, a 2% rise. This is the daily **return** (1.4).
- **`rolling(3).mean()`** is the average of the last 3 values, today included: `(100 + 102 + 99) / 3 = 100.33`. The window "rolls" forward one day at a time, which is why it is called a **rolling** or **moving** average. The first 2 rows are NaN because 3 values are not available yet. `rolling(n).std()`, `.max()` and `.min()` work the same way.
- **`cummax()`** is the running maximum: the highest value seen so far. `px / px.cummax() - 1` is how far the price is below its highest point so far, the **drawdown** (chapter 2).
- **`cumprod()`** and **`cumsum()`** are the running product and the running sum. `(1 + px.pct_change()).cumprod()` gives 1.02, 0.99, 1.01, 1.04: the growth of 1 unit (1.4).

Other operations, explained in more detail where they first appear:

| Operation | What it does | Example |
|---|---|---|
| `x.clip(lower=a, upper=b)` | caps values at a floor and a ceiling | `clip(-1, 1)` turns 1.5 into 1 and -3 into -1 |
| `np.sign(x)` | +1 for positive numbers, -1 for negative, 0 for zero | `np.sign(-0.07)` is -1 |
| `x.abs()` | absolute value: drops the minus sign | -3 becomes 3 |
| `x.ewm(...).mean()` | exponentially weighted average: uses all past values, recent ones weighted more (5.2) | |
| `x.dropna()` | removes rows containing NaN | |
| `x.fillna(0)` | replaces NaN with 0 | |
| `x.ffill()` | "forward fill": replaces NaN with the last known value above it | NaN, 1, NaN, NaN, 0 becomes NaN, 1, 1, 1, 0 |
| `x.resample("ME").last()` | groups daily rows by calendar month and keeps the last value of each month (chapter 4) | |
| `x.rank(axis=1)` | ranks the values in each row (chapter 4) | |
| `x.iloc[0]`, `x.iloc[-1]` | the first row, the last row | |
| `x.mean()`, `x.std()`, `x.sum()`, `x.min()`, `x.max()` | average, standard deviation (1.8), sum, smallest, largest | |

<a id="s1-4"></a>
### 1.4 Returns, compounding and the equity curve

The **simple return** of a day is how much the price changed, as a fraction of yesterday's price:

```
return = price_today / price_yesterday - 1
```

From 100 to 102 the return is `102 / 100 - 1 = 0.02` (+2%). From 102 to 99 it is `99 / 102 - 1 = -0.0294` (-2.94%).

**Compounding.** Returns multiply, they do not add. Each day the money is multiplied by its **growth factor** `1 + return`:

- +10% followed by -10%: `1.10 × 0.90 = 0.99`. You end with a 1% **loss**, not zero.
- +50% followed by -50%: `1.50 × 0.50 = 0.75`, a 25% loss.
- After a 50% loss you need +100% to get back to where you started: `0.5 × 2 = 1`.

This asymmetry is why large losses are so damaging.

**Equity curve.** The value of an account over time. Every backtest here starts with 1 unit of money and multiplies it by each day's growth factor:

```python
equity = (1 + strat).cumprod()      # strat = the strategy's daily returns
```

Read it as "growth of 1 unit". A final equity of 4.44 means each dollar became 4.44 dollars, a total return of +344%. With the five prices of 1.3 and 1 unit fully invested, the curve is 1.02, 0.99, 1.01, 1.04.

**Log return.** `ln(price_today / price_yesterday)`, where `ln` is the natural logarithm. For small moves it is almost the same as the simple return: `ln(1.02) = 0.0198`. Its useful properties are that log returns add up over time, and that a difference between two log prices is roughly a percentage difference. Only `pairs_trading.py` (chapter 7) uses log prices.

**P&L** (profit and loss): the money gained or lost, in currency units rather than as a fraction.

<a id="s1-5"></a>
### 1.5 Positions: long, short, cash, weight and leverage

Your **position** is what you hold.

- **Long:** you own the asset and gain when its price rises.
- **Short** (short selling): you borrow shares from your broker and sell them now, planning to buy them back later and return them. You gain when the price **falls**. Example: borrow 1 share and sell it at 100, and you receive 100. If the price falls to 90, you buy it back for 90 and return it: you keep 10. If the price rises to 110, buying it back costs 110: you lose 10. A short has no upper limit on the loss, because a price has no upper limit.
- **Flat**, or **in cash:** you hold nothing. In every backtest here, cash earns 0%. That is pessimistic, since most brokers pay some interest on cash.

The **weight** is the fraction of the account in the asset:

| Weight | Meaning |
|---|---|
| 1.0 | 100% of the account invested |
| 0.7 | 70% invested, 30% in cash |
| 0 | all in cash |
| -1.0 | short an amount equal to the account |
| 1.5 | 150% invested: a third of the position is bought with borrowed money (**leverage**, also called **margin**) |

**The strategy's return on a day = weight × the asset's return** (the cash part earns 0):

- weight 0.7, asset +2%: strategy +1.4%
- weight 0.7, asset -3%: strategy -2.1%
- weight -1 (short), asset -3%: strategy +3%

**Leverage** magnifies gains and losses alike. **Trading 212 Invest**, the account type this project has in mind, allows neither shorting nor borrowing, so a real position there must have a weight between 0 and 1. That is why the default settings are **long-only** (never short) with a maximum weight of 1.

<a id="s1-6"></a>
### 1.6 Signals, timing and look-ahead bias

A **signal** is the output of a rule at a point in time, for example +1 ("the trend is up, be long") or 0 ("the trend is down, stay in cash"). It is calculated from prices up to and including that day's close.

**Look-ahead bias** means that a backtest uses information you would not have had when making the decision. It is the most common and most dangerous backtesting bug, because it makes a strategy look far better than it could ever be. An extreme example: the rule "own the asset on days when it goes up". If the backtest uses each day's signal to earn that same day's return, it earns every rise and avoids every fall, a fantastic and impossible result: you only know that a day went up once it is over.

Every script prevents this with `shift(1)`: the position held during a day is the signal from the **previous** day's close.

```python
pos = weight.shift(1)               # trade on the NEXT day: avoids look-ahead bias
```

The five prices of 1.3, with a signal that is 1 on Monday and Tuesday, 0 on Wednesday and Thursday, and 1 on Friday:

| Day | Close | Signal at the close | Position during the day (`shift(1)`) | Asset return | Strategy return |
|---|---|---|---|---|---|
| Mon | 100 | 1 | none yet | | |
| Tue | 102 | 1 | 1 | +2.00% | +2.00% |
| Wed | 99 | 0 | 1 | -2.94% | -2.94% |
| Thu | 101 | 0 | 0 | +2.02% | 0 |
| Fri | 104 | 1 | 0 | +2.97% | 0 |

Wednesday's signal says "go to cash", but it was computed from Wednesday's close, after the fall had already happened. So the strategy suffers Wednesday's -2.94% and is in cash from Thursday. Without the shift, the backtest would have dodged Wednesday's fall, which is impossible in reality.

**One optimistic assumption remains in every script:** the trade happens exactly at the closing price that produced the signal. In reality you see the close at 16:00 New York time and can trade at the earliest just before it (guessing it) or at the next day's open, at a slightly different price.

**Warm-up period.** An indicator such as "the return over the last 252 days" needs 252 days of history before its first value exists. The first part of the downloaded data is only used to compute indicators, and the results start after it. Example: the trend script downloads SPY from 2005-01-03, but its first strategy return is on 2006-01-05.

<a id="s1-7"></a>
### 1.7 Trading costs and turnover

Every trade costs something:

- **Commission:** a fee per trade charged by the broker (zero at many modern brokers).
- **Currency conversion (FX) fee:** a fee for exchanging euros into dollars to buy a US asset.
- **Bid-ask spread:** at any moment there are two prices: the **ask**, the lowest price at which someone will sell to you, and the **bid**, the highest price at which someone will buy from you. If the bid is 99.99 and the ask 100.01, buying and immediately selling loses 0.02 per share.
- **Slippage:** the price moves while your order is being filled.

The scripts combine all of these into one number, `--cost`: a fraction of the money traded. The default is `0.002` = 0.2%, meant to cover a currency fee and the spread. Costs are often quoted in **basis points (bp)**: 1 bp = 0.01% = 0.0001, so 0.2% = 20 bp and 0.0005 = 5 bp.

**Turnover** is how much of the account changes hands: the absolute change in the weight.

| Weight before | Weight after | Turnover | Cost at 0.2% (fraction of the account) |
|---|---|---|---|
| 0 (cash) | 1.0 | 1.0 | 0.002 = 0.2% |
| 1.0 | 0.6 | 0.4 | 0.0008 |
| 0.5 | 0.5 | 0 | 0 |
| +1 (long) | -1 (short) | 2.0 | 0.004 |

The cost of a day is `turnover × cost`, and it is subtracted from that day's return. Costs matter most for strategies that trade often: for the mean-reversion strategy they decide whether it makes money at all (chapter 5).

<a id="s1-8"></a>
### 1.8 Average, standard deviation and volatility

The **mean** (average) is the sum of the values divided by their number.

The **standard deviation** ("std") measures how far values typically are from their mean: how spread out they are. pandas calculates it in five steps (the "sample" standard deviation, pandas' default):

1. Compute the mean.
2. Subtract the mean from every value. These are the **deviations**.
3. Square every deviation. This makes them all positive and gives big deviations more weight.
4. Add up the squares and divide by (number of values − 1). The result is the **variance**.
5. Take the square root, which brings the result back to the original units.

Example with five daily returns, +1%, -1%, +2%, -2% and 0%:

1. mean = (1 − 1 + 2 − 2 + 0) / 5 = 0%
2. deviations: +1, −1, +2, −2, 0
3. squares: 1, 1, 4, 4, 0
4. variance = (1 + 1 + 4 + 4 + 0) / (5 − 1) = 2.5
5. standard deviation = √2.5 = **1.58%**

(Dividing by n − 1 instead of n is a small statistical correction for estimating from a sample. With hundreds of days it hardly matters.)

**Volatility** ("vol") is the standard deviation of returns: how bumpy an asset is. Calm markets have a low volatility, panics a high one.

**Annualising.** Volatility is usually quoted per year. If daily returns are independent of each other, variances add up over days, so the standard deviation over N days is √N times the daily one. With 252 trading days in a year:

```
annual volatility = daily volatility × √252 = daily volatility × 15.87
```

The 1.58% a day of the example becomes 1.58% × 15.87 = **25.1%** a year, and 1% a day is about 15.9% a year. For SPY since 2005, the 60-day volatility estimate (the one chapter 3 uses) had a median of 13%, was below 7.2% on the calmest 5% of days, and peaked at 76% on 2008-12-08.

An **average** return is annualised by multiplying by 252, because returns roughly add up over time: 0.04% a day is about 0.04% × 252 = 10.1% a year.

<a id="s1-9"></a>
### 1.9 Judging results

The scripts report some of these numbers. Chapter 2 explains each one in detail.

- **Final equity:** what 1 unit grew to.
- **CAGR** (compound annual growth rate): the constant yearly growth rate that would give the same final equity.
- **Sharpe ratio:** average return divided by volatility, per year. Return per unit of bumpiness.
- **Sortino ratio:** like Sharpe, but only counting the bumpiness of losing days.
- **Maximum drawdown:** the worst fall from a peak, the largest loss you would have suffered by buying at the worst moment.

A strategy should always be compared with a **benchmark**, the simple alternative, usually **buy and hold**: buy the asset at the start and never sell.

<a id="s1-10"></a>
### 1.10 Parameters, overfitting and out-of-sample tests

A **parameter** is a number in the rules that you choose, such as "252 days" or "buy below RSI 10". **Calibrating** means trying different values to find good ones.

**Overfitting** means choosing the parameters that happened to fit the random noise of the past. They look excellent on the data used to choose them and disappoint afterwards. It is like a student who memorises last year's exam answers: perfect on last year's exam, lost on this year's.

The defence is to split the history:

- **In-sample** data (the **training set**): used to design and calibrate the strategy.
- **Out-of-sample** data (the **test set**): kept aside and used only at the end, once, to check.

In this project the best in-sample parameters did poorly out of sample. For the trend strategy, the best of 10 combinations in 2007–2015 ranked 9th of 10 in 2016–2026 (chapter 12). Only `backtesting/backtest_pair_trading.py` has a built-in training/test split (chapter 8).

<a id="s1-11"></a>
### 1.11 Running a script

- A **script** (or **CLI**, command-line interface) is run from a terminal: `python trend_follow_time_series.py`. A **library** only defines functions, which other Python code imports, for example with `from stats import stats`. Running a library directly does nothing. `stats.py`, `event_driven.py` and `risk_managament.py` are libraries.
- Each script ends with `if __name__ == "__main__": main()`. This runs `main()` only when the file is executed directly, not when it is imported. So you can import a function such as `backtest()` from `cross_sectional_momentum.py` without starting a download.
- **Options** change a parameter: `--ticker QQQ`. Some options are **flags** with no value: `--allow-short` is either present (on) or absent (off). Some take several values: `--tickers XLK XLE XLV`.
- Every option has a **default**, the value used when you leave the option out. You only type the ones you want to change.
- `-h` prints every option with its help text.
- The options are read and checked by Python's **argparse** module. An invalid value (say `--skip 300` with `--lookback 252`) stops the script with an error message and **exit code** 2. Other problems (no data for a ticker, too little history) stop it with a message and exit code 1. Exit code 0 means success.
- Activate the project's virtual environment first (`source .venv/bin/activate`); the [README](README.md) explains the setup.

---

<a id="ch2"></a>
## 2. `stats.py`: the report card of an equity curve

**In one sentence:** a function that takes a daily equity curve and returns four numbers summarising how much it grew and how risky the ride was.

**Status:** library (no command-line interface). Nothing in the project uses it yet.

<a id="s2-1"></a>
### 2.1 The idea

A final equity number alone hides a lot. One unit growing to 4 over 20 years could have been a smooth climb, or a terrifying ride with a 60% crash in the middle. `stats()` measures both sides: growth (CAGR) and risk (Sharpe, Sortino, maximum drawdown).

<a id="s2-2"></a>
### 2.2 The code and how to use it

The whole file:

```python
def stats(equity: pd.Series) -> dict:                # equity = daily account value
    r = equity.pct_change().dropna()                 # daily simple returns
    sharpe = r.mean() / r.std() * np.sqrt(252)       # annualised Sharpe (risk-free rate ignored)
    downside = r[r < 0].std()                        # volatility of losing days only
    sortino = r.mean() / downside * np.sqrt(252)     # annualised Sortino
    dd = equity / equity.cummax() - 1                # drawdown series (0 at new highs)
    years = len(r) / 252                             # length of the test in years
    cagr = (equity.iloc[-1] / equity.iloc[0]) ** (1 / years) - 1   # compound annual growth rate
    return {"CAGR": cagr, "Sharpe": sharpe, "Sortino": sortino, "MaxDD": dd.min()}  # summary
```

Use it from Python, with the virtual environment active, in the project folder:

```python
import yfinance as yf
from stats import stats

px = yf.download("SPY", start="2005-01-01", auto_adjust=True, multi_level_index=False, progress=False)["Close"]
print(stats(px))
```

A price series is itself the equity curve of buy and hold (just scaled by the first price), and none of the four numbers depends on the scale. So this prints SPY's buy-and-hold report card. On 2026-12-12 it gave CAGR 10.39%, Sharpe 0.62, Sortino 0.76 and MaxDD -55.2%. With numpy 2 each number prints as `np.float64(0.1038...)`, which only means "a numpy decimal number".

<a id="s2-3"></a>
### 2.3 Input

| Parameter | Type | Meaning |
|---|---|---|
| `equity` | pandas Series | the account value at the end of each trading day, oldest first. Any starting value works (1, 100, 10,000): the results do not depend on the scale. The index (the dates) is never read, so the dates are not checked. |

<a id="s2-4"></a>
### 2.4 Output

A Python dictionary (a set of name → value pairs) with four entries, all as fractions:

| Key | Meaning | Better when | Example: SPY 2005–2026 |
|---|---|---|---|
| `CAGR` | average yearly growth, compounded | higher | 0.1039 = 10.39% a year |
| `Sharpe` | yearly return per unit of yearly volatility | higher | 0.62 |
| `Sortino` | yearly return per unit of downside volatility (this file's version) | higher | 0.76 |
| `MaxDD` | worst fall from a peak | closer to 0 | -0.552 = -55.2% |

<a id="s2-5"></a>
### 2.5 The calculation, step by step

We follow a made-up 7-day equity curve through every line:

```
equity = 1.000, 1.010, 0.995, 1.012, 1.004, 1.020, 1.030
```

**Step 1: daily returns.** `r = equity.pct_change().dropna()` gives six returns (the first day has none):

```
r = +1.000%, -1.485%, +1.709%, -0.791%, +1.594%, +0.980%
```

The mean of `r` is 0.501% a day and its standard deviation 1.322% a day.

**Step 2: the Sharpe ratio.**

```
Sharpe = mean(r) / std(r) × √252 = 0.501 / 1.322 × 15.87 = 6.02
```

Why multiply by √252? The yearly return is about `mean × 252` and the yearly volatility `std × √252` (1.8), so their ratio is `mean × 252 / (std × √252) = mean / std × √252`.

How to read a Sharpe ratio: it is the return earned for each unit of risk carried. A rough guide for a strategy on one asset, measured over many years: below 0.5 is weak, 0.5 to 1 decent (buy and hold of SPY is about 0.6), above 1 very good, and above 2 rare enough to double-check the backtest for mistakes. The 6.02 here is absurd only because six lucky days were treated as if they represented a whole year (see 2.7).

The textbook Sharpe ratio first subtracts the **risk-free rate**: the interest you could have earned without any risk, for example on short-term government bills. This file uses 0, which flatters every strategy a little when interest rates are positive.

**Step 3: the Sortino ratio.** Volatility counts rises and falls equally, but investors only mind the falls. Sortino therefore replaces the overall volatility with the volatility of the losing days:

```python
downside = r[r < 0].std()     # r[r < 0] keeps only the negative returns: -1.485% and -0.791%
```

The standard deviation of those two values is 0.491%, so

```
Sortino = mean(r) / downside × √252 = 0.501 / 0.491 × 15.87 = 16.2
```

**This is not the textbook Sortino ratio.** The usual version uses the **downside deviation**, `√(average of min(r, 0)²)` over **all** days, where days with a gain count as 0. Here that is 0.687%, which gives a Sortino of 11.6 instead of 16.2. Keep this in mind before comparing with numbers from other tools. It also understates strategies that are often in cash: their many zero-return days lower the mean but are left out of the losing-day volatility. The mean-reversion strategy on SPY (chapter 5) gets a Sortino of 0.15 but a Sharpe of 0.27.

**Step 4: the maximum drawdown.** A **drawdown** is how far the equity is below its highest point so far. A clearer made-up curve:

| Day | Equity | Running peak (`cummax`) | Drawdown (`equity / peak - 1`) |
|---|---|---|---|
| 1 | 100 | 100 | 0 |
| 2 | 120 | 120 | 0 |
| 3 | 90 | 120 | -25.0% |
| 4 | 110 | 120 | -8.3% |
| 5 | 130 | 130 | 0 (new peak) |
| 6 | 104 | 130 | -20.0% |

`MaxDD = dd.min()` = **-25%**: the worst case, buying at 120 on day 2 and seeing 90 on day 3. It measures pain: could you have kept following the strategy through that loss? SPY's -55.2% ran from the peak of 2007-10-09 to the bottom of 2009-03-09, and climbing back from it needed +123% (`1 / (1 - 0.552) - 1`).

In the 7-day example, the peak 1.010 (day 2) is followed by 0.995 (day 3): MaxDD = 0.995 / 1.010 − 1 = **-1.49%**.

**Step 5: CAGR**, the constant yearly growth rate that turns the first value into the last:

```
years = number of returns / 252
CAGR  = (last / first) ^ (1 / years) - 1          (^ means "to the power of")
```

Example: 1 grows to 2 in 5 years (1,260 trading days). CAGR = 2^(1/5) − 1 = 0.1487 = **14.87%** a year. Check: 1.1487^5 = 2. The simple average, 100% / 5 = 20% a year, overstates the growth because it ignores compounding.

In the 7-day example: years = 6 / 252 = 0.0238, so CAGR = 1.03^(1 / 0.0238) − 1 = 1.03^42 − 1 = **246%**. A 3% gain in 6 days, if repeated all year, would compound to +246%.

**The full result for the 7-day example:**

```python
{'CAGR': 2.46, 'Sharpe': 6.02, 'Sortino': 16.2, 'MaxDD': -0.0149}     # rounded here
```

<a id="s2-6"></a>
### 2.6 Real example: the trend strategy against SPY

`stats()` applied to the trend-following equity curve of chapter 3, and to buying and holding SPY over the same days (2006-01-05 to 2026-12-11):

| | Final equity | CAGR | Sharpe | Sortino | MaxDD |
|---|---|---|---|---|---|
| Trend following, SPY | 4.44 | 7.4% | 0.63 | 0.73 | -21.7% |
| Buy and hold, SPY | 8.09 | 10.5% | 0.62 | 0.75 | -55.2% |

Buy and hold grew much more. Trend following had about the same Sharpe ratio, with a maximum drawdown less than half as deep.

<a id="s2-7"></a>
### 2.7 Pitfalls

- **Daily data only.** 252 is written into the code. A monthly curve (such as the one from `cross_sectional_momentum.py`) needs 12 instead, a weekly one 52; with 252, every result is wrong.
- **Short histories give absurd numbers,** as the 7-day example shows. Use several years at least.
- **Edge cases are not handled.** With fewer than two losing days, the downside volatility is NaN, and so is Sortino. The README's own example, `[1.00, 1.01, 0.99, 1.03, 1.05]`, has a single losing day and returns `Sortino: nan` (and a CAGR of 2,062% from four days). Fewer than two values, zero or negative equity, and NaNs inside the series also break the results.
- **Sortino is non-standard,** and there is **no risk-free rate** (steps 2 and 3).
- The standard deviations are pandas' sample version (dividing by n − 1).
- **No script calls `stats()` yet.** The backtests only print their final equity, so to use it you need a script's `equity` series, for example by changing the script to return or save it.

---

<a id="ch3"></a>
## 3. `trend_follow_time_series.py`: trend following with volatility targeting

**In one sentence:** hold SPY when it is higher than a year ago (ignoring the last month) and cash otherwise, with a smaller position when the market is nervous.

**Status:** complete backtest.

<a id="s3-1"></a>
### 3.1 The idea

**Trend following** bets that prices which have been rising keep rising for a while, and prices which have been falling keep falling: "the trend is your friend". This version is called **time-series momentum** because each asset is compared with **its own past** (its own time series), unlike chapter 4, which compares assets with each other.

Why could trends exist? News spreads slowly, investors under-react at first and then follow the crowd, and big bear markets unfold over many months. Historically the main benefit has been **avoiding a large part of big crashes**: in 2008 this strategy lost 7.8% while SPY lost 36.8%.

The price is paid elsewhere:

- **Lag.** The signal needs time to turn. SPY peaked on 2007-10-09 and bottomed on 2009-03-09. The strategy went to cash on 2008-02-05, four months after the peak (apart from three days back in the market in March 2008), and returned on 2009-10-07, seven months after the bottom, missing much of the rebound.
- **Whipsaws.** When the price hovers around its level of a year ago, the signal flips back and forth, and each flip costs money. In March 2023 it flipped four times in about a week (2023-03-09, 03-10, 03-15 and 03-16). Over 2006–2026 it flipped 94 times, about 4.5 times a year.
- **Fast crashes slip through.** The 2020 crash (2020-02-19 to 2020-03-23) was over before the one-year trend turned negative. That crash caused the strategy's maximum drawdown, -21.7%. The strategy then went to cash in April and May 2020, after the bottom, and ended 2020 at -0.2% while SPY made +18.3%.

The second ingredient, **volatility targeting**, sizes the position so that the strategy's risk stays roughly constant: invest less when the market is jumpy, more when it is calm.

<a id="s3-2"></a>
### 3.2 How to run it

```bash
python trend_follow_time_series.py                       # defaults: SPY from 2005
python trend_follow_time_series.py --ticker SXR8.DE --start 2011-01-01 --cost 0.001
python trend_follow_time_series.py --lookback 126 --skip 0 --target-vol 0.10
python trend_follow_time_series.py --allow-short
python trend_follow_time_series.py -h
```

<a id="s3-3"></a>
### 3.3 Inputs

| Option | Default | Allowed values | Meaning |
|---|---|---|---|
| `--ticker` | `SPY` | any Yahoo symbol | the asset to trade |
| `--start` | `2005-01-01` | a date, `YYYY-MM-DD` | first date of price data |
| `--lookback` | `252` | a whole number above `--skip` | trend window in trading days (about 12 months) |
| `--skip` | `21` | 0 or more, below `--lookback` | most recent days left out of the trend (about 1 month) |
| `--vol-window` | `60` | 2 or more | days used to estimate volatility |
| `--target-vol` | `0.15` | above 0 | target yearly volatility (15%) |
| `--max-leverage` | `1.0` | above 0 | largest allowed weight (1.0 = 100% invested) |
| `--cost` | `0.002` | 0 or more | cost per unit of turnover (0.2%) |
| `--allow-short` | off | flag | go short in downtrends instead of holding cash |

**`--ticker`**: the Yahoo Finance symbol of the asset. Everything is calculated from its adjusted closing prices, in its own currency, so `SPY` results are in US dollars. For a euro investor on Trading 212, `SXR8.DE` (an S&P 500 UCITS ETF on Xetra, with history from about 2010) is the tradable version. It avoids the currency fee, which justifies a lower `--cost`.

**`--start`**: the first day of downloaded data. Results start one lookback later (the warm-up): with the defaults, data from 2005-01-03 gives a first strategy return on 2006-01-05. An earlier start gives a longer test that includes more crises. There is no `--end`: the data always runs to the latest available day.

**`--lookback`**: how far back the trend looks, in trading days: 252 is about 12 months, 126 about 6, 63 about 3. A shorter lookback reacts faster to new trends but is fooled more often by noise, which means more whipsaws and costs. A longer one is steadier but later.

**`--skip`**: how many of the most recent days to ignore. With the default of 21, the trend is measured from 252 days ago to 21 days ago. This "12-1 momentum" is a convention from academic momentum studies, where the last month is skipped because very recent moves tend to partly reverse. Consequence: nothing that happened in the last 21 days affects today's signal. On 2026-12-11 SPY was 7.2% below its level of 21 trading days earlier, and the signal was still fully "up".

**`--vol-window`**: the number of recent days used to measure volatility (60 is about 3 months). A shorter window reacts faster to a sudden storm, but the estimate jumps around more, and every change in the weight costs money.

**`--target-vol`**: the volatility the strategy aims for, as a yearly fraction. 0.15 = 15%, roughly the long-run volatility of the US stock market. Because weight = target ÷ current volatility, a higher target means bigger positions (up to the cap), with more risk and more return (step 5 below).

**`--max-leverage`**: the largest allowed absolute weight. With 1.0 the strategy never invests more than 100% of the account (no borrowing). Keep 1.0 for Trading 212 Invest. With 2.0, calm periods could be 200% invested.

**`--cost`**: the fraction of each traded amount lost to costs (1.7).

**`--allow-short`**: by default a downtrend means "hold cash". With this flag it means "go short". Not possible on Trading 212 Invest, and over 2006–2026 it made things worse: final equity 2.86 and Sharpe 0.43, against 4.44 and 0.63 long-only.

<a id="s3-4"></a>
### 3.4 Values written into the code

| Value | Where | Meaning |
|---|---|---|
| `252` | `np.sqrt(252)`, twice | trading days per year, used to annualise the volatility and the Sharpe ratio |
| `auto_adjust=True` | the download | use dividend- and split-adjusted prices |
| risk-free rate 0 | the Sharpe ratio | no interest rate is subtracted, and cash earns nothing |

<a id="s3-5"></a>
### 3.5 The calculation, step by step

We follow the real numbers of the last day, 2026-12-11.

**Step 1: prices and returns.**

```python
px = yf.download(a.ticker, start=a.start, auto_adjust=True, multi_level_index=False, progress=False)["Close"]  # adjusted closes
ret = px.pct_change()                             # daily returns
```

`px` is SPY's adjusted close: 705.29 on 2026-12-11 and 703.50 the day before, so `ret` = 705.29 / 703.50 − 1 = **+0.254%**.

**Step 2: momentum.**

```python
mom = px.shift(a.skip) / px.shift(a.lookback) - 1  # return over the lookback, skipping the most recent days
```

This is the return from 252 trading days ago to 21 trading days ago. On 2026-12-11 the price 21 days earlier was 759.81 and the price 252 days earlier 680.23:

```
mom = 759.81 / 680.23 - 1 = +11.70%
```

Today's price (705.29) does not appear at all.

**Step 3: the signal.**

```python
signal = np.sign(mom)                             # +1 long, -1 short, 0 flat
if not a.allow_short:                             # long-only by default
    signal = signal.clip(lower=0)                 # Trading 212 Invest can't short
```

Positive momentum gives +1. Negative momentum gives -1, which `clip(lower=0)` turns into 0 unless `--allow-short` is given. On 2026-12-11: **+1**.

**Step 4: volatility.**

```python
vol = ret.rolling(a.vol_window).std() * np.sqrt(252)  # annualised volatility estimate
```

The standard deviation of the last 60 daily returns, annualised (1.8). On 2026-12-11: **21.1%**, above SPY's usual 13% after a few nervous weeks.

**Step 5: the weight (volatility targeting).**

```python
weight = (signal * a.target_vol / vol).clip(-a.max_leverage, a.max_leverage)  # vol-targeted size, capped both ways
```

On 2026-12-11: 1 × 0.15 / 0.2111 = **0.7105**, so 71% in SPY and 29% in cash. The reasoning: 71% of an asset with 21.1% volatility has a volatility of about 0.71 × 21.1% = 15%, the target. How the weight responds to the market's mood (target 15%, cap 1.0):

| Market volatility | Raw weight 0.15 / vol | After the cap | Typical situation |
|---|---|---|---|
| 10% | 1.50 | **1.00** | calm bull market |
| 15% | 1.00 | 1.00 | normal |
| 20% | 0.75 | 0.75 | nervous |
| 30% | 0.50 | 0.50 | correction |
| 60% | 0.25 | 0.25 | crash (late 2008 reached 76%) |

Because of the cap, the target is only reached when volatility is above 15%; in calm times the strategy simply holds 100%. Over 2006–2026 it was at the cap on 60% of days.

**Step 6: the position, shifted by one day.**

```python
pos = weight.shift(1)                             # trade on the NEXT day: avoids look-ahead bias
```

The weight decided at yesterday's close is held today. On 2026-12-11 `pos` = **0.7057**, the weight calculated on 2026-12-10.

**Step 7: costs.**

```python
cost = pos.diff().abs() * a.cost                  # cost per unit of turnover (FX fee + spread)
```

The held weight changed from 0.7340 to 0.7057, a turnover of 0.0283, so the cost = 0.0283 × 0.002 = 0.0000566 (0.0057% of the account). The weight changes a little every day as volatility moves, so a small cost is paid almost every day.

**Step 8: the strategy's return.**

```python
strat = (pos * ret - cost).dropna()               # daily strategy returns after costs
```

0.7057 × 0.254% − 0.0057% = **+0.174%**. The `dropna()` removes the warm-up days.

**Step 9: equity and output.**

```python
equity = (1 + strat).cumprod()                    # growth of 1 unit of the asset's currency
print(equity.iloc[-1], strat.mean() / strat.std() * np.sqrt(252))  # final value and Sharpe
```

Equity on 2026-12-10 was 4.4299; × 1.00174 = **4.4376** on 2026-12-11.

**A made-up six-day example** shows steps 6 to 9 at work, including a change of trend (cost 0.002):

| Day | Weight at the close | `pos` (held today) | Asset return | `pos × ret` | Cost | `strat` | Equity |
|---|---|---|---|---|---|---|---|
| 1 | 0.80 | NaN | NaN | | | | |
| 2 | 0.82 | 0.80 | +1.0% | +0.800% | NaN | NaN (dropped) | |
| 3 | 0.78 | 0.82 | -0.5% | -0.410% | 0.004% | -0.414% | 0.99586 |
| 4 | 0.00 | 0.78 | +0.8% | +0.624% | 0.008% | +0.616% | 1.00199 |
| 5 | 0.00 | 0.00 | -2.0% | 0 | 0.156% | -0.156% | 1.00043 |
| 6 | 0.60 | 0.00 | +1.0% | 0 | 0 | 0 | 1.00043 |

- On day 4 the trend turned down (weight 0) at the close. The strategy still earned day 4's return, because the position for day 4 had been decided on day 3.
- On day 5 it sat in cash and avoided the -2% fall, but paid 0.78 × 0.2% = 0.156% to sell.
- Day 6's new weight of 0.60 will only be held from day 7.
- Day 2 is dropped: the cost of the very first position is NaN (there is no earlier position to compare with), which makes that day's return NaN. As a result, the first purchase is never charged.

<a id="s3-6"></a>
### 3.6 Variables

| Variable | What it holds | Value on 2026-12-11 |
|---|---|---|
| `a` | the parsed command-line options (`a.ticker`, `a.lookback`, ...) | |
| `px` | daily adjusted closing prices | 705.29 |
| `ret` | daily simple returns of the asset | +0.254% |
| `mom` | return from `lookback` to `skip` days ago | +11.70% |
| `signal` | +1 (up), 0 (cash) or -1 (short, only with `--allow-short`) | 1 |
| `vol` | annualised 60-day volatility | 0.2111 |
| `weight` | target fraction of the account in the asset, decided at today's close | 0.7105 |
| `pos` | fraction actually held today (yesterday's weight) | 0.7057 |
| `cost` | today's cost as a fraction of the account | 0.0000566 |
| `strat` | today's strategy return after costs | +0.174% |
| `equity` | growth of 1 unit up to today | 4.4376 |

<a id="s3-7"></a>
### 3.7 Output

One line with two numbers. The run of 2026-12-12:

```
4.437558687418692 0.6336554900719814
```

| Output | Meaning | Computed by |
|---|---|---|
| first number | **final equity**: 1 unit invested on 2006-01-05 became 4.44 by 2026-12-11 (+344%, in US dollars) | `equity.iloc[-1]` |
| second number | **Sharpe ratio** after costs, annualised, risk-free rate 0 | `strat.mean() / strat.std() * np.sqrt(252)`, the same formula as `stats()` |

Not printed: CAGR, drawdown, how often the strategy was invested, the current position, or a comparison with buy and hold. Section 2.6 gives them: CAGR 7.4%, Sortino 0.73 and MaxDD -21.7%, against buy and hold's final 8.09, CAGR 10.5% and MaxDD -55.2%. The strategy was invested on 84% of days, with an average weight of 0.78.

Error exits: an invalid option stops with exit code 2 (for example `--skip must be >= 0 and smaller than --lookback`); `No price data for 'XYZ' from 2005-01-01` (a bad ticker or a network problem) and `Not enough data: ...` (history shorter than the warm-up) stop with exit code 1.

<a id="s3-8"></a>
### 3.8 How the inputs move the outputs

Each row changes one input and keeps the others at their defaults (SPY, 2006-01 to 2026-12):

| Change | Final equity | Sharpe | What happened |
|---|---|---|---|
| none (defaults) | 4.44 | 0.63 | 4.5 signal flips a year, max drawdown -21.7% |
| `--lookback 126 --skip 0` | 4.24 | 0.67 | faster signal: 7.0 flips a year |
| `--skip 0` | 4.05 | 0.62 | 3.4 flips a year |
| `--lookback 189` | 3.89 | 0.58 | 5.7 flips a year |
| `--target-vol 0.10` | 3.06 | 0.60 | average weight 0.65, max drawdown -16.9% |
| `--target-vol 0.20` | 4.62 | 0.61 | average weight 0.82, max drawdown -25.3% |
| `--target-vol 0.30` | 4.82 | 0.59 | average weight 0.83, max drawdown -30.4% |
| `--cost 0` | 5.24 | 0.70 | no costs at all |
| `--cost 0.001` | 4.82 | 0.67 | |
| `--cost 0.005` | 3.46 | 0.54 | |
| `--allow-short` | 2.86 | 0.43 | shorting downtrends lost money |

A higher target volatility raises the return and the drawdown together, without improving the Sharpe ratio. Do not pick the best row and use it: every row here is in-sample (1.10, chapter 12).

<a id="s3-9"></a>
### 3.9 Pitfalls

- **Currency:** returns are in the asset's currency, USD for SPY.
- **Availability:** EU retail investors generally cannot buy SPY; use a UCITS listing such as `SXR8.DE`.
- **Costs:** at 0.2% they took about 0.8% a year. About 84% of that was paid on the 94 days when the signal flipped (mostly whipsaws), the rest on the small daily weight changes. A real implementation would rebalance only when the weight moves by more than a threshold.
- **The first purchase is free,** and the first day's return is dropped (step 9, day 2).
- **Timing:** the signal uses the close of day t, and the position earns from that same close (1.6).
- **Cash earns 0%,** which penalises the 16% of days spent in cash.
- **No benchmark** is printed. Compare with buy and hold yourself (2.6).

---

<a id="ch4"></a>
## 4. `cross_sectional_momentum.py`: monthly sector rotation

**In one sentence:** at the end of every month, rank the 11 US sector ETFs by their return over the past year (ignoring the last month), and hold the best 3, in equal parts, for the next month.

**Status:** complete backtest.

<a id="s4-1"></a>
### 4.1 The idea

**Cross-sectional** means "across assets at the same moment". Instead of asking "is this asset going up?" (chapter 3), it asks "which assets are going up the most, compared with the others?". This is also called **relative strength** or **rotation**: the money rotates into whatever is currently leading.

The bet: sectors that led over the past year tend to keep leading for a few more months. This momentum effect has been documented in academic studies since the 1990s, first for individual stocks, later for industries, countries and asset classes. The most recent month is skipped for the same reason as in chapter 3: very short-term winners tend to give back part of their gain in the following weeks.

Two features to keep in mind:

- **Always fully invested.** Even if every sector is falling, the strategy holds the three that fall least. There is no "go to cash" rule: this is relative momentum without an absolute (trend) filter.
- **Long-only, equal weights.** Each holding gets 1/3 of the account.

<a id="s4-2"></a>
### 4.2 How to run it

```bash
python cross_sectional_momentum.py                                   # 11 sector ETFs, top 3
python cross_sectional_momentum.py --lookback 6 --top-n 2 --cost 0.001
python cross_sectional_momentum.py --tickers XLK,XLE,XLV,XLU --top-n 1 --start 2015-01-01 --end 2025-01-01
python cross_sectional_momentum.py --top-n 11                        # benchmark: hold all 11 equally
```

<a id="s4-3"></a>
### 4.3 Inputs

| Option | Default | Allowed values | Meaning |
|---|---|---|---|
| `--tickers` | the 11 SPDR sector ETFs | at least 2 symbols | the universe: the set of assets to rank |
| `--start` | `2012-01-01` | a date | first date of price data |
| `--end` | today | a date | end of price data, **exclusive** (that day itself is left out) |
| `--lookback` | `12` | a whole number above `--skip` | momentum window in **months** |
| `--skip` | `1` | 0 or more, below `--lookback` | most recent months left out of the score |
| `--top-n` | `3` | 1 to the number of tickers | how many assets to hold |
| `--cost` | `0.002` | 0 or more | cost per unit of turnover |
| `--rows` | `5` | 1 or more | how many months of the equity curve to print |

**`--tickers`**: the assets competing for a place. Separate them with spaces or commas (`XLK XLE` or `XLK,XLE`); they are converted to upper case and duplicates are dropped. If any ticker has no data, the script stops instead of quietly ranking a smaller universe. Assets that started trading later join the ranking once they have `--lookback` months of history: XLRE (started October 2015) from October 2016 and XLC (started June 2018) from June 2019. So the default universe grows from 9 to 11 sectors.

**`--start` and `--end`**: the data period. Results start `--lookback` months after `--start` (the warm-up): with the defaults, the first strategy month is February 2013. `--end` lets you keep recent years out of a test, to use them later as out-of-sample data (1.10).

**`--lookback` and `--skip`**: each asset's score is its return from `lookback` months ago to `skip` months ago. The defaults measure from 12 months ago to 1 month ago ("12-1 momentum"). Shorter lookbacks follow new leaders faster but change holdings more often, which means more costs.

**`--top-n`**: how many of the best-ranked assets to hold, each with weight 1/top_n. `--top-n 1` puts everything in the single best asset (high risk). `--top-n 11` holds all 11 equally every month, which turns the strategy into the **equal-weight benchmark**: comparing with it shows what the ranking adds.

**`--cost`**: the fraction of each traded amount lost to costs. Swapping one of three holdings means selling 1/3 of the account and buying 1/3, a turnover of 2/3 and a cost of 2/3 × 0.2% = 0.13% of the account.

**`--rows`**: only changes how much of the result is printed.

<a id="s4-4"></a>
### 4.4 Values written into the code

| Value | Meaning |
|---|---|
| `SECTORS` list | the default universe |
| `"ME"` | resample to **m**onth-**e**nd (needs pandas 2.2 or newer) |
| monthly rebalancing | decisions are made only at month-ends |
| equal weights | each holding gets 1/top_n |
| `method="first"` | an exact tie in the ranking goes to the ticker listed first |

<a id="s4-5"></a>
### 4.5 The calculation, step by step

**Step 1: download.** Daily adjusted closes of all tickers, one column per ticker (a DataFrame). A ticker missing from the result stops the script with exit code 1.

**Step 2: month-end prices.**

```python
m = px.resample("ME").last()                      # last price of each month
m.index = px.index.to_series().resample("ME").last()  # label months by their real last trading day, so an unfinished month shows its date
```

`resample("ME")` groups the daily rows by calendar month and `.last()` keeps the last price of each month. The second line replaces pandas' label (the calendar month-end, such as 2026-12-31) with the last trading day actually in the data (2026-12-11 for the unfinished December). That is how you can tell that the last row is a **partial month**.

From here on everything is monthly. To show the mechanics, take four made-up assets A, B, C and D with `lookback=3`, `skip=1`, `top_n=2` and `cost=0.002`:

| Month-end | A | B | C | D |
|---|---|---|---|---|
| Jan | 100 | 100 | 100 | 100 |
| Feb | 102 | 98 | 105 | 101 |
| Mar | 104 | 97 | 107 | 100 |
| Apr | 108 | 95 | 106 | 102 |
| May | 110 | 99 | 104 | 106 |
| Jun | 109 | 104 | 103 | 110 |

**Step 3: the score.**

```python
score = m.shift(skip) / m.shift(lookback) - 1     # return from `lookback` to `skip` months ago (12-1 momentum by default)
```

At the end of April the score uses March (1 month ago) and January (3 months ago): A = 104/100 − 1 = **4.00%**, B = 97/100 − 1 = **-3.00%**, C = 107/100 − 1 = **7.00%**, D = 100/100 − 1 = **0.00%**.

| Score at the end of | A | B | C | D |
|---|---|---|---|---|
| Jan, Feb, Mar | NaN | NaN | NaN | NaN (warm-up) |
| Apr | 4.00% | -3.00% | 7.00% | 0.00% |
| May | 5.88% | -3.06% | 0.95% | 0.99% |
| Jun | 5.77% | 2.06% | -2.80% | 6.00% |

**Step 4: the ranking.**

```python
rank = score.rank(axis=1, ascending=False, method="first")  # 1 = strongest; ties broken by column order so exactly top_n are held
```

`axis=1` ranks across each row (across the assets, within one month), and `ascending=False` gives rank 1 to the highest score. `method="first"` breaks exact ties by column order, so exactly `top_n` assets are chosen. NaN scores get no rank.

| Rank at the end of | A | B | C | D |
|---|---|---|---|---|
| Apr | 2 | 4 | 1 | 3 |
| May | 1 | 4 | 3 | 2 |
| Jun | 2 | 3 | 4 | 1 |

In May, D (0.99%) beats C (0.95%) by 0.04 percentage points: tiny differences in score can decide the holdings.

**Step 5: holdings and weights.**

```python
hold = (rank <= top_n).astype(float)              # 1 for the top_n assets, 0 otherwise (assets without a score are never held)
w = hold.div(hold.sum(axis=1), axis=0)            # equal weight among holdings; NaN during warm-up (no scores yet)
```

April: A and C get 0.5 each. May and June: A and D get 0.5 each. During the warm-up every `hold` is 0, the division is 0/0, and `w` is NaN.

**Step 6: shift, returns and turnover.**

```python
pos = w.shift(1)                                  # weights chosen at the end of LAST month are held during THIS month: no look-ahead
ret = m / m.shift(1) - 1                          # this month's return of each asset
turnover = pos.fillna(0).diff().abs().sum(axis=1)  # fraction of portfolio bought + sold; the first purchase from cash counts too
```

The weights chosen at the end of April are held during May:

| Month | Held (`pos`) | Returns of the holdings | `Σ pos × ret` | Turnover | Cost | `strat` | Equity |
|---|---|---|---|---|---|---|---|
| May | A 0.5, C 0.5 | A +1.85%, C -1.89% | -0.0175% | 1.0 (first purchase, from cash) | 0.20% | -0.2175% | 0.997825 |
| Jun | A 0.5, D 0.5 | A -0.91%, D +3.77% | +1.4322% | 1.0 (sell C 0.5, buy D 0.5) | 0.20% | +1.2322% | 1.010121 |

**Step 7: the strategy's return and equity.**

```python
strat = ((pos * ret).sum(axis=1, min_count=1) - turnover * cost).dropna()  # monthly return after costs; warm-up months dropped
equity = (1 + strat).cumprod()                    # growth of 1 unit; row t = value at the end of month t
print(equity.tail(a.rows))                        # equity curve, last rows
```

`(pos * ret).sum(axis=1)` adds up weight × return over the assets. `min_count=1` makes the sum NaN instead of 0 in warm-up months (where every `pos` is NaN), so `dropna()` removes them. Unlike in chapter 3, the first purchase from cash is charged (May in the example).

**The real ranking at the end of November 2026** (defaults), which decided the holdings for December:

| Ticker | Score: end of Nov 2025 to end of Oct 2026 | Rank |
|---|---|---|
| XLE (energy) | +59.2% | 1 |
| XLK (technology) | +26.1% | 2 |
| XLB (materials) | +20.1% | 3 |
| XLV (health care) | +19.2% | 4 |
| XLP (consumer staples) | +15.8% | 5 |
| XLI (industrials) | +10.2% | 6 |
| XLF (financials) | +7.6% | 7 |
| XLRE (real estate) | +7.3% | 8 |
| XLU (utilities) | -1.4% | 9 |
| XLY (consumer discretionary) | -1.6% | 10 |
| XLC (communication services) | -12.4% | 11 |

During November the strategy held XLK, XLE and XLV, and lost -7.28% (XLK -9.84%, XLE -11.14%, XLV -0.85%, averaged). At the end of November XLB (+20.1%) overtook XLV (+19.2%), so December holds XLK, XLE and XLB: a turnover of 2/3 and a cost of 0.13%. December up to the 11th: XLK -3.57%, XLE -5.46% and XLB -3.82% average -4.28%, minus the cost, -4.42%.

<a id="s4-6"></a>
### 4.6 Variables

| Variable | What it holds | Shape |
|---|---|---|
| `a.tickers` | the cleaned list of symbols | list |
| `px` | daily adjusted closes | days × tickers |
| `m` | month-end prices, labelled by the last trading day of each month | months × tickers |
| `score` | return from `lookback` to `skip` months ago | months × tickers |
| `rank` | 1 = best score that month | months × tickers |
| `hold` | 1.0 if in the top N, else 0.0 | months × tickers |
| `w` | weights chosen at that month's end (1/top_n or 0) | months × tickers |
| `pos` | weights held during the month (last month's `w`) | months × tickers |
| `ret` | each asset's return in the month | months × tickers |
| `turnover` | sum of absolute weight changes, from 0 to 2 | months |
| `strat` | the strategy's monthly return after costs | months |
| `equity` | growth of 1 unit | months |

The function `backtest(m, lookback, skip, top_n, cost)` can be imported and run on any table of month-end prices. It returns `strat` and `pos`.

<a id="s4-7"></a>
### 4.7 Output

The last `--rows` values of the monthly equity curve. The run of 2026-12-12:

```
Date
2026-08-31    5.219931
2026-09-30    5.236330
2026-10-30    5.503813
2026-11-30    5.103377
2026-12-11    4.877891
dtype: float64
```

- `Date` is the name of the index column.
- Each row is the value of 1 unit (invested in February 2013) at the end of that month: 5.10 at the end of November 2026.
- The last row, 2026-12-11, is December **so far**: the month is not finished.
- `dtype: float64` is pandas saying that the values are decimal numbers. It is not a result.
- A monthly return is the ratio of two rows: November = 5.103377 / 5.503813 − 1 = **-7.28%**.

For comparison, `--top-n 11` (equal weight in all 11) printed 5.027360 for 2026-11-30 and 4.887932 for 2026-12-11: over almost 14 years the ranking added very little (4.8).

Error exits: an invalid option stops with exit code 2; `No price data for ... (network error or wrong symbol)` and `Not enough data...` stop with exit code 1.

<a id="s4-8"></a>
### 4.8 How the inputs move the outputs

- **`--top-n`:** fewer holdings means more concentration and bigger swings in both directions. All tickers gives the equal-weight benchmark.
- **`--lookback`, `--skip`:** shorter windows mean faster rotation and more turnover. With the defaults the holdings changed in half of all months, with an average turnover of 0.40 a month: about 0.95% a year in costs at 0.2%.
- **`--cost`:** subtracted in every month in which the holdings change.
- **`--tickers`:** the universe matters most. A ranking cannot do better than the best asset in the list.

From `CLAUDE.md` (2013-02 to 2026-11): the strategy reached 5.08 with a Sharpe of 0.92 and a worst month-end drawdown of -16%; equal weight reached 5.03, Sharpe 0.93, worst drawdown -23%. The ranking mainly reduced the worst drawdown.

<a id="s4-9"></a>
### 4.9 Pitfalls

- **Monthly returns:** do not pass the equity curve to `stats()`, which assumes 252 values a year. Annualise with 12.
- **Drift is ignored:** between rebalances a rising holding grows above 1/3 of the account, but the model treats the weights as staying equal, for free.
- **Changing universe:** 9 sectors before October 2016, 10 until June 2019, 11 after.
- **The last row may be a partial month.**
- **Currency and availability:** returns are in USD, and these US-listed ETFs are generally not available to EU retail investors. UCITS versions trade on Xetra in EUR: `ZPDT.DE`, `ZPDF.DE`, `ZPDE.DE`, `ZPDH.DE`, `ZPDI.DE`, `ZPDD.DE`, `ZPDS.DE`, `ZPDU.DE`, `ZPDM.DE` (from 2015-07-07; technology, financials, energy, health care, industrials, consumer discretionary, consumer staples, utilities, materials) and `ZPDK.DE` (communication services, from 2018-08-16). There is no real-estate one.
- **No cash filter:** in a broad bear market the strategy stays fully invested.

---

<a id="ch5"></a>
## 5. `mean_reversion.py`: buying short dips in an uptrend (RSI(2))

**In one sentence:** buy SPY after a short, sharp drop (the 2-day RSI below 10), but only while the long-term trend is up (the price above its 200-day average), and sell after the bounce (RSI above 70).

**Status:** complete backtest, plus a separate "half-life" estimate.

<a id="s5-1"></a>
### 5.1 The idea

**Mean reversion** is the opposite bet to trend following: prices that moved too far, too fast tend to come back part of the way towards their average (their "mean"). For stock indices this has mostly worked over **very short horizons**: after two or three bad days in a bull market, the index has often bounced within a few days. Both ideas can be true at once on different time scales: trends over months, bounces over days.

The rules combine the two:

1. **Trend filter:** only buy while the price is above its 200-day average, that is, while the long-term trend is up. Buying dips in a bear market means "catching a falling knife".
2. **Entry:** buy when the very short-term RSI is below 10: the market is "oversold" after a few down days.
3. **Exit:** sell when the RSI rises above 70: the bounce has happened.

This is a well-known textbook strategy, popularised by the trader Larry Connors in the 2000s.

<a id="s5-2"></a>
### 5.2 The RSI, explained

The **Relative Strength Index** (RSI), introduced by J. Welles Wilder in 1978, is a gauge from 0 to 100 that compares the size of recent rises with the size of recent falls:

```
RS  = average gain / average loss          (over the recent days)
RSI = 100 - 100 / (1 + RS)
```

- Only rises recently: the average loss is about 0, RS is huge, and RSI is about **100**.
- Only falls: the average gain is about 0, RS is about 0, and RSI is about **0**.
- Rises and falls of equal size: RS = 1 and RSI = **50**.

The common RSI looks at about 14 days and calls a value below 30 "oversold". **RSI(2)** looks at about 2 days, so it reacts violently: two down days in a row can push it below 10.

**How the averages are made.** The code uses an **exponentially weighted moving average** (EWM) with `alpha = 1 / rsi_period`, which is 0.5 for RSI(2). A rolling average weighs the last N days equally and ignores everything older. The EWM uses **all** past days, but each day's weight shrinks by the factor `(1 − alpha)` per day of age. With alpha 0.5, today's value has weight 1, yesterday's 0.5, the day before 0.25, then 0.125, and so on; the weighted sum is divided by the sum of the weights. This is pandas' `adjust=True` version. Wilder's original starts the average differently, so the two disagree during the first few weeks of data and then become practically equal.

<a id="s5-3"></a>
### 5.3 How to run it

```bash
python mean_reversion.py                                 # SPY from 2005, RSI(2), entry 10, exit 70
python mean_reversion.py --ticker QQQ --entry 5 --exit 60
python mean_reversion.py --rsi-period 3 --trend-window 100 --cost 0.001
```

<a id="s5-4"></a>
### 5.4 Inputs

| Option | Default | Allowed values | Meaning |
|---|---|---|---|
| `--ticker` | `SPY` | Yahoo symbol | the asset |
| `--start` | `2005-01-01` | a date | first date of data |
| `--rsi-period` | `2` | 1 or more (decimals allowed) | RSI speed; alpha = 1/period |
| `--entry` | `10` | 0 to 100 | buy when the RSI is below this |
| `--exit` | `70` | 0 to 100 | sell when the RSI is above this |
| `--trend-window` | `200` | 2 or more | days in the trend filter's moving average |
| `--cost` | `0.002` | 0 or more | cost per unit of turnover, paid at entry and at exit |
| `--halflife-window` | `20` | 2 or more | days in the rolling mean used for the half-life |

**`--rsi-period`**: 2 means alpha = 0.5, so roughly the last 2 days dominate. With 3, alpha = 0.33: a smoother RSI, fewer extreme readings, fewer trades. It must be at least 1, because alpha cannot be larger than 1.

**`--entry`**: the "oversold" level. Lower (say 5) waits for deeper dips: fewer but stronger signals. Higher (say 20) gives more trades.

**`--exit`**: the "bounce done" level. Lower (say 50) sells sooner, giving shorter trades; higher holds longer, waiting for a bigger bounce. **It is not checked against `--entry`:** with `--entry 10 --exit 5`, any RSI above 5 would sell the trade on the next day.

**`--trend-window`**: the length of the **simple moving average** (SMA, the plain average of the last N closes) that defines the uptrend. 200 days, about 10 months, is the classic long-term trend line. No trades can start during the first 200 days, before the average exists.

**`--cost`**: each entry and each exit pays this once, so a round trip (buying and later selling) pays it twice. Because this strategy trades often, the cost matters more than any other parameter (5.8).

**`--halflife-window`**: only affects the second output line (5.7).

<a id="s5-5"></a>
### 5.5 The calculation, step by step

**Step 1: returns and daily changes.**

```python
ret = px.pct_change()                             # daily returns
delta = px.diff()                                 # day-over-day price change
```

**Step 2: average gains and losses.**

```python
gain = delta.clip(lower=0).ewm(alpha=1/a.rsi_period).mean()  # smoothed average gain
loss = (-delta.clip(upper=0)).ewm(alpha=1/a.rsi_period).mean()  # smoothed average loss
```

`delta.clip(lower=0)` keeps the rises and turns the falls into 0. `-delta.clip(upper=0)` keeps the falls, as positive numbers, and turns the rises into 0.

**Step 3: RSI and the trend filter.**

```python
rsi = 100 - 100 / (1 + gain / loss)               # relative strength index
uptrend = px > px.rolling(a.trend_window).mean()  # long-term trend filter
```

**Step 4: the position, day by day.**

```python
pos = pd.Series(0.0, index=px.index)              # position: 0 = flat, 1 = long
for i in range(1, len(px)):                       # loop because exits depend on being in a trade
    prev = pos.iloc[i - 1]                        # yesterday's position
    if prev == 0 and rsi.iloc[i] < a.entry and uptrend.iloc[i]:
        pos.iloc[i] = 1.0                         # entry: oversold inside an uptrend
    elif prev == 1 and rsi.iloc[i] > a.exit:
        pos.iloc[i] = 0.0                         # exit: bounce happened
    else:
        pos.iloc[i] = prev                        # otherwise keep yesterday's position
```

This is a **state machine**: what happens depends on the current state, in a trade or not.

| Current state | Condition | New state |
|---|---|---|
| flat | RSI below entry **and** uptrend | long |
| long | RSI above exit | flat |
| either | anything else | unchanged |

A loop is needed because the exit rule only applies when you are already in a trade, and that depends on earlier days. The trend filter is only checked at entry: an open trade stays open even if the price falls below the 200-day average. There is no stop loss and no time limit.

**Step 5: shift, costs and returns.**

```python
held = pos.shift(1)                               # signal at today's close, earn from tomorrow
strat = held * ret - held.diff().abs() * a.cost   # returns after costs
print((1 + strat.dropna()).cumprod().iloc[-1])    # final equity of 1 unit of the asset's currency
```

**Worked example.** Ten made-up closes, RSI(2), entry 10, exit 70, cost 0.002. Assume the price is above its 200-day average throughout (`uptrend` is True):

| Day | Close | Change | Avg gain | Avg loss | RSI | `pos` | `held` | Return | Cost | `strat` | Equity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 100 | | | | | 0 | | | | | |
| 2 | 101 | +1 | 1.000 | 0 | 100.0 | 0 | 0 | +1.00% | NaN | NaN (dropped) | |
| 3 | 102 | +1 | 1.000 | 0 | 100.0 | 0 | 0 | +0.99% | 0 | 0 | 1.0000 |
| 4 | 103 | +1 | 1.000 | 0 | 100.0 | 0 | 0 | +0.98% | 0 | 0 | 1.0000 |
| 5 | 101 | -2 | 0.467 | 1.067 | 30.4 | 0 | 0 | -1.94% | 0 | 0 | 1.0000 |
| 6 | 98 | -3 | 0.226 | 2.065 | **9.9** | **1** (buy) | 0 | -2.97% | 0 | 0 | 1.0000 |
| 7 | 99 | +1 | 0.619 | 1.016 | 37.9 | 1 | 1 | +1.02% | 0.2% | +0.82% | 1.0082 |
| 8 | 101 | +2 | 1.315 | 0.504 | **72.3** | **0** (sell) | 1 | +2.02% | 0 | +2.02% | 1.0286 |
| 9 | 103 | +2 | 1.659 | 0.251 | 86.9 | 0 | 0 | +1.98% | 0.2% | -0.20% | 1.0265 |
| 10 | 104 | +1 | 1.329 | 0.125 | 91.4 | 0 | 0 | +0.97% | 0 | 0 | 1.0265 |

- **Day 5's averages, by hand.** The gains so far were 1, 1, 1 and 0 (oldest to newest), with weights 0.125, 0.25, 0.5 and 1. Average gain = (1×0.125 + 1×0.25 + 1×0.5 + 0×1) / (0.125 + 0.25 + 0.5 + 1) = 0.875 / 1.875 = 0.467. The only loss was 2, today: average loss = 2 × 1 / 1.875 = 1.067. RS = 0.467 / 1.067 = 0.4375, and RSI = 100 − 100 / 1.4375 = 30.4.
- **Day 6:** the second down day pushes the RSI to 9.9, below 10, so the strategy buys at the close of 98.
- **Day 7:** the position is held from today, and the 0.2% entry cost is charged.
- **Day 8:** RSI 72.3 is above 70, so it sells at the close of 101. Day 8's return is still earned.
- **Day 9:** the 0.2% exit cost is charged.
- The trade bought at 98 and sold at 101: +3.06% before costs and +2.65% after.

With Wilder's original averaging, day 6's RSI would be 11.1 and there would be no trade: with so little history the two methods still disagree.

**Real recent days (SPY):**

| Date | Close | RSI(2) | 200-day average | Uptrend? | Position |
|---|---|---|---|---|---|
| 2026-12-03 | 739.18 | 90.6 | 732.18 | yes | 0 |
| 2026-12-04 | 728.08 | 13.1 | 732.42 | no | 0 |
| 2026-12-07 | 721.14 | **6.3** | 732.61 | **no** | 0 |
| 2026-12-08 | 724.36 | 36.7 | 732.84 | no | 0 |
| 2026-12-09 | 724.75 | 41.3 | 733.06 | no | 0 |
| 2026-12-10 | 703.50 | **4.6** | 733.13 | **no** | 0 |
| 2026-12-11 | 705.29 | 17.0 | 733.24 | no | 0 |

The RSI fell below 10 twice, but SPY was below its 200-day average, so the trend filter blocked both entries. Since 2005 the RSI(2) was below 10 on 525 days, 313 of them in an uptrend.

**The last six trades:**

| Entry date | RSI at entry | Entry price | Exit date | RSI at exit | Exit price | Days held | Return before costs |
|---|---|---|---|---|---|---|---|
| 2026-07-20 | 9.53 | 740.25 | 2026-07-31 | 79.57 | 745.18 | 9 | +0.67% |
| 2026-09-01 | 9.69 | 759.89 | 2026-09-03 | 85.10 | 771.25 | 2 | +1.50% |
| 2026-09-10 | 7.26 | 755.95 | 2026-09-17 | 73.62 | 760.71 | 5 | +0.63% |
| 2026-10-14 | 7.46 | 769.60 | 2026-10-21 | 82.40 | 773.09 | 5 | +0.45% |
| 2026-10-30 | 9.34 | 755.72 | 2026-11-04 | 82.97 | 766.81 | 3 | +1.47% |
| 2026-11-16 | 9.95 | 739.95 | 2026-11-27 | 79.06 | 728.32 | 8 | -1.57% |

Over 2005–2026: 163 trades (7.4 a year), 81% of them winners before costs, an average gain of +0.64% before costs, a median length of 4 trading days, and money invested on only 14% of days. Compare the average gain with the 0.4% that every round trip pays at the default cost.

<a id="s5-6"></a>
### 5.6 Variables

| Variable | What it holds | Value on 2026-12-11 |
|---|---|---|
| `px` | daily adjusted close | 705.29 |
| `ret` | daily return | +0.25% |
| `delta` | price change since yesterday | +1.79 |
| `gain`, `loss` | smoothed average rise and fall | |
| `rsi` | the RSI, 0 to 100 | 17.0 |
| `uptrend` | True if the price is above its 200-day average | False (average 733.24) |
| `pos` | 1 = in a trade after today's close, 0 = flat | 0 |
| `prev` | yesterday's `pos`, inside the loop | |
| `held` | the position earning today's return (`pos` shifted) | 0 |
| `strat` | daily strategy return after costs | 0 |
| `z` | the price minus its 20-day average (half-life part) | |
| `dz` | the daily change of `z` | |
| `fit` | the fitted regression (half-life part) | slope -0.0978 |

<a id="s5-7"></a>
### 5.7 Output

Two lines. The run of 2026-12-12:

```
1.436165050620105
half-life (days): 7.084990220684785
```

**Line 1: final equity.** 1 unit invested from 2005 became 1.44, a CAGR of 1.7%. That looks poor, but the money was in a trade on only 14% of days and earned 0% the rest of the time. Compare Sharpe ratios and drawdowns instead (Sharpe 0.27, maximum drawdown -16.1%, from `stats()`).

**Line 2: the half-life.** It answers: "when the price is away from its 20-day average, how many days does it take for half of that gap to disappear?". It is computed with a **linear regression**, the standard way to find the straight line that best fits a cloud of points:

```python
z = px - px.rolling(a.halflife_window).mean()     # deviation from the rolling mean
dz = z.diff().dropna()                            # change in deviation
fit = sm.OLS(dz, sm.add_constant(z.shift(1).loc[dz.index])).fit()  # dz = a + b * z_prev
print("half-life (days):", -0.693 / fit.params.iloc[1])  # how fast deviations decay
```

- **OLS** (ordinary least squares) picks the line `dz = a + b × z_yesterday` that makes the sum of the squared vertical distances between the points and the line as small as possible. `sm.add_constant` adds the intercept `a`, and `fit.params.iloc[1]` is the slope `b`.
- A negative `b` means that gaps shrink: if the price is 10 above its average today, tomorrow the gap changes by about 10 × b.
- With b = −0.1, 10% of the gap disappears each day: 10, 9, 8.1, 7.29, 6.56, 5.90, 5.31, 4.78. Half of it is gone after about 6.6 days. The formula `−ln(2) / b = −0.693 / b` gives 6.93 days, a close approximation.
- For SPY: b = −0.0978, so half-life = −0.693 / −0.0978 = **7.08 days**.

**Do not read much into this number.** A gap from a rolling average always shrinks, because the average catches up with the price, even when prices follow a pure random walk with no mean reversion at all. According to `CLAUDE.md`, SPY's half-life was 1.8, 3.6, 7.1, 14, 25 and 49 days for windows of 5, 10, 20, 40, 80 and 160 days, and a simulated random walk gave 2.2, 4.5, 9.0, 17, 34 and 65. The result mostly reflects `--halflife-window`. Do not use it as evidence of mean reversion or to choose a holding period. The trading strategy does not use it.

Error exits: an invalid option stops with exit code 2; `Not enough price data for ...` stops with exit code 1 when the history is not longer than both windows (which also catches unknown tickers).

<a id="s5-8"></a>
### 5.8 How the inputs move the outputs

The cost is the decisive input. SPY 2005–2026, other options at their defaults:

| `--cost` | Final equity | Sharpe |
|---|---|---|
| 0 | 2.76 | 0.70 |
| 0.001 | 1.99 | 0.49 |
| 0.002 (default) | 1.44 | 0.27 |
| 0.005 | 0.54 | -0.36 |

At 0.5% per trade the strategy loses money, although 81% of its trades win before costs.

- **Lower `--entry` or higher `--exit`:** fewer, longer trades.
- **Higher `--rsi-period`:** a smoother RSI, fewer extreme readings, fewer trades.
- **Shorter `--trend-window`:** the filter changes its mind more often.

<a id="s5-9"></a>
### 5.9 Pitfalls

- **Costs dominate** (5.8). An instrument listed in euros, without currency fees, changes the result a lot.
- **Mostly in cash at 0%,** so its final equity and CAGR cannot be compared with fully invested strategies.
- **The half-life is mechanical** (5.7).
- **Only the final equity is printed:** no Sharpe ratio, drawdown, trade count, benchmark or current position. There is no `--end` option.
- **No stop loss,** and the trend filter is only checked at entry.
- **Timing:** it buys at the same close that produced the signal (1.6).
- **`--exit` is not checked against `--entry`.**

---

<a id="ch6"></a>
## 6. `breakout_and_opening_range.py`: Donchian channel breakout signals (work in progress)

**In one sentence:** for every day, report whether the close broke above the highest high of the previous 55 days (a buy signal) or below the lowest low of the previous 20 days (a sell signal), and how many shares to buy so that a stop loss would cost 1% of the account.

**Status:** work in progress. It prints a signal table only: there are no positions, returns or backtest. Despite the file name, the opening-range part is not written.

<a id="s6-1"></a>
### 6.1 The idea

A **breakout** happens when the price leaves the range it has been trading in. The bet: a close above the highest price of the last few months may be the start of a new uptrend, so buy; a close below the lowest price of the last few weeks suggests the trend is over, so sell. It is another form of trend following (chapter 3), triggered by new highs instead of a 12-month return.

The range is called a **Donchian channel**, after Richard Donchian, an early trend-following trader. Its upper line is the highest high of the last N days, its lower line the lowest low of the last M days. The famous **Turtle traders** of the 1980s used exactly this rule: enter on a 55-day breakout, exit on a 20-day breakdown.

The second part is **position sizing**: deciding how many shares to buy. Instead of "always invest 10,000", the rule is "invest so that if the trade goes wrong, I lose 1% of my account". A **stop loss** is a price at which you have decided in advance to sell if the trade goes against you. Here the stop is 2 ATRs below the entry (6.2), so volatile assets get smaller positions.

<a id="s6-2"></a>
### 6.2 New terms

**True range (TR):** how much the price moved during a day, including any jump overnight. It is the largest of three distances:

1. today's high − today's low (the range within the day);
2. the absolute value of today's high − yesterday's close (a jump up overnight);
3. the absolute value of today's low − yesterday's close (a jump down overnight).

Example: yesterday closed at 100. Today the price traded between 101 and 105. The range within the day is only 4, but measured from yesterday's close the price moved up to 105, a distance of 5: TR = max(4, 5, 1) = **5**.

**Average true range (ATR):** the average of recent true ranges, a measure of how far the price typically moves in a day, in price units (dollars for QQQ). The code uses an exponentially weighted average with `span=20`, which means alpha = 2 / (20 + 1) = 0.095. Wilder's original ATR uses alpha = 1/20 = 0.05 and reacts a bit more slowly.

**Risk per trade:** the fraction of the account you accept to lose if the stop is hit. 1% is a common rule of thumb.

<a id="s6-3"></a>
### 6.3 How to run it

```bash
python breakout_and_opening_range.py                     # QQQ from 2010, 55/20 channels
python breakout_and_opening_range.py --entry-window 20 --exit-window 10   # faster channels
python breakout_and_opening_range.py --ticker EQQQ.DE --equity 10000      # EUR listing, sizing in EUR
python breakout_and_opening_range.py --risk 0.005 --stop-atr 3 --rows 10
```

<a id="s6-4"></a>
### 6.4 Inputs

| Option | Default | Allowed values | Meaning |
|---|---|---|---|
| `--ticker` | `QQQ` | Yahoo symbol | the asset |
| `--start` | `2010-01-01` | a date | first date of data |
| `--entry-window` | `55` | 1 or more | days in the upper channel (highest high) |
| `--exit-window` | `20` | 1 or more | days in the lower channel (lowest low) |
| `--atr-window` | `20` | 1 or more | span of the ATR's exponential average |
| `--equity` | `10000` | above 0 | account size, in the price's currency |
| `--risk` | `0.01` | above 0 | fraction of equity lost if the stop is hit |
| `--stop-atr` | `2.0` | above 0 | stop distance below the entry, in ATRs |
| `--rows` | `5` | 1 or more | rows of the table to print |

**`--entry-window`**: a longer window needs a bigger move to signal (a 55-day high is rarer than a 20-day high): fewer, later and more reliable entries.

**`--exit-window`**: shorter than the entry window, so trades are closed faster than they are opened (a 20-day low comes sooner than a 55-day low would).

**`--atr-window`**: larger values give a smoother ATR that changes more slowly.

**`--equity`, `--risk`, `--stop-atr`**: only affect `shares` (step 4 below). Doubling `--equity` or `--risk` doubles the shares; doubling `--stop-atr` halves them. `--equity` must be in the price's currency: QQQ is in USD, `EQQQ.DE` in EUR.

<a id="s6-5"></a>
### 6.5 Values written into the code

| Value | Meaning |
|---|---|
| `.shift(1)` on both channels | today's bar is never part of its own channel |
| strict `>` and `<` | a close exactly equal to a channel line is not a signal |
| `ewm(span=...)` | ATR smoothing, slightly faster than Wilder's |
| `.round()` | shares rounded to whole numbers |

<a id="s6-6"></a>
### 6.6 The calculation, step by step

The function `signals(df, ...)` does all the work on a DataFrame with `High`, `Low` and `Close` columns. A made-up 8-day example with `entry_window=3`, `exit_window=2` and `atr_window=3` (so alpha = 0.5), equity 10,000, risk 1% and a stop of 2 ATR:

| Day | High | Low | Close | `entry_level` | `exit_level` | `tr` | `atr` | `entry` | `exit` | `shares` |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 101 | 99 | 100 | | | 2 | 2.000 | False | False | 25 |
| 2 | 102 | 100 | 101 | | | 2 | 2.000 | False | False | 25 |
| 3 | 103 | 100 | 102 | | 99 | 3 | 2.571 | False | False | 19 |
| 4 | 102 | 99 | 100 | 103 | 100 | 3 | 2.800 | False | False | 18 |
| 5 | 105 | 101 | 104 | 103 | 99 | 5 | 3.935 | **True** | False | 13 |
| 6 | 106 | 103 | 105 | 105 | 99 | 3 | 3.460 | False | False | 14 |
| 7 | 104 | 100 | 101 | 106 | 101 | 5 | 4.236 | False | False | 12 |
| 8 | 101 | 97 | 98 | 106 | 100 | 4 | 4.118 | False | **True** | 12 |

**Step 1: the channels.**

```python
entry_level = df["High"].rolling(entry_window).max().shift(1)  # highest high of the PREVIOUS entry_window days (high55 by default)
exit_level = df["Low"].rolling(exit_window).min().shift(1)  # lowest low of the previous exit_window days (low20 by default)
```

On day 5 the entry level is the highest high of days 2 to 4: max(102, 103, 102) = 103. The `shift(1)` leaves today out; otherwise the close could never be above a high that includes today's own high. On day 8 the exit level is the lowest low of days 6 and 7: min(103, 100) = 100.

**Step 2: true range and ATR.**

```python
prev_close = df["Close"].shift(1)                 # yesterday's close
tr = pd.concat([df["High"] - df["Low"],           # today's range
                (df["High"] - prev_close).abs(),  # gap up component
                (df["Low"] - prev_close).abs()], axis=1).max(axis=1)  # gap down component
atr = tr.ewm(span=atr_window).mean()              # average true range (20-day by default)
```

Day 5: yesterday's close was 100, today's high 105 and low 101, so TR = max(4, 5, 1) = **5**, because of the jump overnight. Day 1 has no previous close, so its TR is just high − low = 2.

**Step 3: the signals.**

```python
entry = df["Close"] > entry_level                 # close breaks above the entry channel
exit_ = df["Close"] < exit_level                  # close breaks below the exit channel
```

- Day 5: close 104 > 103, so **entry = True**.
- Day 6: close 105 is equal to the new level 105, not above it, so False.
- Day 8: close 98 < 100, so **exit = True**.

`entry` and `exit` are True on **every** day the condition holds, not only the first. A real strategy would need to remember whether it is already in a trade, like the loop in chapter 5.

**Step 4: the number of shares.**

```python
shares = (risk * equity / (stop_atr * atr)).round()  # risk 1% of equity with a 2-ATR stop by default
```

Day 5: the amount at risk is 0.01 × 10,000 = 100. The stop distance is 2 × 3.935 = 7.87 per share. Shares = 100 / 7.87 = 12.7, rounded to **13**. If you buy 13 shares at 104 and the stop at 104 − 7.87 = 96.13 is hit, you lose 13 × 7.87 = 102.3, about 1% of the account (a little more, because 12.7 was rounded up).

<a id="s6-7"></a>
### 6.7 Output

The last `--rows` rows of the table, rounded to 2 decimals. The run of 2026-12-12 (QQQ, defaults):

```
             close  entry_level  exit_level     tr    atr  entry   exit  shares
Date
2026-12-07  644.16       762.86      606.23  13.13  18.42  False  False     3.0
2026-12-08  649.73       762.86      606.23   8.21  17.45  False  False     3.0
2026-12-09  653.69       762.86      606.23  13.99  17.12  False  False     3.0
2026-12-10  632.60       762.86      606.23  25.77  17.94  False  False     3.0
2026-12-11  640.57       762.86      606.23  13.61  17.53  False  False     3.0
```

| Column | Meaning | On 2026-12-11 |
|---|---|---|
| `close` | the closing price | 640.57 |
| `entry_level` | highest high of the previous 55 days: buy if the close goes above it | 762.86, set on 2026-10-06 |
| `exit_level` | lowest low of the previous 20 days: sell if the close goes below it | 606.23, set on 2026-11-20 |
| `tr` | today's true range | 13.61 |
| `atr` | average true range: QQQ typically moves about 17.53 (2.7%) a day | 17.53 |
| `entry` | True if the close is above `entry_level` | False: 122.29 below it |
| `exit` | True if the close is below `exit_level` | False: 34.34 above it |
| `shares` | size of a new trade at today's close: 1% × 10,000 / (2 × 17.53) = 2.85, rounded to 3 | 3.0 |

How to read it: QQQ sits inside its channel, so neither signal is active. The last day with `entry` = True was 2026-10-06 and the last with `exit` = True was 2026-11-20. Since 2010, `entry` was True on about 12% of days and `exit` on about 5%. The 3 shares would be worth 3 × 640.57 = 1,922 dollars, 19% of the account, with a stop at 640.57 − 2 × 17.53 = 605.51. If the stop were hit the loss would be 3 × 35.06 = 105 dollars, slightly more than 1% because 2.85 was rounded up to 3.

Error exits: an invalid option stops with exit code 2; `No price data...` and `Not enough data...` stop with exit code 1.

<a id="s6-8"></a>
### 6.8 Variables

| Variable | Meaning |
|---|---|
| `df` | daily bars with `Open`, `High`, `Low`, `Close` and `Volume` columns |
| `entry_level`, `exit_level` | the channel lines |
| `prev_close` | yesterday's close |
| `tr`, `atr` | true range and its average |
| `entry`, `exit_` | the breakout conditions (`exit_` has a trailing underscore because `exit` is already a name in Python) |
| `shares` | position size for a new trade |
| `out` | the table returned by `signals()` |

<a id="s6-9"></a>
### 6.9 How the inputs move the outputs

- A longer `--entry-window` raises `entry_level`, so there are fewer `entry` days. A shorter `--exit-window` puts `exit_level` closer to the price, so there are more `exit` days.
- `--atr-window` changes how fast `atr` follows the market, and through it `shares`.
- `shares` is proportional to `--equity × --risk` and inversely proportional to `--stop-atr × atr`.

<a id="s6-10"></a>
### 6.10 Pitfalls and what is missing

- **No backtest.** According to `CLAUDE.md`, a scratch version (100% invested while in a trade, no stop, cost 0.2%) on QQQ from 2013-02 to 2026-11 ended at 2.26 (CAGR 6.1%, Sharpe 0.56, worst month-end drawdown -19%, invested on 59% of days, about 2.5 trades a year), against 10.9 for buying and holding QQQ.
- **The stop only sizes the trade;** nothing actually sells at the stop.
- **Sizing:** `--equity` is fixed (no compounding), and nothing caps the position at 100% of the account: a very calm asset could get a position larger than the account, which Trading 212 Invest cannot do. Shares are rounded to whole numbers, although Trading 212 allows fractional shares.
- **The opening range is not written.** An **opening range breakout** watches the high and low of the first part of the trading day (say the first 30 minutes) and buys if the price later breaks above that high. It needs **intraday** data (prices every minute or hour), and Yahoo only serves the last 60 days of bars shorter than one hour and the last 730 days of hourly bars: too little history for a backtest.

---

<a id="ch7"></a>
## 7. `pairs_trading.py`: is Coca-Cola tied to PepsiCo? (work in progress)

**In one sentence:** test whether the prices of two stocks are bound together (cointegrated), fit the ratio between them, and compute when the gap between them is unusually wide.

**Status:** work in progress. It prints only the test's p-value. The trading signals are computed and then thrown away; there is no backtest.

<a id="s7-1"></a>
### 7.1 The idea

**Pairs trading:** find two assets whose prices move together because the same forces drive them. Coca-Cola and PepsiCo sell similar products to the same customers and face the same costs. Now and then their prices drift apart for no lasting reason. When the gap is unusually wide, buy the one that is relatively cheap and short the one that is relatively expensive; close both when the gap is back to normal. The profit comes from the gap closing, whether the market as a whole rises or falls: a **market-neutral** strategy.

Everything depends on one question: is the gap really pulled back to normal, or can the two prices drift apart for good? The cointegration test checks exactly that.

<a id="s7-2"></a>
### 7.2 New terms

**Spread:** the gap between the two prices. The two stocks have different price levels and react with different strength, so the spread is defined with a **hedge ratio** β (beta) and a constant α (alpha):

```
spread = a - β × b - α          (a and b are the two (log) prices)
```

**Linear regression (OLS):** the method that finds α and β. Picture a scatter plot with `b` on the horizontal axis and `a` on the vertical axis, one point per day. OLS (ordinary least squares) draws the straight line `a = α + β × b` that makes the sum of the squared vertical distances from the points to the line as small as possible. β is the slope (how much `a` moves when `b` moves by 1), α the intercept (where the line crosses the vertical axis). The vertical distances are the **residuals**, which here are the spread.

Example with five points:

| `b` | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| `a` | 2.1 | 3.9 | 6.2 | 7.8 | 10.0 |

OLS gives α = 0.09 and β = 1.97: the line `a = 0.09 + 1.97 × b`. The residuals are 0.04, -0.13, 0.20, -0.17 and 0.06. They average exactly zero, which OLS with an intercept always guarantees on the data it was fitted to.

**Log prices:** the script works with `ln(price)`. A difference of 0.01 in log price is about a 1% difference in price, so β is about percentage moves: β = 0.69 means that when PepsiCo moves 1%, Coca-Cola tends to move 0.69%.

**Stationary series:** a series that keeps returning to a fixed average, with swings of a stable size. The opposite is a **random walk**, where each step is random and the series has no tendency to return anywhere. Stock prices behave roughly like random walks.

**Cointegration:** two series that are each random walks, but whose spread is stationary. The classic picture is a drunk person walking a dog on a leash. Each wanders unpredictably, but the leash stops them from drifting far apart. If KO and PEP are cointegrated, the spread is the length of the leash: it varies, but it keeps coming back.

**The Engle–Granger test** (Robert Engle and Clive Granger, 1987) tests cointegration in two steps. First, regress `a` on `b` with OLS. Second, test whether the residuals (the spread) are stationary, with an augmented Dickey–Fuller (ADF) test, which checks whether the spread tends to be pulled back towards its average. The result is a **test statistic** (the more negative, the stronger the pull back) and a p-value.

**p-value:** if the pair were **not** cointegrated, how often would random data look at least this convincing? A small p-value means "this would rarely happen by chance", so you reject "not cointegrated". The usual threshold is 0.05 (5%). An analogy: you suspect a coin is unfair, toss it 10 times and get 9 heads. A fair coin gives 9 or more heads only 1.1% of the time, so p = 0.011, and you doubt the coin. With p = 0.10 (a one-in-ten chance) you would not be convinced.

**z-score:** how many standard deviations a value is away from its average:

```
z = (value - mean) / standard deviation
```

Example: today's spread is 0.055, its recent mean 0.010 and its standard deviation 0.020, so z = (0.055 − 0.010) / 0.020 = **2.25**: unusually high. For bell-shaped (normally distributed) data, about 95% of values lie between z = -2 and +2, which is why ±2 is a popular entry level.

**Long and short the spread:**

- **long the spread** when z < -entry (the spread is unusually low): buy `a` and short β × `b`, betting that the spread will rise;
- **short the spread** when z > +entry (unusually high): short `a` and buy β × `b`, betting that it will fall.

<a id="s7-3"></a>
### 7.3 How to run it

```bash
python pairs_trading.py                                  # KO/PEP, formation 2018-2021
python pairs_trading.py --ticker-a XOM --ticker-b CVX --start 2015-01-01 --formation-end 2019-12-31
python pairs_trading.py --z-window 20 --entry 1.5 --exit 0.25
```

<a id="s7-4"></a>
### 7.4 Inputs

| Option | Default | Allowed values | Meaning |
|---|---|---|---|
| `--ticker-a` | `KO` | Yahoo symbol | first leg, the `a` in `a = α + β × b` |
| `--ticker-b` | `PEP` | a different symbol | second leg, the hedge |
| `--start` | `2018-01-01` | a date | first date of data and of the formation window |
| `--formation-end` | `2021-12-31` | after `--start` | last date (included) used to test and fit the pair |
| `--z-window` | `60` | 2 or more | days in the rolling mean and standard deviation of the z-score |
| `--entry` | `2.0` | above `--exit` | open a trade when the absolute z-score is above this |
| `--exit` | `0.5` | above 0, below `--entry` | close it when the absolute z-score is below this |

**`--ticker-a`, `--ticker-b`**: the order matters, because `a` is regressed on `b`. Swapping them gives a different β and a different p-value.

**`--start`, `--formation-end`**: the **formation window**, the period used to test and fit the pair. Everything after `--formation-end`, up to today, is out of sample. A longer window gives more reliable estimates but may mix different market conditions.

**`--z-window`**: the number of recent days used for the spread's mean and standard deviation. A shorter window makes the z-score adapt faster to a drifting spread, but it also forgets the long-run relationship faster.

**`--entry`, `--exit`**: the z-score thresholds. They only affect the unused signals, so they change nothing in the output yet.

<a id="s7-5"></a>
### 7.5 Values written into the code

| Value | Meaning |
|---|---|
| `MIN_FORMATION_DAYS = 30` | the test needs at least 30 common trading days in the formation window |
| `coint()` settings | statsmodels' defaults: a constant in the regression, the number of lags in the ADF test chosen automatically |
| 0.05 | the usual p-value threshold, mentioned only in a comment |

<a id="s7-6"></a>
### 7.6 The calculation, step by step (real numbers, defaults)

**Step 1: the data.**

```python
raw = yf.download(tickers, start=args.start, auto_adjust=True, progress=False)["Close"]  # daily closes, one column per ticker
px = np.log(raw[tickers].dropna())                # log prices, only days where both legs traded
a, b = px[args.ticker_a], px[args.ticker_b]       # the two legs
```

There are 2,249 common trading days from 2018-01-02 to 2026-12-11. On 2026-12-11 KO closed at 94.18 (log 4.5452) and PEP at 133.97 (log 4.8976).

**Step 2: the cointegration test on the formation window.**

```python
formation = slice(args.start, args.formation_end) # fit on this window only
t_stat, pvalue, _ = coint(a[formation], b[formation])  # test: is a - beta*b stationary?
print("cointegration p-value:", pvalue)           # < 0.05 -> candidate pair
```

The formation window holds 1,008 days. `coint` returns three things: the test statistic (-3.05), the p-value (0.0995) and the critical values (-3.91 for 1%, -3.34 for 5%, -3.05 for 10%). The statistic only just reaches the 10% critical value and is well short of the 5% one: **not convincing**. If KO and PEP were not cointegrated, a result like this would still appear about 10% of the time.

**Step 3: the hedge ratio.**

```python
fit = sm.OLS(a[formation], sm.add_constant(b[formation])).fit()  # a = alpha + beta*b
alpha, beta = fit.params                          # intercept and hedge ratio
```

α = **0.511** and β = **0.687**: over 2018–2021, `ln(KO) ≈ 0.511 + 0.687 × ln(PEP)`.

**Step 4: the spread** over the whole period, with α and β frozen at their formation-window values:

```python
spread = a - beta * b - alpha                     # spread over the full period
```

On 2026-12-11: 4.5452 − 0.687 × 4.8976 − 0.511 = **0.672**. In the formation window the spread averaged exactly 0 (OLS guarantees it), so today it is far from its 2018–2021 average: the relationship has changed since then.

**Step 5: the rolling z-score.**

```python
z = (spread - spread.rolling(args.z_window).mean()) / spread.rolling(args.z_window).std()  # rolling z-score
```

Each day, the spread is compared with its own last 60 days, not with the formation window. On 2026-12-11: z = **0.99**. The rolling window hides the big drift of step 4: it only says that the spread is a little above its recent level.

**Step 6: the signals, then nothing.**

```python
long_spread = z < -args.entry                     # spread too low: buy a, short beta x b
short_spread = z > args.entry                     # spread too high: short a, buy beta x b
exit_ = z.abs() < args.exit                       # close when spread is back near its mean
```

These three True/False series are computed and discarded; `main()` ends here. For illustration: from 2022 to 2026-12-11 (1,241 days), `long_spread` was True on 75 days, `short_spread` on 95 and `exit_` on 169.

<a id="s7-7"></a>
### 7.7 Variables

| Variable | Meaning | Value |
|---|---|---|
| `raw` | daily adjusted closes of both legs | KO 94.18, PEP 133.97 on 2026-12-11 |
| `px` | log prices, common days only | |
| `a`, `b` | the two legs' log prices | 4.5452, 4.8976 |
| `formation` | the date range of the formation window | 2018-01-01 to 2021-12-31 |
| `n_form` | days in the formation window | 1,008 |
| `t_stat`, `pvalue` | results of the cointegration test | -3.05, 0.0995 |
| `fit`, `alpha`, `beta` | the regression, its intercept and its slope | 0.511, 0.687 |
| `spread` | `a − β × b − α` for every day | 0.672 |
| `z` | rolling 60-day z-score of the spread | 0.99 |
| `long_spread`, `short_spread`, `exit_` | the unused signals | all False on 2026-12-11 |

<a id="s7-8"></a>
### 7.8 Output

```
cointegration p-value: 0.09946590349727885
```

One number: the p-value of the Engle–Granger test on the formation window. Below 0.05 suggests a pair worth studying further; 0.099 does not qualify.

Error exits: an invalid option stops with exit code 2 (for example `need 0 < --exit < --entry`); `No price data for ...` and `Not enough data: N formation days (need 30), ...` stop with exit code 1.

<a id="s7-9"></a>
### 7.9 Pitfalls

- **No backtest yet;** `--entry` and `--exit` change nothing that is printed.
- **Shorting is needed** for both trade directions, and Trading 212 Invest cannot short.
- **KO/PEP is not reliably cointegrated.** According to `CLAUDE.md`, over 4-year windows the p-value was 0.61 (2005–08), 0.45 (2009–12), 0.046 (2013–16), 0.45 (2015–18), 0.099 (2018–21), 0.042 (2020–23), 0.17 (2022–25) and 0.85 (2023–26), while β moved between 1.53 and -1.00.
- **Multiple testing:** test 20 unrelated pairs at the 5% level and about one will pass by pure chance. Confirm a candidate on a later window.
- **The z-score also covers the formation window,** where the fit is in-sample. Only the days after `--formation-end` are out of sample.
- **The frozen hedge ratio goes out of date** (step 4), and the rolling z-score hides it (step 5).

---

<a id="ch8"></a>
## 8. `backtesting/backtest_pair_trading.py`: Chan's gold pair trade (GLD/GDX)

**In one sentence:** a complete pairs-trading backtest of gold (GLD) against gold miners (GDX), fitted on one year of data and tested on the next seven months, reproducing Example 3.6 of Ernest Chan's book *Quantitative Trading* (2008).

**Status:** complete backtest, with a chart and a check for look-ahead bias.

<a id="s8-1"></a>
### 8.1 The idea

Gold miners earn more when gold is expensive, so the price of a basket of gold-mining shares (GDX) tends to follow the price of gold (GLD). The strategy trades the spread between them, as described in chapter 7:

1. **Training set** (the first 252 trading days, about a year): fit the hedge ratio, and measure the spread's mean and standard deviation.
2. **Whole period:** compute the spread's z-score with those fixed numbers.
3. **Trade:** buy the spread when z ≤ -2, short it when z ≥ +2, close when the absolute z is ≤ 1, and otherwise keep the position.
4. **Measure** the Sharpe ratio separately on the training set (in-sample) and on the **test set**, the remaining days (out of sample).

How it differs from `pairs_trading.py` (chapter 7):

| | `pairs_trading.py` | `backtest_pair_trading.py` |
|---|---|---|
| Prices | log prices | plain prices, in dollars |
| Regression | with an intercept α | **without** an intercept |
| z-score | rolling 60-day mean and standard deviation | **fixed** mean and standard deviation from the training set |
| Fit window | `--start` to `--formation-end` (dates) | the first `--train-days` rows |
| Cointegration test | yes | no |
| Positions | none | 1 dollar long one leg and 1 dollar short the other |
| Backtest | no | yes: P&L, Sharpe ratios, trade count, look-ahead check, chart |

<a id="s8-2"></a>
### 8.2 How to run it

```bash
python backtesting/backtest_pair_trading.py                                   # Chan's setup: GLD/GDX, 2006-05-23 to 2007-12-31
python backtesting/backtest_pair_trading.py --params 2,1 1,0.5 1.5,0.5 --cost 0.0005
python backtesting/backtest_pair_trading.py --ticker-a XOM --ticker-b CVX --start 2015-01-01 --end 2020-01-01
```

At the end the script opens a chart window and only finishes when you close it. `MPLBACKEND=Agg python backtesting/backtest_pair_trading.py` saves the chart without opening a window.

<a id="s8-3"></a>
### 8.3 Inputs

| Option | Default | Allowed values | Meaning |
|---|---|---|---|
| `--ticker-a` | `GLD` | a symbol | first leg, the y of the regression |
| `--ticker-b` | `GDX` | a different symbol | second leg, the hedge |
| `--start` | `2006-05-23` | a date | first date (GDX started trading in May 2006) |
| `--end` | `2008-01-01` | after `--start` | end date, exclusive |
| `--train-days` | `252` | 2 or more | trading days in the training set |
| `--params` | `2,1 1,0.5` | `ENTRY,EXIT` pairs with 0 ≤ exit < entry | z-score thresholds to test; the first pair is charted |
| `--cost` | `0.0` | 0 or more | one-way cost per dollar traded |
| `--lookahead-cutoff` | `60` | 1 or more | days removed in the look-ahead check |

**`--ticker-a`, `--ticker-b`**: the pair, converted to upper case.

**`--start`, `--end`**: the period. It must contain more than `train-days + lookahead-cutoff` common trading days (312 with the defaults).

**`--train-days`**: where the split falls. With the defaults the test set starts on 2007-05-24 and has 153 days. More training days give more reliable fitted numbers but a shorter test.

**`--params`**: each `ENTRY,EXIT` pair is one variant of the strategy: `2,1` means enter when the absolute z-score is at least 2, exit when it is at most 1. Repeated pairs are dropped. Every pair gets a row in the results table; only the first gets the chart.

**`--cost`**: charged on every dollar bought or sold, in each leg. Opening a position trades 1 dollar in each leg (2 dollars in all), closing it another 2, and reversing from long to short 4. At `--cost 0.0005` (5 bp), a reversal costs 4 × 0.0005 = 0.002 dollars.

**`--lookahead-cutoff`**: see step 9 below.

**Local data files.** If both `GLD.xls` and `GDX.xls` (or `.xlsx` or `.csv` files) are in the `backtesting/` folder, the script reads them instead of downloading. It takes the dates from the first column and the adjusted close from the **last** column. Current Yahoo CSV files end with a `Volume` column, which would silently be read as the price.

<a id="s8-4"></a>
### 8.4 Values written into the code

The defaults are constants at the top of the file: `TICKER_A`, `TICKER_B`, `START`, `END`, `TRAIN_DAYS`, `PARAM_SETS`, `COST_PER_DOLLAR` and `LOOKAHEAD_CUTOFF`. Also fixed: the position size (1 dollar per leg), 252 in the Sharpe ratio, the data folder (the script's own folder) and the chart's file name, `chan_example_3_6.png`.

<a id="s8-5"></a>
### 8.5 The functions

| Function | What it does |
|---|---|
| `read_chan_file(path)` | reads one local price file into a Series of prices indexed by date |
| `find_local_file(ticker)` | looks for `TICKER.xls`, `.xlsx` or `.csv` next to the script |
| `load_prices(ticker_a, ticker_b, start, end)` | reads local files or downloads from Yahoo; keeps the days where both legs have a price, from `start` up to (not including) `end` |
| `sharpe(daily_pnl)` | `√252 × mean / std` |
| `backtest(prices, entry_z, exit_z, train_days, cost)` | the whole strategy; returns a dictionary of results (8.9) |
| `lookahead_check(prices, entry_z, exit_z, cutoff, train_days)` | the look-ahead test; True means clean |
| `plot_results(...)` | the 3-panel chart |
| `parse_entry_exit(text)` | turns `"2,1"` into `(2.0, 1.0)` and checks it |
| `parse_args()`, `main()` | the command line and the main program |

<a id="s8-6"></a>
### 8.6 The calculation, step by step (real numbers, defaults)

**Step 1: prices.** 405 common trading days from 2006-05-23 to 2007-12-31. On the first day GLD closed at 66.38 and GDX at 32.21.

**Step 2: the split.** Rows 0 to 251 are the training set (up to 2007-05-23), rows 252 to 404 the test set (from 2007-05-24).

**Step 3: the hedge ratio, training set only, without an intercept.**

```python
hedge_ratio = (a_tr * b_tr).sum() / (b_tr ** 2).sum()  # OLS slope of a on b with no intercept, like Chan's ols(cl1, cl2)
```

This is the OLS slope when the line is forced through zero (`a = β × b`, with no α). A small example with three days, GLD at 60, 62 and 64 and GDX at 31, 32 and 34:

```
Σ(a × b) = 60×31 + 62×32 + 64×34 = 1,860 + 1,984 + 2,176 = 6,020
Σ(b²)    = 31² + 32² + 34²     =   961 + 1,024 + 1,156 = 3,141
hedge ratio = 6,020 / 3,141 = 1.9166
```

On the real training set: 519,561.9 / 271,118.9 = **1.9164**, so hold 1.92 GDX shares for each GLD share. Because GDX cost about half as much as GLD, 1.92 GDX shares were worth 0.99 times one GLD share on average: the two legs are roughly equal in dollars. Chan's book reports 1.6766 with prices downloaded in 2007; Yahoo's adjusted prices have changed since (1.2).

**Step 4: the spread and its fixed z-score.**

```python
spread = a - hedge_ratio * b                      # spread = GLD - hedgeRatio * GDX, for every day
spread_mean = spread.iloc[train].mean()           # average spread, training set only
spread_std = spread.iloc[train].std()             # standard deviation, training set only (N-1, as MATLAB's std)
z = (spread - spread_mean) / spread_std           # z-score of the spread
```

The training mean is 0.052 and the training standard deviation 1.949. On the first day: spread = 66.38 − 1.9164 × 32.214 = 4.646, and z = (4.646 − 0.052) / 1.949 = **2.36**.

The mean and standard deviation are **frozen**: the same 0.052 and 1.949 are used for every day of the test set. In the test set the spread actually averaged 1.69, with a standard deviation of 2.98, so z drifted upward and reached 4.6.

**Step 5: positions.**

```python
longs = z <= -entry_z                             # spread unusually low: buy the spread
shorts = z >= entry_z                             # spread unusually high: short the spread
exits = z.abs() <= exit_z                         # spread back near its mean: close any position
positions = pd.DataFrame(np.nan, index=prices.index, columns=prices.columns)  # NaN = "no new instruction today"
positions.loc[shorts] = [-1.0, 1.0]               # short the spread: -1 dollar of GLD, +1 dollar of GDX
positions.loc[longs] = [1.0, -1.0]                # buy the spread: +1 dollar of GLD, -1 dollar of GDX
positions.loc[exits] = [0.0, 0.0]                 # exit signal: hold nothing (set last, so it wins)
positions = positions.ffill().fillna(0.0)         # carry yesterday's position forward; flat before the first signal
```

A day gets a new instruction (short, long or flat) only when a threshold is crossed; otherwise it stays NaN, and `ffill()` carries the previous position forward. NaNs before the first instruction become 0 (flat). Made-up z-scores with entry 2 and exit 1:

| Day | z | Instruction | Position (GLD, GDX) | Trade? |
|---|---|---|---|---|
| 1 | 0.5 | exit (absolute z ≤ 1) | 0, 0 | |
| 2 | 1.5 | none | 0, 0 (carried) | |
| 3 | 2.1 | short the spread | -1, +1 | yes |
| 4 | 1.8 | none | -1, +1 (carried) | |
| 5 | 1.2 | none | -1, +1 (carried) | |
| 6 | 0.9 | exit | 0, 0 | yes |
| 7 | -0.5 | exit | 0, 0 | |
| 8 | -2.2 | long the spread | +1, -1 | yes |
| 9 | -1.5 | none | +1, -1 (carried) | |
| 10 | -0.8 | exit | 0, 0 | yes |

Between the exit band (1) and the entry band (2) nothing changes. That gap stops the strategy from trading back and forth when z hovers around one level.

Positions are in **dollars per leg**, not shares: 1 dollar in the long leg and 1 dollar in the short leg, whatever the hedge ratio. The hedge ratio builds the spread; it does not size the trade.

**Step 6: daily P&L.**

```python
daily_ret = prices.pct_change()                   # daily % return of each leg
pnl = (positions.shift(1) * daily_ret).sum(axis=1, min_count=1)  # yesterday's positions x today's returns, both legs added
trading_cost = cost * positions.diff().abs().sum(axis=1)  # cost of every dollar bought or sold that day (0 by default)
pnl = pnl - trading_cost                          # P&L after costs
```

The real first days (cost 0). Because z was 2.36 on the first day, the backtest starts out short the spread:

| Date | z | Position at the close (GLD, GDX) | GLD return | GDX return | P&L | Cumulative |
|---|---|---|---|---|---|---|
| 2006-05-23 | 2.36 | -1, +1 | | | | |
| 2006-05-24 | 2.37 | -1, +1 | -3.50% | -3.79% | -0.0030 | -0.0030 |
| 2006-05-25 | 1.19 | -1, +1 | +1.00% | +4.93% | +0.0393 | +0.0363 |
| 2006-05-26 | 1.21 | -1, +1 | +0.62% | +0.60% | -0.0002 | +0.0361 |
| 2006-05-30 | 1.53 | -1, +1 | +0.02% | -0.99% | -0.0100 | +0.0261 |
| 2006-05-31 | 0.51 | 0, 0 (exit) | -1.35% | +1.78% | +0.0313 | +0.0575 |
| 2006-06-01 | -0.08 | 0, 0 | -2.60% | -0.82% | 0 | +0.0575 |

On 2006-05-25, for example: −1 × (+1.00%) + 1 × (+4.93%) = **+3.93%** of 1 dollar, so a P&L of 0.0393 dollars. On 05-31 the exit happens at the close, so that day's P&L still comes from the short position held during the day.

For the costs, `positions.diff().abs().sum(axis=1)` is the number of dollars traded that day, over both legs: 2 for an entry or an exit, 4 for a reversal.

**Step 7: the number of trades.**

```python
"trades": int((positions.diff().abs().sum(axis=1) > 0).sum()),  # number of days on which the position changed
```

Days on which the position changed: an entry, an exit or a reversal each count once. With entry 2 and exit 1 there were 14 (the free short on the very first day is not counted, see 8.11).

**Step 8: the Sharpe ratios.**

```python
"sharpe_train": sharpe(pnl.iloc[train].iloc[1:]),  # Sharpe on the training set, skipping day 1 (trainset(2:end))
"sharpe_test": sharpe(pnl.iloc[test]),            # Sharpe on the test set
```

`sharpe(x) = √252 × mean(x) / std(x)`. Training set: mean daily P&L 0.000787, standard deviation 0.00536, Sharpe **2.33**. Test set: 0.000552 and 0.00945, Sharpe **0.93**. Days without a position count as 0 P&L and are included.

No risk-free rate is subtracted. The code's reasoning: the strategy is dollar-neutral (as much long as short), so it finances itself and ties up no cash that could have earned interest instead.

**Step 9: the look-ahead check.**

```python
full = backtest(prices, entry_z, exit_z, train_days)["positions"]                # positions computed from all the data
cut = backtest(prices.iloc[:-cutoff], entry_z, exit_z, train_days)["positions"]  # positions with the last `cutoff` days removed
return full.iloc[:-cutoff].equals(cut)                                           # same positions on the shared days = no look-ahead bias
```

The idea: a position on a given day must not depend on later prices. So the backtest runs twice, once on all 405 days and once with the last 60 days removed, and the positions on the 345 days both runs share must be identical. If a later price had leaked into an earlier decision, removing it would change that decision.

A demonstration: a deliberately broken version that fits the hedge ratio, mean and standard deviation on **all** the days (test set included) fails this check, with positions differing on 17 days. The real script passes, because everything it fits comes from the first 252 days, which the cut never touches.

**Step 10: the chart** (8.8).

<a id="s8-7"></a>
### 8.7 Output

The run of 2026-12-12:

```
Downloading GLD and GDX from Yahoo Finance
Data: 2006-05-23 to 2007-12-31, 405 trading days
Training set: first 252 days; test set: 2007-05-24 onwards

Hedge ratio: 1.9164 shares of GDX per share of GLD (book: 1.6766 with Chan's files; today's Yahoo prices give a higher number)
On average, 1.92 GDX shares were worth 0.99x one GLD share

 Entry   Exit  Trades  Sharpe train  Sharpe test  Look-ahead bias
   2.0    1.0      14          2.33         0.93       none found
   1.0    0.5      40          2.87         1.39       none found

Book: entry 2 / exit 1 -> about 2.3 (train) and 1.5 (test); entry 1 / exit 0.5 -> 2.9 and 2.1.

Chart saved to <project folder>/backtesting/chan_example_3_6.png
```

| Line | Meaning |
|---|---|
| `Downloading...` or `Reading...` | where the prices came from |
| `Data:` | first and last day, and the number of common trading days |
| `Training set:` | the first day of the test set |
| `Hedge ratio:` | GDX shares per GLD share, fitted on the training set |
| `On average...` | the dollar value of that many GDX shares relative to one GLD share; close to 1 means the two legs are about equal in dollars |
| the table | one row per `--params` pair |
| `Entry`, `Exit` | the thresholds |
| `Trades` | days on which the position changed |
| `Sharpe train` | Sharpe ratio on the training set: in-sample, since the fit used the same days |
| `Sharpe test` | Sharpe ratio on the test set: out of sample |
| `Look-ahead bias` | `none found` if the check passed, `FOUND` otherwise |
| `Book:` | Chan's published numbers, printed only for the default setup |

The training Sharpe ratios match the book. The test ones are lower (0.93 against 1.5, and 1.39 against 2.1), because Yahoo's adjusted prices differ from Chan's 2007 files. With `--cost 0.0005`, the first row becomes 2.28 (train) and 0.85 (test).

<a id="s8-8"></a>
### 8.8 Reading the chart

Three panels share the date axis, and a vertical black line marks the start of the test set.

1. **Spread** (`GLD − 1.9164 × GDX`, in dollars). It swings around 0 during the training year, then rises: in the test set it averages 1.69, well above the training average of 0.05.
2. **z-score**, with dashed red lines at ±2 (entry) and dotted grey lines at ±1 (exit). Each crossing of a red line opens a trade; each return inside the grey band closes it.
3. **Cumulative P&L** per 1 dollar in each leg: a running sum (`cumsum`) of the daily P&L, starting at 0. It is not a compounded curve. Flat stretches are days without a position; steps are trades.

**A display bug:** the third panel's title is meant to read `Cumulative P&L per $1 in each leg (cost per $ traded: 0)`. The plotting library (matplotlib) treats text between two dollar signs as a mathematical formula, so the title comes out garbled, as `Cumulative P&L per 1ineachleg(costper traded: 0)` with part of it in italics. The numbers in the chart are not affected.

According to `CLAUDE.md`, the default run's curve comes from 8 trades (cost 0):

| Trade | Days with P&L | Curve | Trade P&L |
|---|---|---|---|
| short | 2006-05-24 to 05-31 | 0 → 0.057 | +0.057 |
| short | 2006-06-13 to 06-14 | → 0.110 | +0.053 |
| long | 2006-09-05 to 09-11 | → 0.163 | +0.053 |
| long | 2006-12-01 to 12-22 | → 0.198 | +0.034 |
| none | Dec 2006 to Aug 2007 (across the split) | flat | 0 |
| short | 2007-08-15 to 09-11 | dips to 0.126 (z rose to 4.3), → 0.243 | +0.045 |
| long | 2007-11-01 | → 0.269 | +0.026 |
| short | 2007-11-27 to 11-28 | → 0.308 | +0.039 |
| short, still open | from 2007-12-05 | peak 0.325, low 0.241, end 0.282 | -0.026 |

**How much did it make?** The final 0.282 is 0.282 dollars per 1 dollar in each leg. That is 28% of one leg over 1.6 years, 14% of the 2 dollars of gross exposure, or about 19% of the roughly 1.5 dollars a broker would require (cash for the long leg plus 50% margin for the short). Only the test part, +0.085 in about 7 months, is out of sample.

<a id="s8-9"></a>
### 8.9 Variables: the dictionary returned by `backtest()`

| Key | Meaning | Default run |
|---|---|---|
| `hedge_ratio` | GDX shares per GLD share | 1.9164 |
| `spread` | `a − hedge_ratio × b` for every day, in dollars | 4.646 on day 1 |
| `z` | z-score with the training mean and standard deviation | 2.36 on day 1 |
| `positions` | dollars in each leg each day (a DataFrame with a GLD and a GDX column) | -1, +1 on day 1 |
| `pnl` | daily P&L per 1 dollar in each leg | |
| `trades` | days with a change of position | 14 |
| `sharpe_train`, `sharpe_test` | the Sharpe ratios | 2.33, 0.93 |

Inside `backtest()` there are also `a` and `b` (the two price columns), `train` and `test` (row ranges), `a_tr` and `b_tr` (training prices), `spread_mean`, `spread_std`, `longs`, `shorts`, `exits` (True/False for each day), `daily_ret` and `trading_cost`.

<a id="s8-10"></a>
### 8.10 How the inputs move the outputs

- **A lower entry threshold** gives more trades, each catching a smaller move: entry 1 / exit 0.5 makes 40 trades against 14.
- **A higher exit threshold** closes trades sooner.
- **`--cost`** lowers the Sharpe ratio, more so with more trades.
- **`--train-days`** moves the split: a longer training set fits better but leaves a shorter test.
- **Other periods** (from `CLAUDE.md`): the strategy did not hold up. In 2008–2009, with the same first-year fit, every threshold pair tested had a Sharpe of only 0.08 to 0.14, and some held one trade open for two years, because the spread drifted away from the frozen training mean. In 2023–2025, with two years of training, every pair in the sweep lost money in the test year: gold rallied, the miners moved even more, and the fit broke.

<a id="s8-11"></a>
### 8.11 Pitfalls

- **Yahoo's adjusted prices differ from the book's,** hence the different hedge ratio and test results.
- **A short, drifting test set** (153 days): the frozen statistics go stale.
- **The first day's position is free and uncounted.** z was 2.36 on 2006-05-23, so the run starts short, but `positions.diff()` is NaN on the first row, so that entry pays no cost and is missing from `Trades`.
- **The training Sharpe is in-sample.** Only the test Sharpe is out of sample, and choosing `--params` by the test Sharpe makes it in-sample too (chapter 9).
- **The look-ahead check is narrow.** It cannot catch the "trade at the same close" assumption (1.6).
- **A fixed stake, reset every day.** Each day's P&L is ±1 × that day's return, as if each leg were topped up or trimmed back to exactly 1 dollar at every close, for free. Real positions keep their number of shares, so their dollar value drifts. The P&L is summed, never compounded.
- **Shorting is needed;** borrowing costs are ignored and the proceeds of the short sale earn 0%.
- **Local files must end with the adjusted close** (8.3).
- **The chart title is garbled** (8.8), and every run overwrites `backtesting/chan_example_3_6.png`.

---

<a id="ch9"></a>
## 9. `backtesting/sweep_thresholds.py`: testing many entry/exit thresholds

**In one sentence:** run the GLD/GDX backtest of chapter 8 for every combination of entry and exit thresholds, and show the training and test Sharpe ratios side by side.

**Status:** complete. It imports `backtest_pair_trading.py`, so both files must stay in the same folder.

<a id="s9-1"></a>
### 9.1 The idea

Chan calls this a **sensitivity analysis**: how sensitive are the results to the choice of thresholds? If only one precise combination works and its neighbours fail, the apparent edge is probably luck. If a whole region of combinations works on the training set, the idea is more robust.

It also shows the danger of choosing parameters by their test results (9.5).

<a id="s9-2"></a>
### 9.2 How to run it

```bash
python backtesting/sweep_thresholds.py                                   # entries 1 1.5 2 2.5 3, exits 0 0.5 1
python backtesting/sweep_thresholds.py --entries 1 1.5 2 --exits 0 0.5 --cost 0.0005
```

<a id="s9-3"></a>
### 9.3 Inputs

| Option | Default | Meaning |
|---|---|---|
| `--entries` | `1 1.5 2 2.5 3` | entry thresholds to try (0 or more; duplicates dropped, sorted) |
| `--exits` | `0 0.5 1` | exit thresholds to try (0 or more; at least one must be below an entry) |
| `--ticker-a`, `--ticker-b`, `--start`, `--end`, `--train-days`, `--cost` | as in chapter 8 | passed on to `load_prices()` and `backtest()` |

Every entry is combined with every exit, which makes a **grid** (built with `itertools.product`), and combinations with exit ≥ entry are skipped. The defaults give 5 × 3 = 15 combinations, minus the skipped 1.0/1.0: **14**.

<a id="s9-4"></a>
### 9.4 The calculation

1. Load the prices once with `ce.load_prices()` (`ce` is the name under which the chapter 8 script is imported).
2. For each (entry, exit) pair with exit below entry, call `ce.backtest()` and keep `trades`, `sharpe_train` and `sharpe_test`.
3. `np.errstate(...)` silences the warning raised when a pair never trades in a period (0 divided by 0); its Sharpe ratio then shows as `NaN`.
4. Print the full table, then two **pivot tables** (grids with entries as rows and exits as columns), then the best pair **by training Sharpe**.

The look-ahead check and the chart are not run.

<a id="s9-5"></a>
### 9.5 Output (run of 2026-12-12, defaults)

```
All combinations:
 entry  exit  trades  sharpe_train  sharpe_test
   1.0   0.0      10          2.59         1.41
   1.0   0.5      40          2.87         1.39
   1.5   0.0       8          2.09         2.16
   1.5   0.5      26          2.75         1.77
   1.5   1.0      42          2.38         2.99
   2.0   0.0       4          1.04         1.62
   2.0   0.5      12          2.72         0.93
   2.0   1.0      14          2.33         0.93
   2.5   0.0       3          1.26         0.83
   2.5   0.5       7          2.32         1.15
   2.5   1.0       7          2.08         0.94
   3.0   0.0       1           NaN         0.39
   3.0   0.5       3           NaN         1.38
   3.0   1.0       3           NaN         1.17

Training-set Sharpe (rows = entry, columns = exit):
exit    0.0   0.5   1.0
entry
1.0    2.59  2.87   NaN
1.5    2.09  2.75  2.38
2.0    1.04  2.72  2.33
2.5    1.26  2.32  2.08
3.0     NaN   NaN   NaN

Test-set Sharpe (rows = entry, columns = exit):
exit    0.0   0.5   1.0
entry
1.0    1.41  1.39   NaN
1.5    2.16  1.77  2.99
2.0    1.62  0.93  0.93
2.5    0.83  1.15  0.94
3.0    0.39  1.38  1.17

Best on the training set: entry 1.0, exit 0.5 -> train 2.87, test 1.39
```

How to read it:

- **The full table** has one row per combination. `trades` counts days with a change of position over the whole period.
- **The grids** show the same Sharpe ratios arranged by entry (rows) and exit (columns), so you can see regions of good and bad values.
- **There are two kinds of NaN:**
  - entry 1.0 / exit 1.0 is NaN because it was **skipped** (the exit must be below the entry);
  - entry 3.0 is NaN in the training grid because z never reached ±3 in the training year (it peaked at 2.59), so there were no trades and no Sharpe ratio. Those rows do trade in the test set, where z reached 4.6.
- **Exit 0** closes a trade only when z flips to the other side (a reversal) or is exactly 0, so those rows have few trades.
- **The last line** picks the best combination on the training set only (entry 1 / exit 0.5, 2.87) and then shows its test result (1.39): the honest way to use a test set.

**Why not simply pick the best test result?** Entry 1.5 / exit 1 had the best test Sharpe, 2.99. But:

- choosing by the test set turns it into a second training set, and no out-of-sample check is left;
- the highest of 14 noisy numbers is biased upward: even if all 14 settings were equally good, one would look best by luck, and each test value rests on only a handful of trades;
- in 2008–2009, entry 1.5 / exit 1 got a Sharpe of 0.13.

The sound procedure: choose a **region** that is good on the training grid (here entries 1 to 2 with exits 0.5 to 1, training Sharpe 2.3 to 2.9), then look at its test result once, as a pass/fail check.

<a id="s9-6"></a>
### 9.6 Pitfalls

- Everything in 8.11 applies.
- It imports `backtest_pair_trading` by name, so it only works while both files share a folder.
- The same options give the same Sharpe ratios as the main script. To see the chart of one combination, run the main script with `--params ENTRY,EXIT`.

---

<a id="ch10"></a>
## 10. `event_driven.py`: post-earnings drift signals (library, work in progress)

**In one sentence:** for each earnings report, measure how much the stock beat the market on the day of the report, and flag the reports where it beat the market by more than 5 percentage points.

**Status:** work in progress. One function only: no command-line interface, no source of earnings dates and no backtest. Nothing imports it.

<a id="s10-1"></a>
### 10.1 The idea

Listed companies publish their results every quarter in an **earnings report** (or **earnings announcement**), and the share price often jumps on the day. **Post-earnings announcement drift (PEAD)** is the observation, documented in academic research since the late 1960s, that prices tend to keep moving in the direction of the surprise for weeks afterwards: investors under-react to the news. The strategy: buy stocks that jumped strongly on good results and hold them for some weeks. A comment in the code suggests entering the next day and holding for about 40 trading days.

To isolate the reaction to the company's own news, the market's move on the same day is subtracted:

```
abnormal return = stock return - market return
```

If the stock rose 7.8% on a day when the whole market rose 0.5%, the company-specific reaction was about 7.3 percentage points. This simple version assumes that the stock normally moves one-for-one with the market, which is called a **beta** of 1. A stock with a beta of 1.5 typically moves 1.5% when the market moves 1%, so a fairer comparison would subtract 1.5 × the market's return.

<a id="s10-2"></a>
### 10.2 How to call it

```python
from event_driven import pead_signals
sig = pead_signals(prices, market, earnings, threshold=0.05)
```

| Input | Type | Meaning |
|---|---|---|
| `prices` | DataFrame | daily closes, one column per ticker, with dates as the index |
| `market` | Series | daily closes of a market index or ETF (for example SPY) on the same dates |
| `earnings` | DataFrame | one row per report, with columns `ticker` and `date` |
| `threshold` | number | the smallest abnormal return that counts as a buy signal; default 0.05 = 5 percentage points |

**Output:** a DataFrame with one row per report whose date is in the price data. Its columns are `ticker`, `date`, `abnormal` (the abnormal return, as a fraction) and `signal` (True when `abnormal` is above `threshold`).

<a id="s10-3"></a>
### 10.3 The calculation, with an example

```python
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
```

Made-up data:

| Date | AAA | BBB | Market |
|---|---|---|---|
| 2026-02-02 (Monday) | 50.0 | 20.0 | 1000 |
| 2026-02-03 | 51.0 | 20.2 | 1010 |
| 2026-02-04 | 55.0 | 20.0 | 1015 |
| 2026-02-05 | 55.5 | 20.3 | 1012 |
| 2026-02-06 (Friday) | 56.0 | 20.5 | 1020 |

Reports: AAA on 2026-02-04, BBB on 2026-02-05, and AAA again on 2026-02-07, a Saturday.

| Report | Stock return that day | Market return | Abnormal | Signal |
|---|---|---|---|---|
| AAA, 02-04 | 55/51 − 1 = +7.84% | 1015/1010 − 1 = +0.50% | **+7.35%** | **True** (above 5%) |
| BBB, 02-05 | 20.3/20.0 − 1 = +1.50% | 1012/1015 − 1 = -0.30% | +1.80% | False |
| AAA, 02-07 | no price on a Saturday | | | skipped silently |

The function returns:

```
  ticker       date  abnormal  signal
0    AAA 2026-02-04  0.073481    True
1    BBB 2026-02-05  0.017956   False
```

<a id="s10-4"></a>
### 10.4 Pitfalls

- **It crashes when nothing matches.** If no report date is found in the prices, the internal table has no columns, and the function stops with `KeyError: 'abnormal'`.
- **Dates must match the price index exactly.** `yf.Ticker("AAPL").get_earnings_dates()` returns timestamps with a time and a time zone, such as `2026-11-02 16:00:00-05:00`, which never match a plain date, so they trigger the crash above. Convert them first, for example with `idx.tz_localize(None).normalize()`. That source only goes back about 5 years and also lists future dates.
- **Timing:** a report released after the close (16:00) moves the price on the **next** trading day, but the function measures the report day itself. Such reports need to be shifted one trading day forward.
- A ticker missing from `prices` raises a `KeyError`. Only the price reaction is used, not the size of the profit surprise. There is no short side, no holding period and no backtest.

---

<a id="ch11"></a>
## 11. `risk_managament.py`: safety checks before an order (library)

**In one sentence:** a function that a future automated trading program would call before every order; it refuses the order if a kill switch is on, if the order is too big, or if today's losses are already too large.

**Status:** library, not a strategy. Nothing uses it yet. The file name is misspelled ("managament"), so it has to be imported as `risk_managament`.

<a id="s11-1"></a>
### 11.1 The idea

An automated trading program (a "bot") can go wrong quickly: a bug can send an order a hundred times too big, or keep trading during a crash. Professional systems put simple, independent safety checks between the strategy and the broker. This function implements three of them:

1. **Kill switch:** an emergency stop you control from outside the program. If a file named `STOP` exists in the folder the bot runs from, every order is refused. You can stop the bot by creating that file, without touching its code.
2. **Order size limit:** an order above 2,000 EUR is refused, because it is probably a bug.
3. **Daily loss limit:** if today's profit and loss is already -2% or worse, further orders are refused for the day. This stops a malfunctioning strategy from digging a deeper hole.

<a id="s11-2"></a>
### 11.2 How to call it

```python
safe_to_trade(order_value, day_pnl_pct, killswitch_file="STOP", max_position_eur=2000, max_daily_loss=-0.02) -> bool
```

| Input | Meaning |
|---|---|
| `order_value` | order size in EUR; the sign is ignored, so sells (negative values) are checked too |
| `day_pnl_pct` | today's P&L as a fraction: -0.02 = -2% |
| `killswitch_file` | file name of the kill switch, relative to the current folder |
| `max_position_eur` | the largest allowed order (default from `MAX_POSITION_EUR = 2_000`) |
| `max_daily_loss` | the loss limit, a **negative** fraction (default from `MAX_DAILY_LOSS = -0.02`) |

**Output:** `True` (the order may be sent) or `False` (refused, and a line is written to `bot.log`).

<a id="s11-3"></a>
### 11.3 The calculation

The checks run in this order, and the first one that fails returns `False`:

```python
if os.path.exists(killswitch_file):               # create a file named STOP to halt the bot instantly
    logging.warning("kill switch active")         # record why we refused
    return False
if abs(order_value) > max_position_eur:           # oversized order: probably a bug
    logging.error("order too large: %s", order_value)
    return False
if day_pnl_pct <= max_daily_loss:                 # daily loss limit hit
    logging.warning("daily loss limit hit: %.2f%%", day_pnl_pct * 100)
    return False
return True                                       # all checks passed
```

Examples, run in this order in a scratch folder:

| Call | Result | Why |
|---|---|---|
| `safe_to_trade(1500, -0.01)` | True | small order, a -1% day |
| `safe_to_trade(2500, 0.0)` | False | 2,500 is above 2,000 |
| `safe_to_trade(-2500, 0.0)` | False | the sign is ignored: a 2,500 sell is also too large |
| `safe_to_trade(1500, -0.02)` | False | exactly -2% already stops trading |
| `safe_to_trade(1500, -0.025)` | False | worse than -2% |
| `safe_to_trade(2000, -0.0199)` | True | exactly 2,000 is allowed, and -1.99% is above the limit |
| `safe_to_trade(1500, 0.01, max_daily_loss=0.02)` | False | wrong sign: a positive limit refuses even a +1% day |
| any call while a `STOP` file exists | False | kill switch |

What `bot.log` contained afterwards:

```
ERROR:root:order too large: 2500
ERROR:root:order too large: -2500
WARNING:root:daily loss limit hit: -2.00%
WARNING:root:daily loss limit hit: -2.50%
WARNING:root:daily loss limit hit: 1.00%
WARNING:root:kill switch active
```

`ERROR` and `WARNING` are the message levels, and `root` is the name of Python's default logger.

<a id="s11-4"></a>
### 11.4 Pitfalls

- **Importing it creates `bot.log`.** The module calls `logging.basicConfig(filename="bot.log", ...)` as soon as it is imported, which creates an empty `bot.log` in the current folder. If logging was already set up earlier in the program, that call does nothing, and no messages reach `bot.log`.
- **A weak audit trail:** allowed orders are not logged, and the lines have no timestamps.
- **`max_daily_loss` must be negative** (see the wrong-sign example above).
- **Paths are relative to the current folder,** not to the script's folder: a bot started from another folder would not see a `STOP` file in the project folder.
- **Amounts are in EUR,** while the backtests on US tickers are in USD.

---

<a id="ch12"></a>
## 12. Comparing the strategies

The printed outputs cannot be compared directly. Each script prints something different (final equity and a Sharpe ratio, a monthly equity curve, a p-value, a signal table), uses a different asset and starts in a different year. `CLAUDE.md` contains a fair comparison over a common window, February 2013 to November 2026 (166 months, computed from monthly returns on 2026-11-29):

| Strategy | Final (from 1) | CAGR | Sharpe | Max drawdown (month-end) | Time invested |
|---|---|---|---|---|---|
| SPY buy and hold | 6.14 | 14.0% | 1.00 | -23.9% | 100% |
| QQQ buy and hold | 10.90 | 18.8% | 1.07 | -32.6% | 100% |
| Trend, SPY (chapter 3) | 3.27 | 8.9% | 0.82 | -14.5% | 89% of days, average weight 0.84 |
| Cross-sectional, top 3 sectors (chapter 4) | 5.08 | 12.5% | 0.92 | -16.1% | 100% |
| Equal-weight sectors (`--top-n 11`) | 5.03 | 12.4% | 0.93 | -22.6% | 100% |
| Mean reversion, SPY (chapter 5) | 1.25 | 1.6% | 0.36 | -15.9% | 15% of days |
| Breakout 55/20, QQQ (scratch backtest, chapter 6) | 2.26 | 6.1% | 0.56 | -18.5% | 59% of days |

How to read it:

- In this strong bull market, **no strategy beat simply holding SPY or QQQ**, on return or on Sharpe ratio.
- **The strategies' strength is smaller losses.** Trend following lost at most 14.5% at a month-end, against SPY's 23.9%. With daily data over 2006–2026 the gap is wider: -21.7% against -55.2% (2.6).
- **Mean reversion** cannot be judged by its final equity, because it is in cash 85% of the time. Its real problem is costs (chapter 5).
- **Month-end drawdowns understate daily ones:** over the same period SPY's worst daily drawdown was -33.7% and trend following's -21.7%.
- **Cash earns 0% everywhere,** which penalises strategies that are often out of the market.

**Calibration overfits easily.** On small grids of parameters, the best in-sample choices did poorly out of sample, while the defaults held up:

| Grid | In-sample / out-of-sample | Best in-sample: rank out of sample | Default: rank out of sample |
|---|---|---|---|
| Trend: lookback × skip, 10 combinations | 2007–2015 / 2016–2026 | 9th of 10 | 4th of 10 |
| Mean reversion: entry × exit, 25 | 2006–2015 / 2016–2026 | 18th of 25 | 5th of 25 |
| Cross-sectional: lookback × skip × top-n, 32 | 2013-02–2019 / 2020–2026 | 26th of 32 | 5th of 32 |

When you calibrate: keep recent data aside, keep the grid small, write down every run you try, and prefer a region of good parameters over the single best cell.

---

<a id="glossary"></a>
## Glossary

The numbers point to the sections where each term is explained.

| Term | Meaning | See |
|---|---|---|
| Abnormal return | a stock's return minus the market's return on the same day | 10.1 |
| Adjusted price | a price corrected for dividends and splits | 1.2 |
| ADF test | augmented Dickey–Fuller test: is a series pulled back to its average? | 7.2 |
| Alpha (α) | the intercept of a regression line; also the weight factor of an EWM | 7.2, 5.2 |
| argparse | the Python module that reads command-line options | 1.11 |
| ATR | average true range: how far the price typically moves in a day | 6.2 |
| Backtest | applying trading rules to past prices | 1.1 |
| Basis point (bp) | 0.01% = 0.0001 | 1.7 |
| Benchmark | the simple alternative to compare with, usually buy and hold | 1.9 |
| Beta (β) | slope of a regression; the hedge ratio of a pair; a stock's sensitivity to the market | 7.2, 10.1 |
| Bid, ask, bid-ask spread | the best prices to sell at and to buy at, and the gap between them | 1.7 |
| Breakout | a close above the recent highest high | 6.1 |
| Buy and hold | buy once at the start and never sell | 1.9 |
| CAGR | compound annual growth rate | 2.5 |
| Cointegration | two random walks tied together by a stationary spread | 7.2 |
| Compounding | returns multiply rather than add | 1.4 |
| Cross-sectional | comparing assets with each other at the same moment | 4.1 |
| DataFrame, Series | pandas' table and single column | 1.3 |
| Dividend | cash paid by a company to its shareholders | 1.2 |
| Donchian channel | the highest high and lowest low of recent days | 6.1 |
| Drawdown, maximum drawdown | the fall from the running peak; the worst such fall | 2.5 |
| Equity curve | the account value over time, starting at 1 | 1.4 |
| ETF | exchange-traded fund | 1.2 |
| EWM | exponentially weighted moving average | 5.2 |
| Exit code | the number a program returns: 0 success, 1 error, 2 invalid option | 1.11 |
| Formation window | the period used to test and fit a pair | 7.4 |
| Half-life | days for half of a deviation to disappear | 5.7 |
| Hedge ratio | units of one leg held against one unit of the other | 7.2, 8.6 |
| In-sample, out-of-sample | data used and not used to choose the parameters | 1.10 |
| Kill switch | an emergency stop | 11.1 |
| Leverage, margin | investing more than the account is worth, with borrowed money | 1.5 |
| Library | a file of functions for other code to import | 1.11 |
| Log price, log return | natural-logarithm versions of prices and returns | 1.4 |
| Long, short, flat | owning, having sold borrowed shares, holding nothing | 1.5 |
| Look-ahead bias | using information that was not available when the decision was made | 1.6 |
| Market-neutral | profit does not depend on the market's direction | 7.1 |
| Mean, standard deviation, variance | average; typical distance from the average; its square | 1.8 |
| Mean reversion | prices returning towards an average | 5.1 |
| Momentum | past winners keep winning for a while | 3.1, 4.1 |
| NaN | a missing value | 1.3 |
| OHLCV | open, high, low, close, volume | 1.2 |
| OLS, regression | fitting the best straight line through a cloud of points | 5.7, 7.2 |
| Overfitting | parameters that fit the noise of the past | 1.10 |
| P&L | profit and loss | 1.4 |
| p-value | how often a result this strong would appear by chance if there were no effect | 7.2 |
| PEAD | post-earnings announcement drift | 10.1 |
| Position sizing | deciding how much to buy | 6.1 |
| Random walk | a series of random steps with no pull back to any level | 7.2 |
| Resample | changing the frequency, for example from daily to monthly | 4.5 |
| Return (simple) | today's price / yesterday's price − 1 | 1.4 |
| Risk-free rate | the interest earned without risk, for example on government bills | 2.5 |
| Rolling window | a calculation over the last N rows, moving forward one row at a time | 1.3 |
| RSI | relative strength index, from 0 to 100 | 5.2 |
| Sharpe ratio | yearly return per unit of yearly volatility | 2.5 |
| Short selling | selling borrowed shares, to buy them back later | 1.5 |
| Signal | the output of a rule at a point in time | 1.6 |
| SMA | simple moving average | 5.4 |
| Sortino ratio | yearly return per unit of downside volatility | 2.5 |
| Split | each share becomes several, and the price falls accordingly | 1.2 |
| Spread (of a pair) | `a − β × b − α`, the gap between the two legs | 7.2 |
| Stationary | keeps returning to a fixed average | 7.2 |
| Stop loss | a price at which you sell to limit a loss | 6.1 |
| Ticker | the symbol of a traded asset | 1.2 |
| Training set, test set | in-sample and out-of-sample data | 1.10, 8.1 |
| Trend following | owning what has been rising | 3.1 |
| True range | a day's price movement, including any jump overnight | 6.2 |
| Turnover | the absolute change in the weights | 1.7 |
| UCITS, PRIIPs | EU rules for funds sold to private investors | 1.2 |
| Volatility | the standard deviation of returns, usually per year | 1.8 |
| Volatility targeting | sizing a position to aim for a fixed volatility | 3.5 |
| Warm-up | the first part of the data, used only to compute indicators | 1.6 |
| Weight | the fraction of the account in an asset | 1.5 |
| Whipsaw | a signal flipping back and forth, losing money each time | 3.1 |
| z-score | distance from the mean, in standard deviations | 7.2 |
