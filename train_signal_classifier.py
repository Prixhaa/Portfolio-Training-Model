import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import StratifiedShuffleSplit

# ----------------------------
# Load dataset
# ----------------------------
df = pd.read_csv("signal_classification_dataset.csv")

# Drop non-numeric / identifier columns
X = df.drop(columns=["signal", "date", "index_name"])
y = df["signal"]

print("\n--- Overall Signal Distribution ---")
print(y.value_counts(normalize=True))

# ----------------------------
# Stratified split (CRITICAL)
# ----------------------------
splitter = StratifiedShuffleSplit(
    n_splits=1, test_size=0.2, random_state=42
)

for train_idx, test_idx in splitter.split(X, y):
    X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
    y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

print("\n--- Test Set Signal Distribution ---")
print(y_test.value_counts(normalize=True))

# ----------------------------
# Train model with class weights
# ----------------------------
model = RandomForestClassifier(
    n_estimators=300,
    max_depth=6,
    min_samples_leaf=15,
    class_weight="balanced",  # KEY FIX
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# ----------------------------
# Predictions
# ----------------------------
y_pred = model.predict(X_test)

print("\n--- Confusion Matrix ---")
print(confusion_matrix(y_test, y_pred))

print("\n--- Classification Report ---")
print(classification_report(y_test, y_pred, digits=4))

# ----------------------------
# Feature importance (sanity check)
# ----------------------------
importances = pd.Series(
    model.feature_importances_, index=X.columns
).sort_values(ascending=False)

print("\n--- Top 10 Important Features ---")
print(importances.head(10))


