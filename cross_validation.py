
import pandas as pd
import joblib

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_validate
)

# Load dataset
df = pd.read_csv("dataset/diabetes_cleaned.csv")

X = df.drop("Outcome", axis=1)
y = df["Outcome"]

# Keep test data separate
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Load saved models
logistic_model = joblib.load("models/diabetes_model.pkl")
random_forest_model = joblib.load("models/random_forest_model.pkl")

# 5-fold stratified cross validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scoring = ["accuracy", "precision", "recall", "f1"]

models = {
    "Logistic Regression": logistic_model,
    "Random Forest": random_forest_model
}

print("========== CROSS VALIDATION ==========")

for name, model in models.items():

    scores = cross_validate(
        model,
        X_train,
        y_train,
        cv=cv,
        scoring=scoring
    )

    print("\nModel:", name)

    for metric in scoring:
        values = scores["test_" + metric]

        print(
            metric.capitalize(),
            "Scores:", values.round(3)
        )

        print(
            "Mean", metric.capitalize() + ":",
            round(values.mean(), 4)
        )

print("\n========== CROSS VALIDATION COMPLETED ==========")
