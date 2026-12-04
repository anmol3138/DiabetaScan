
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("dataset/diabetes_cleaned.csv")

# Calculate outcome counts
outcome_counts = df["Outcome"].value_counts().sort_index()

# Create bar chart
plt.figure(figsize=(8, 5))

plt.bar(
    ["Negative (0)", "Positive (1)"],
    outcome_counts.values
)

plt.title("Diabetes Dataset - Outcome Distribution")
plt.xlabel("Outcome Class")
plt.ylabel("Number of Records")

for i, value in enumerate(outcome_counts.values):
    plt.text(i, value + 5, str(value), ha="center")

plt.tight_layout()

# Save chart
plt.savefig("dataset/outcome_distribution.png", dpi=300)

plt.show()

print("Visualization saved successfully!")
