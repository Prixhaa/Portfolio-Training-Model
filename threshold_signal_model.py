import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedShuffleSplit
from sklearn.metrics import classification_report, confusion_matrix

# ----------------------------
# Load dataset
# ----------------------------
df = pd.read_csv("signal_classification_dataset.csv")

X = df.drop(columns=["signal", "date", "index_name"])
y = df["signal"]

# ----------------------------
# Stratified split
# ----------------------------
splitter = StratifiedShuffleSplit(
    n_splits=1, test_size=0.2, random_state=42
)

for train_idx, test_idx in splitter.split(X, y):
    X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
    y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

# ----------------------------
# Train model
# ----------------------------
model = RandomForestClassifier(
    n_estimators=300,
    max_depth=6,
    min_samples_leaf=15,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# ----------------------------
# Predict probabilities
# ----------------------------
proba = model.predict_proba(X_test)[:, 1]

results = X_test.copy()
results["true_signal"] = y_test.values
results["signal_probability"] = proba

# ----------------------------
# Apply threshold
# ----------------------------
THRESHOLD = 0.65
results["predicted_signal"] = (results["signal_probability"] >= THRESHOLD).astype(int)

print("\n--- Threshold Used:", THRESHOLD, "---")
print("\n--- Confusion Matrix ---")
print(confusion_matrix(results["true_signal"], results["predicted_signal"]))

print("\n--- Classification Report ---")
print(classification_report(
    results["true_signal"],
    results["predicted_signal"],
    digits=4
))

print("\n--- Signal Coverage ---")
print(results["predicted_signal"].value_counts(normalize=True))

# Save for inspection
results.to_csv("thresholded_signals.csv", index=False)
print("\n📁 thresholded_signals.csv saved")
