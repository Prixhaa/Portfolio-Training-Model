import mysql.connector
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# LOAD RAW DATA (NO FILTERING)
# -----------------------------
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MySQL@Prisha2025",
    database="portfolio_manager"
)

query = """
SELECT
    index_name,
    date,
    close
FROM market_index_data
ORDER BY index_name, date
"""

df = pd.read_sql(query, connection)
connection.close()

print("✅ Raw data loaded")

df['date'] = pd.to_datetime(df['date'])

# -----------------------------
# STEP 1: COMPUTE RETURNS
# -----------------------------
df['daily_return'] = (
    df.groupby('index_name')['close']
      .pct_change()
)

# Drop first NaN returns
df = df.dropna(subset=['daily_return'])

# -----------------------------
# STEP 2: VOLATILITY
# -----------------------------
df['volatility_20'] = (
    df.groupby('index_name')['daily_return']
      .rolling(20)
      .std()
      .reset_index(level=0, drop=True)
)

df = df.dropna(subset=['volatility_20'])

# -----------------------------
# STEP 3: VOLATILITY REGIMES
# -----------------------------
def classify_vol(x):
    q1 = x.quantile(0.33)
    q2 = x.quantile(0.66)
    return np.where(
        x < q1, 'Low Vol',
        np.where(x < q2, 'Medium Vol', 'High Vol')
    )

df['volatility_regime'] = (
    df.groupby('index_name')['volatility_20']
      .transform(classify_vol)
)

# -----------------------------
# STEP 4: TREND REGIME
# -----------------------------
df['trend_50'] = (
    df.groupby('index_name')['close']
      .rolling(50)
      .mean()
      .reset_index(level=0, drop=True)
)

df['trend_regime'] = np.where(
    df['close'] > df['trend_50'],
    'Bull',
    'Bear'
)

# -----------------------------
# SUMMARY
# -----------------------------
print("\n--- Volatility Regime Distribution ---")
print(df.groupby(['index_name', 'volatility_regime']).size())

print("\n--- Trend Regime Distribution ---")
print(df.groupby(['index_name', 'trend_regime']).size())

# -----------------------------
# VISUALIZATION
# -----------------------------
plt.figure(figsize=(12,5))
for idx in df['index_name'].unique():
    subset = df[df['index_name'] == idx]
    plt.plot(subset['date'], subset['volatility_20'], label=idx)

plt.title("20-Day Rolling Volatility")
plt.legend()
plt.tight_layout()
plt.show()

