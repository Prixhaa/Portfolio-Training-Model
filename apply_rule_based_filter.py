import pandas as pd

# -----------------------------
# LOAD DATASET
# -----------------------------
df = pd.read_csv("modeling_dataset.csv")

print("✅ Original dataset shape:", df.shape)

# -----------------------------
# RULE-BASED FILTERING
# -----------------------------

filtered_df = df[
    (df['trend_regime'] == 1) &                # Bull trend
    (df['vol_regime'] == 1) &                  # Medium volatility
    (df['rsi_14'] >= 55) & (df['rsi_14'] <= 70) &  # Healthy momentum
    (df['macd'] > df['signal_line'])            # MACD confirmation
]

print("✅ Filtered dataset shape:", filtered_df.shape)

# -----------------------------
# STATISTICS
# -----------------------------
coverage = len(filtered_df) / len(df)

print("\n📊 Coverage (days kept):", round(coverage * 100, 2), "%")

print("\n--- Target Distribution After Filtering ---")
print(filtered_df['target'].value_counts(normalize=True))

# -----------------------------
# SAVE FILTERED DATASET
# -----------------------------
filtered_df.to_csv("filtered_modeling_dataset.csv", index=False)

print("\n📁 filtered_modeling_dataset.csv saved")
