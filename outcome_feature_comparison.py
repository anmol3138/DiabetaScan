
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("dataset/diabetes_cleaned.csv")

# Features for comparison
features = [
    "Glucose",
    "BMI",
    "Age",
    "BloodPressure"
]

# Create 2x2 subplot figure
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

axes = axes.flatten()

# Compare each feature by Outcome
for i, feature in enumerate(features):

    df.boxplot(
        column=feature,
        by="Outcome",
        ax=axes[i],
        tick_labels=["Outcome 0", "Outcome 1"]
    )

    axes[i].set_title(f"{feature} by Outcome")
    axes[i].set_xlabel("Outcome Class")
    axes[i].set_ylabel(feature)

# Main title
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
