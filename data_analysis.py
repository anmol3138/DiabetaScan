
import pandas as pd

# Load dataset
df = pd.read_csv("dataset/diabetes.csv")

print("========== DATASET INFORMATION ==========")

# Dataset size
print("\nDataset Shape:")
print(df.shape)

# Column information
print("\nDataset Info:")
df.info()

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Outcome distribution
print("\nOutcome Distribution:")
print(df["Outcome"].value_counts())

print("\n========== ANALYSIS COMPLETED ==========")
