
import pandas as pd

# Load dataset
df = pd.read_csv("dataset/diabetes.csv")

# Columns where zero may represent missing measurement
check_columns = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI"
]

print("========== ZERO VALUES ANALYSIS ==========")

for column in check_columns:
    zero_count = (df[column] == 0).sum()
    percentage = (zero_count / len(df)) * 100

    print(f"\nColumn: {column}")
    print(f"Zero Values: {zero_count}")
    print(f"Percentage: {percentage:.2f}%")

print("\n========== ANALYSIS COMPLETED ==========")
