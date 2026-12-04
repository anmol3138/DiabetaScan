
import joblib
import pandas as pd

# Load trained model
model = joblib.load("models/diabetes_model.pkl")

# Load dataset to get feature names
df = pd.read_csv("dataset/diabetes_cleaned.csv")

# Final model package
final_model = {
    "model": model,
    "threshold": 0.40,
    "features": list(df.drop("Outcome", axis=1).columns)
}

# Save final model package
joblib.dump(
    final_model,
    "models/diabetascan_final.pkl"
)

print("========== FINAL MODEL SAVED ==========")
print("Model: Logistic Regression")
print("Threshold:", final_model["threshold"])
print("Saved at: models/diabetascan_final.pkl")
print("Features:", final_model["features"])
