
import pandas as pd
import joblib

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_val_predict
)
from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score
)

# Load dataset
df = pd.read_csv("dataset/diabetes_cleaned.csv")

X = df.drop("Outcome", axis=1)
y = df["Outcome"]

# Keep test data untouched
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Load Logistic Regression pipeline
model = joblib.load("models/diabetes_model.pkl")

# Generate out-of-fold probabilities on training data
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

oof_probabilities = cross_val_predict(
    model,
    X_train,
    y_train,
    cv=cv,
    method="predict_proba"
)[:, 1]

print("========== TRAINING DATA THRESHOLD SELECTION ==========")

best_threshold = None
best_f1 = -1

for threshold in [0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60]:

    predictions = (
        oof_probabilities >= threshold
    ).astype(int)

    precision = precision_score(
        y_train, predictions, zero_division=0
    )

    recall = recall_score(
        y_train, predictions, zero_division=0
    )

    f1 = f1_score(
        y_train, predictions, zero_division=0
    )

    print(f"\nThreshold: {threshold}")
    print(f"Precision: {precision:.3f}")
    print(f"Recall: {recall:.3f}")
    print(f"F1 Score: {f1:.3f}")

    if f1 > best_f1:
        best_f1 = f1
        best_threshold = threshold

print("\n========== SELECTED THRESHOLD ==========")
print("Best Threshold:", best_threshold)
print("Best Training OOF F1:", round(best_f1, 4))

print("\nTest data has not been used for threshold selection.")
