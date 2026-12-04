
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("dataset/diabetes_cleaned.csv")

# Features to compare
features = [
    "Glucose",
    "BMI",
    "Age",
    "BloodPressure"
]

# Create comparison plots
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

for feature, ax in zip(features, axes.flatten()):

    group_0 = df[df["Outcome"] == 0][feature].dropna()
    group_1 = df[df["Outcome"] == 1][feature].dropna()

    ax.boxplot(
        [group_0, group_1],
        tick_labels=["Outcome 0", "Outcome 1"]
    )

    ax.set_title(feature + " by Outcome")
    ax.set_ylabel(feature)
    ax.set_xlabel("Outcome Class")

plt.suptitle("Outcome-wise Feature Comparison")
plt.tight_layout()

# Save chart
plt.savefig(
    "dataset/outcome_feature_comparison.png",
    dpi=300
)

plt.show()

print("Outcome-wise feature comparison completed!")
print("Chart saved successfully!")
