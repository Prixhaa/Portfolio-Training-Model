import pandas as pd
import mysql.connector

# -----------------------------
# MySQL Connection
# -----------------------------
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MySQL@Prisha2025",
    database="portfolio_manager"
)

cursor = connection.cursor()
print("✅ Connected to MySQL database")

# -----------------------------
# Function to ingest CSV
# -----------------------------
def ingest_csv(file_path, index_name):
    print(f"📥 Ingesting {index_name} data...")

    df = pd.read_csv(file_path)

    # Normalize column names
    df.columns = [c.strip().lower() for c in df.columns]

    # Rename to match DB schema
    df = df.rename(columns={
        "adj close": "adj_close",
        "signal line": "signal_line",
        "daily return %": "daily_return"
    })

    # Convert date
    df["date"] = pd.to_datetime(df["date"]).dt.date

    inserted = 0

    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO market_index_data (
                index_name, date, open, high, low, close, adj_close, volume,
                sma_20, sma_50, ema_12, ema_26, macd, signal_line,
                rsi_14, bb_mid, bb_upper, bb_lower, daily_return
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            index_name,
            row.get("date"),
            row.get("open"),
            row.get("high"),
            row.get("low"),
            row.get("close"),
            row.get("adj_close"),
            row.get("volume"),
            row.get("sma_20"),
            row.get("sma_50"),
            row.get("ema_12"),
            row.get("ema_26"),
            row.get("macd"),
            row.get("signal_line"),
            row.get("rsi_14"),
            row.get("bb_mid"),
            row.get("bb_upper"),
            row.get("bb_lower"),
            row.get("daily_return")
        ))
        inserted += 1

    connection.commit()
    print(f"✅ {inserted} rows inserted for {index_name}")

# -----------------------------
# Run ingestion
# -----------------------------
ingest_csv("SENSEX.csv", "SENSEX")
ingest_csv("NIFTY_50.csv", "NIFTY")

connection.close()
print("🎉 Index data ingestion completed successfully")
