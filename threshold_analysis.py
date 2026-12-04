
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score
)

# Load dataset
df = pd.read_csv("dataset/diabetes_cleaned.csv")

X = df.drop("Outcome", axis=1)
y = df["Outcome"]

# Same untouched test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Load Logistic Regression model
model = joblib.load("models/diabetes_model.pkl")

# Get predicted probabilities
probabilities = model.predict_proba(X_test)[:, 1]

print("========== THRESHOLD ANALYSIS ==========")

for threshold in [0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60]:

    predictions = (probabilities >= threshold).astype(int)

    precision = precision_score(
        y_test, predictions, zero_division=0
    )

    recall = recall_score(
        y_test, predictions, zero_division=0
    )

    f1 = f1_score(
        y_test, predictions, zero_division=0
    )

    print(f"\nThreshold: {threshold}")
    print(f"Precision: {precision:.3f}")
    print(f"Recall: {recall:.3f}")
    print(f"F1 Score: {f1:.3f}")

print("\n========== ANALYSIS COMPLETED ==========")
