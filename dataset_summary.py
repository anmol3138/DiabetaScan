
import pandas as pd

df = pd.read_csv("dataset/diabetes_cleaned.csv")

print("========== DATASET SUMMARY ==========")

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nOutcome Distribution:")
print(df["Outcome"].value_counts())

print("\nDataset Summary Completed!")
