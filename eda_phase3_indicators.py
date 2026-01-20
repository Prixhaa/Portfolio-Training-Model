import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Load data
# -----------------------------
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MySQL@Prisha2025",
    database="portfolio_manager"
)

query = """
SELECT index_name, date, adj_close,
       rsi_14, macd, signal_line,
       sma_20, sma_50, ema_12, ema_26
FROM market_index_data
ORDER BY index_name, date
"""

df = pd.read_sql(query, connection)
connection.close()

df["date"] = pd.to_datetime(df["date"])

# -----------------------------
# Compute returns & target
# -----------------------------
df["daily_return"] = df.groupby("index_name")["adj_close"].pct_change()
df["future_return"] = df.groupby("index_name")["daily_return"].shift(-1)
df["direction"] = (df["future_return"] > 0).astype(int)

df = df.dropna()

print("✅ Data prepared for indicator analysis")

# -----------------------------
# Correlation analysis
# -----------------------------
indicators = [
    "rsi_14", "macd", "signal_line",
    "sma_20", "sma_50", "ema_12", "ema_26"
]

corr = df[indicators + ["future_return"]].corr()["future_return"].sort_values()

print("\n--- Correlation with Next-Day Return ---")
print(corr)

# -----------------------------
# Heatmap
# -----------------------------
plt.figure(figsize=(8, 6))
sns.heatmap(
    df[indicators + ["future_return"]].corr(),
    cmap="coolwarm",
    center=0,
    annot=False
)
plt.title("Indicator Correlation Matrix")
plt.show()

# -----------------------------
# Indicator vs Direction (boxplots)
# -----------------------------
plt.figure(figsize=(12, 6))
sns.boxplot(
    data=df,
    x="direction",
    y="rsi_14"
)
plt.title("RSI vs Next-Day Market Direction (0=Down, 1=Up)")
plt.show()
