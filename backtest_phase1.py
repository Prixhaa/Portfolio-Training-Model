import pandas as pd
import numpy as np

# ----------------------------
# Load model outputs
# ----------------------------
df = pd.read_csv("thresholded_signals.csv")

# Safety check
required_cols = ["date", "true_signal", "predicted_signal", "signal_probability", "future_return"]
missing = [c for c in required_cols if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns: {missing}")

# ----------------------------
# Separate signal vs no-signal days
# ----------------------------
signal_days = df[df["predicted_signal"] == 1]
no_signal_days = df[df["predicted_signal"] == 0]

# ----------------------------
# Performance metrics
# ----------------------------
def performance_stats(data, label):
    returns = data["future_return"]

    print(f"\n--- {label} ---")
    print(f"Days: {len(returns)}")
    print(f"Avg Return: {returns.mean():.4%}")
    print(f"Median Return: {returns.median():.4%}")
    print(f"Win Rate: {(returns > 0).mean():.2%}")
    print(f"Max Gain: {returns.max():.4%}")
    print(f"Max Loss: {returns.min():.4%}")

# ----------------------------
# Results
# ----------------------------
performance_stats(signal_days, "SIGNAL DAYS")
performance_stats(no_signal_days, "NO-SIGNAL DAYS")

# ----------------------------
# Cumulative return simulation
# ----------------------------
signal_cum = (1 + signal_days["future_return"]).cumprod()
baseline_cum = (1 + no_signal_days["future_return"]).cumprod()

print("\n--- Cumulative Growth ---")
print(f"Signal final multiplier: {signal_cum.iloc[-1]:.3f}")
print(f"No-signal final multiplier: {baseline_cum.iloc[-1]:.3f}")

# Save for inspection
signal_days.to_csv("signal_days_backtest.csv", index=False)
no_signal_days.to_csv("no_signal_days_backtest.csv", index=False)

print("\n📁 Backtest files saved")
