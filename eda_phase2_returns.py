import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt

# -----------------------------
# Load data from MySQL
# -----------------------------
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MySQL@Prisha2025",
    database="portfolio_manager"
)

query = """
SELECT index_name, date, adj_close
FROM market_index_data
ORDER BY index_name, date
"""

df = pd.read_sql(query, connection)
connection.close()

# Convert date
df["date"] = pd.to_datetime(df["date"])

print("✅ Data loaded")

# -----------------------------
# Compute daily returns
# -----------------------------
df["daily_return"] = df.groupby("index_name")["adj_close"].pct_change()

print("\n--- Daily Return Summary ---")
print(df["daily_return"].describe())

# -----------------------------
# Plot returns distribution
# -----------------------------
plt.figure(figsize=(10, 5))

for index in df["index_name"].unique():
    df[df["index_name"] == index]["daily_return"].hist(
        bins=100, alpha=0.5, label=index
    )

plt.legend()
plt.title("Daily Return Distribution")
plt.xlabel("Daily Return")
plt.ylabel("Frequency")
plt.show()

# -----------------------------
# Rolling volatility (30-day)
# -----------------------------
df["rolling_volatility_30"] = (
    df.groupby("index_name")["daily_return"]
    .rolling(30)
    .std()
    .reset_index(level=0, drop=True)
)

plt.figure(figsize=(12, 5))
for index in df["index_name"].unique():
    subset = df[df["index_name"] == index]
    plt.plot(subset["date"], subset["rolling_volatility_30"], label=index)

plt.legend()
plt.title("30-Day Rolling Volatility")
plt.xlabel("Date")
plt.ylabel("Volatility")
plt.show()
