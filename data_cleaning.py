
import pandas as pd

# Load original dataset
df = pd.read_csv("dataset/diabetes.csv")

# Columns where zero represents a missing measurement
columns_to_clean = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI"
]

print("========== DATA CLEANING ==========")

# Replace invalid zero measurements with NaN
for column in columns_to_clean:
    df.loc[df[column] == 0, column] = float("nan")

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Save cleaned dataset
df.to_csv("dataset/diabetes_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("Dataset Shape:", df.shape)

print("\n========== CLEANING COMPLETED ==========")
