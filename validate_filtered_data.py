import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# LOAD DATA
# -----------------------------
full_df = pd.read_csv("modeling_dataset.csv")
filtered_df = pd.read_csv("filtered_modeling_dataset.csv")

full_df['date'] = pd.to_datetime(full_df['date'])
filtered_df['date'] = pd.to_datetime(filtered_df['date'])

print("Full dataset size:", len(full_df))
print("Filtered dataset size:", len(filtered_df))

# -----------------------------
# 1️⃣ TEMPORAL COVERAGE CHECK
# -----------------------------
plt.figure(figsize=(14,6))

# Plot full price series (NIFTY only for clarity)
nifty_full = full_df[full_df['index_name'] == 'NIFTY']
nifty_filtered = filtered_df[filtered_df['index_name'] == 'NIFTY']

plt.plot(nifty_full['date'], nifty_full['sma_50'], alpha=0.4, label="SMA 50 (Context)")
plt.scatter(
    nifty_filtered['date'],
    nifty_filtered['sma_50'],
    color='red',
    s=15,
    label='Filtered Signal Days'
)

plt.title("Temporal Coverage of Filtered Signal Days (NIFTY)")
plt.xlabel("Date")
plt.ylabel("Price Level (via SMA)")
plt.legend()
plt.tight_layout()
plt.show()

# -----------------------------
# 2️⃣ RETURN DISTRIBUTION CHECK
# -----------------------------
plt.figure(figsize=(12,5))

plt.hist(
    full_df['target'],
    bins=2,
    alpha=0.5,
    label='Full Dataset'
)

plt.hist(
    filtered_df['target'],
    bins=2,
    alpha=0.7,
    label='Filtered Dataset'
)

plt.title("Target Distribution: Full vs Filtered")
plt.legend()
plt.tight_layout()
plt.show()

# -----------------------------
# NUMERICAL COMPARISON
# -----------------------------
print("\n--- TARGET DISTRIBUTION COMPARISON ---")
print("\nFull Dataset:")
print(full_df['target'].value_counts(normalize=True))

print("\nFiltered Dataset:")
print(filtered_df['target'].value_counts(normalize=True))
