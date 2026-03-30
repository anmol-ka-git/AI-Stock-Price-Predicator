import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Fetch data
stock = yf.Ticker("AAPL")
data = stock.history(period="6mo")

# Use only closing price
data = data[['Close']].copy()

# Moving Average
data['MA50'] = data['Close'].rolling(window=50).mean()

# Drop NaN values
data = data.dropna()

# -----------------------------
# 🔮 PREDICTION LOGIC
# -----------------------------

predictions = []

last_price = data['Close'].iloc[-1]
last_ma = data['MA50'].iloc[-1]

for i in range(30):
    # Trend = difference between price and MA
    trend = last_price - last_ma
    
    # Add small randomness (market noise)
    noise = np.random.normal(0, 1)
    
    # Predict next value
    next_price = last_price + (trend * 0.1) + noise
    
    predictions.append(next_price)
    
    # Update values
    last_price = next_price
    last_ma = (last_ma * 49 + next_price) / 50  # rolling MA logic

# Create future days
future_days = np.arange(len(data), len(data) + 30)

# -----------------------------
# 📊 PLOT GRAPH
# -----------------------------

plt.figure(figsize=(12,6))

# Actual data
plt.plot(range(len(data)), data['Close'], label="Actual Price")

# Moving Average
plt.plot(range(len(data)), data['MA50'], label="50-Day MA")

# Predicted data
plt.plot(future_days, predictions, label="Predicted Price", linestyle='dashed', linewidth=2)

# Prediction start line
plt.axvline(x=len(data), color='gray', linestyle='--', label="Prediction Start")

plt.xlabel("Days")
plt.ylabel("Price")
plt.title("Realistic Stock Price Prediction (AAPL)")
plt.legend()

plt.show()