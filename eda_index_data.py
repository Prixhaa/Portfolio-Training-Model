import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt

# -----------------------------
# MySQL Connection
# -----------------------------
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MySQL@Prisha2025",
    database="portfolio_manager"
)

print("✅ Connected to MySQL")

# -----------------------------
# Load data from database
# -----------------------------
query = """
SELECT *
FROM market_index_data
ORDER BY index_name, date
"""

df = pd.read_sql(query, connection)
connection.close()

print("✅ Data loaded from database")

# -----------------------------
# Basic info
# -----------------------------
print("\n--- BASIC INFO ---")
print(df.info())

print("\n--- FIRST 5 ROWS ---")
print(df.head())

print("\n--- LAST 5 ROWS ---")
print(df.tail())

# -----------------------------
# Date range per index
# -----------------------------
print("\n--- DATE RANGE PER INDEX ---")
print(df.groupby("index_name")["date"].agg(["min", "max"]))

# -----------------------------
# Missing value check
# -----------------------------
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())
