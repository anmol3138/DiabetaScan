
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("dataset/diabetes_cleaned.csv")

# Calculate correlation
correlation = df.corr(numeric_only=True)

print("========== CORRELATION ANALYSIS ==========")

print("\nCorrelation with Outcome:")
print(correlation["Outcome"].sort_values(ascending=False))

# Create heatmap
plt.figure(figsize=(12, 8))

plt.imshow(correlation, cmap="coolwarm", interpolation="nearest")
plt.colorbar(label="Correlation")

plt.xticks(
    range(len(correlation.columns)),
    correlation.columns,
    rotation=90
)

plt.yticks(
    range(len(correlation.columns)),
    correlation.columns
)

plt.title("Diabetes Dataset Correlation Heatmap")
plt.tight_layout()

# Save heatmap
plt.savefig("dataset/correlation_heatmap.png", dpi=300)

plt.show()

print("\nHeatmap saved successfully!")
# Save correlation matrix
correlation_matrix.to_csv(
    "dataset/correlation_matrix.csv"
)

print("Correlation matrix saved successfully!")
