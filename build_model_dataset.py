import mysql.connector
import pandas as pd
import numpy as np

# -----------------------------
# CONNECT TO DATABASE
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
    close,
    rsi_14,
    macd,
    signal_line,
    sma_20,
    sma_50,
    ema_12,
    ema_26
FROM market_index_data
ORDER BY index_name, date
"""

df = pd.read_sql(query, connection)
connection.close()

print("✅ Raw feature data loaded")

# -----------------------------
# PREPROCESS
# -----------------------------
df['date'] = pd.to_datetime(df['date'])

# Compute daily returns
df['daily_return'] = (
    df.groupby('index_name')['close']
      .pct_change()
)

# Target: next-day direction
df['future_return'] = (
    df.groupby('index_name')['daily_return']
      .shift(-1)
)

df['target'] = (df['future_return'] > 0).astype(int)

# -----------------------------
# ADD REGIME FEATURES
# -----------------------------
# Volatility
df['volatility_20'] = (
    df.groupby('index_name')['daily_return']
      .rolling(20)
      .std()
      .reset_index(level=0, drop=True)
)

# Volatility regime
def vol_regime(x):
    q1 = x.quantile(0.33)
    q2 = x.quantile(0.66)
    return np.where(
        x < q1, 0,
        np.where(x < q2, 1, 2)
    )

df['vol_regime'] = (
    df.groupby('index_name')['volatility_20']
      .transform(vol_regime)
)

# Trend regime
df['trend_50'] = (
    df.groupby('index_name')['close']
      .rolling(50)
      .mean()
      .reset_index(level=0, drop=True)
)

df['trend_regime'] = (df['close'] > df['trend_50']).astype(int)

# -----------------------------
# FINAL DATASET
# -----------------------------
features = [
    'rsi_14', 'macd', 'signal_line',
    'sma_20', 'sma_50',
    'ema_12', 'ema_26',
    'volatility_20',
    'vol_regime',
    'trend_regime'
]

model_df = df[['index_name', 'date'] + features + ['target']]

# Drop rows with missing values
model_df = model_df.dropna()

print("\n✅ Modeling dataset created")
print("Shape:", model_df.shape)

print("\n--- Target Distribution ---")
print(model_df['target'].value_counts(normalize=True))

# Save to CSV for transparency
model_df.to_csv("modeling_dataset.csv", index=False)
print("\n📁 modeling_dataset.csv saved")
