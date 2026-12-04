
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("dataset/diabetes_cleaned.csv")

# Calculate correlation matrix
correlation_matrix = df.corr()

# Round values
correlation_matrix = correlation_matrix.round(4)

# Save CSV report
correlation_matrix.to_csv(
    "dataset/correlation_matrix.csv"
)

print("Correlation matrix saved successfully!")
print("\nCorrelation with Outcome:")
print(
    correlation_matrix["Outcome"]
    .sort_values(ascending=False)
)
