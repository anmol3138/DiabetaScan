
import pandas as pd

df = pd.read_csv("dataset/diabetes_cleaned.csv")

features = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age"
]

all_results = []

for outcome in [0, 1]:

    group = df[df["Outcome"] == outcome][features]

    statistics = group.describe().T

    statistics["Outcome"] = outcome

    all_results.append(statistics)

# Combine both groups
final_report = pd.concat(all_results)

# Save report
final_report.to_csv(
    "dataset/statistical_summary.csv"
)

print("Statistical report saved successfully!")
print(final_report.round(2))

