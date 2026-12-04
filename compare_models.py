
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# Load dataset
df = pd.read_csv("dataset/diabetes_cleaned.csv")

X = df.drop("Outcome", axis=1)
y = df["Outcome"]

# Same train-test split as Logistic Regression
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Load saved Logistic Regression model
logistic_model = joblib.load("models/diabetes_model.pkl")

# Create Random Forest pipeline
random_forest_model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("classifier", RandomForestClassifier(
        n_estimators=300,
        random_state=42
    ))
])

# Train Random Forest
random_forest_model.fit(X_train, y_train)
# Save Random Forest model
joblib.dump(
    random_forest_model,
    "models/random_forest_model.pkl"
)

print("\nRandom Forest model saved successfully!")

# Evaluate both models
models = {
    "Logistic Regression": logistic_model,
    "Random Forest": random_forest_model
}

for name, model in models.items():

    predictions = model.predict(X_test)

    print("\n==========", name, "==========")

    print("Accuracy:", accuracy_score(y_test, predictions))
    print("Precision:", precision_score(y_test, predictions))
    print("Recall:", recall_score(y_test, predictions))
    print("F1 Score:", f1_score(y_test, predictions))

    print("\nClassification Report:")
    print(classification_report(y_test, predictions))

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, predictions))

print("\n========== MODEL COMPARISON COMPLETED ==========")
