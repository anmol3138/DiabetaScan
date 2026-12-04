
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    roc_auc_score
)

# Load dataset
df = pd.read_csv("dataset/diabetes_cleaned.csv")

X = df.drop("Outcome", axis=1)
y = df["Outcome"]

# Same train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Load Logistic Regression model
model = joblib.load("models/diabetes_model.pkl")

# Selected threshold from training cross-validation
threshold = 0.40

# Predict probabilities
probabilities = model.predict_proba(X_test)[:, 1]

# Apply selected threshold
predictions = (probabilities >= threshold).astype(int)

# Evaluation
print("========== FINAL MODEL EVALUATION ==========")

print("Model: Logistic Regression")
print("Threshold:", threshold)

print("\nAccuracy:", accuracy_score(y_test, predictions))
print("Precision:", precision_score(y_test, predictions))
print("Recall:", recall_score(y_test, predictions))
print("F1 Score:", f1_score(y_test, predictions))
print("ROC-AUC:", roc_auc_score(y_test, probabilities))

print("\nClassification Report:")
print(classification_report(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\n========== FINAL EVALUATION COMPLETED ==========")
