import pandas as pd
import mysql.connector

# ----------------------------
# DB Connection
# ----------------------------
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MySQL@Prisha2025",
    database="portfolio_manager"
)

# ----------------------------
# Load index data
# ----------------------------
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
    rsi_14,
    bb_mid,
    bb_upper,
    bb_lower,
    daily_return
FROM market_index_data
ORDER BY index_name, date
"""

df = pd.read_sql(query, connection)
connection.close()

# ----------------------------
# Create future return (next-day)
# ----------------------------
df["future_return"] = (
    df.groupby("index_name")["close"].shift(-1) / df["close"] - 1
)

# ----------------------------
# Define signal (same as before)
# ----------------------------
df["signal"] = (
    (df["rsi_14"] < 35) &
    (df["macd"] > df["signal_line"]) &
    (df["close"] > df["sma_20"])
).astype(int)

# ----------------------------
# Drop NaNs ONLY where required
# ----------------------------
required_cols = [
    "future_return",
    "sma_20",
    "sma_50",
    "ema_12",
    "ema_26",
    "macd",
    "signal_line",
    "rsi_14",
    "bb_mid",
    "bb_upper",
    "bb_lower"
]

df = df.dropna(subset=required_cols)

# ----------------------------
# Save dataset
# ----------------------------
df.to_csv("signal_classification_dataset.csv", index=False)

print("✅ Signal dataset rebuilt correctly")
print("\n--- Signal Distribution ---")
print(df["signal"].value_counts(normalize=True))
print("\nRows:", len(df))


