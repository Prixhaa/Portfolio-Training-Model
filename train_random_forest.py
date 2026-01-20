import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("modeling_dataset.csv")

# Sort by time (CRITICAL)
df = df.sort_values(by=['index_name', 'date'])

features = [
    'rsi_14', 'macd', 'signal_line',
    'sma_20', 'sma_50',
    'ema_12', 'ema_26',
    'volatility_20',
    'vol_regime',
    'trend_regime'
]

X = df[features]
y = df['target']

# -----------------------------
# TIME-BASED SPLIT (80/20)
# -----------------------------
split_idx = int(len(df) * 0.8)

X_train, X_test = X.iloc[:split_idx], X.iloc[split_idx:]
y_train, y_test = y.iloc[:split_idx], y.iloc[split_idx:]

print("Train size:", X_train.shape)
print("Test size:", X_test.shape)

# -----------------------------
# RANDOM FOREST MODEL
# -----------------------------
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=8,
    min_samples_leaf=50,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# -----------------------------
# EVALUATION
# -----------------------------
y_pred = model.predict(X_test)

acc = accuracy_score(y_test, y_pred)
print("\n🎯 Accuracy:", round(acc, 4))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))
