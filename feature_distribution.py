
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("dataset/diabetes_cleaned.csv")

# Select important features
features = [
    "Glucose",
    "BMI",
    "Age",
    "BloodPressure"
]

# Create 2x2 histogram plots
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

for feature, ax in zip(features, axes.flatten()):

    ax.hist(df[feature].dropna(), bins=20)

    ax.set_title(feature + " Distribution")
    ax.set_xlabel(feature)
    ax.set_ylabel("Frequency")

plt.suptitle("Feature Distribution Analysis")
plt.tight_layout()

# Save visualization
plt.savefig(
    "dataset/feature_distribution.png",
    dpi=300
)

plt.show()

print("Feature distribution analysis completed!")
print("Chart saved successfully!")
