import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title("📈 AI Stock Price Predictor")

# Input
ticker = st.text_input("Enter Stock Ticker", "AAPL")

# Fetch data
stock = yf.Ticker(ticker)
data = stock.history(period="6mo")

data = data[['Close']].copy()

# Moving Average
data['MA50'] = data['Close'].rolling(window=50).mean()
data = data.dropna()

# -----------------------------
# 🔮 AI PREDICTION
# -----------------------------

predictions = []

last_price = data['Close'].iloc[-1]
last_ma = data['MA50'].iloc[-1]

for i in range(30):
    trend = last_price - last_ma
    noise = np.random.normal(0, 1)
    next_price = last_price + (trend * 0.1) + noise

    predictions.append(next_price)

    last_price = next_price
    last_ma = (last_ma * 49 + next_price) / 50

future_days = np.arange(len(data), len(data) + 30)

# -----------------------------
# 📊 PLOT
# -----------------------------

fig, ax = plt.subplots(figsize=(12,6))

ax.plot(range(len(data)), data['Close'], label="Actual Price")
ax.plot(range(len(data)), data['MA50'], label="50-Day MA")
ax.plot(future_days, predictions, linestyle='dashed', label="Predicted Price")

ax.axvline(x=len(data), linestyle='--', color='gray', label="Prediction Start")

ax.set_title(f"{ticker} Stock Prediction")
ax.set_xlabel("Days")
ax.set_ylabel("Price")
ax.legend()

st.pyplot(fig)

# -----------------------------
# 📊 METRICS
# -----------------------------

st.subheader("📌 Key Insights")

st.write(f"Last Price: {round(data['Close'].iloc[-1], 2)}")
st.write(f"Predicted Price (Day 30): {round(predictions[-1], 2)}")

# Trend Insight
if predictions[-1] > data['Close'].iloc[-1]:
    st.success("📈 Uptrend Expected")
else:
    st.error("📉 Downtrend Expected")