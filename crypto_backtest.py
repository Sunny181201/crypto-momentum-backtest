# Crypto long/short momentum backtest (seekhne ke liye, trading advice nahi)
import requests
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

COINS = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT"]
LOOKBACK = 30          # pichhle 30 din ka return dekho
FEE = 0.0005           # 0.05% trading fee
SLIPPAGE = 0.0005      # 0.05% slippage
FUNDING = 0.0003       # ASSUMPTION: 0.01% har 8 ghante = 0.03% per din


def get_prices(symbol):
    url = "https://data-api.binance.vision/api/v3/klines"
    r = requests.get(url, params={"symbol": symbol, "interval": "1d", "limit": 1000}, timeout=30)
    r.raise_for_status()
    rows = r.json()[:-1]   # aaj ki adhoori candle hata do
    return pd.Series([float(x[4]) for x in rows],
                     index=pd.to_datetime([x[0] for x in rows], unit="ms"))


prices = pd.DataFrame({c: get_prices(c) for c in COINS}).dropna()
returns = prices.pct_change()

# Signal: 30 din mein upar gaya to long (+1), neeche gaya to short (-1)
signal = np.sign(prices.pct_change(LOOKBACK))
# shift(1): aaj ka signal kal se lagta hai, warna future dekhne wali cheating hogi
position = signal.shift(1) / len(COINS)

gross = (position * returns).sum(axis=1)
trade_cost = position.diff().abs().sum(axis=1) * (FEE + SLIPPAGE)
# Positive funding mein long deta hai, short ko milta hai
funding_cost = position.sum(axis=1) * FUNDING
net = (gross - trade_cost - funding_cost).iloc[LOOKBACK + 1:]
hold = returns.mean(axis=1).loc[net.index]


def report(name, r):
    equity = (1 + r).cumprod()
    drawdown = equity / equity.cummax().clip(lower=1) - 1
    sharpe = r.mean() / r.std() * np.sqrt(365)
    print(f"{name:28s} Return: {equity.iloc[-1] - 1:8.1%} | "
          f"Sharpe: {sharpe:5.2f} | Max Drawdown: {drawdown.min():7.1%}")


split = int(len(net) * 0.7)
report("Strategy (poora period)", net)
report("Strategy (pehle 70%)", net.iloc[:split])
report("Strategy (aakhri 30%)", net.iloc[split:])
report("Equal-weight hold (compare)", hold)

(1 + net).cumprod().plot(label="Long/Short strategy")
(1 + hold).cumprod().plot(label="Equal-weight hold")
plt.title("1 rupaye ki value")
plt.legend()
plt.show()
