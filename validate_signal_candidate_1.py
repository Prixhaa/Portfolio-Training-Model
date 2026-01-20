import pandas as pd
import mysql.connector

# -------------------------
# Database connection
# -------------------------
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MySQL@Prisha2025",
    database="portfolio_manager"
)

print("✅ Connected to MySQL")

# -------------------------
# Load required data
# -------------------------
query = """
SELECT
    index_name,
    date,
    close,
    sma_20,
    sma_50,
    ema_12,
    ema_26,
    macd,
    signal_line,
    rsi_14
FROM market_index_data
ORDER BY index_name, date
"""

df = pd.read_sql(query, connection)
connection.close()

# -------------------------
# Preprocessing
# -------------------------
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values(['index_name', 'date'])

# -------------------------
# Compute Signal Candidate 1
# -------------------------
df['signal'] = (
    (df['close'] > df['sma_50']) &
    (df['sma_20'] > df['sma_50']) &
    (df['rsi_14'] >= 50) & (df['rsi_14'] <= 70) &
    (df['macd'] > df['signal_line'])
).astype(int)

# -------------------------
# Compute 5-day forward return
# -------------------------
df['future_return_5d'] = (
    df.groupby('index_name')['close']
      .shift(-5) / df['close'] - 1
)

df = df.dropna(subset=['future_return_5d'])

print(f"📊 Total rows used: {len(df)}")

# -------------------------
# Signal vs No-Signal Analysis
# -------------------------
signal_df = df[df['signal'] == 1]
nosignal_df = df[df['signal'] == 0]

print("\n--- SIGNAL FREQUENCY ---")
print(f"{signal_df.shape[0] / df.shape[0] * 100:.2f}% of days")

print("\n--- AVERAGE 5-DAY RETURN ---")
print("Signal days     :", signal_df['future_return_5d'].mean())
print("No-signal days  :", nosignal_df['future_return_5d'].mean())

print("\n--- WIN RATE (5-DAY RETURN > 0) ---")
print("Signal days     :", (signal_df['future_return_5d'] > 0).mean())
print("No-signal days  :", (nosignal_df['future_return_5d'] > 0).mean())

print("\n--- DOWNSIDE RISK (5th Percentile) ---")
print("Signal days     :", signal_df['future_return_5d'].quantile(0.05))
print("No-signal days  :", nosignal_df['future_return_5d'].quantile(0.05))

