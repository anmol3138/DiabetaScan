
import pandas as pd

print("Downloading Pima Indians Diabetes Dataset...")

url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"

columns = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age",
    "Outcome"
]

df = pd.read_csv(url, header=None, names=columns)

# Verify dataset before saving
if df.shape != (768, 9):
    raise ValueError(f"Unexpected dataset shape: {df.shape}")

df.to_csv("dataset/diabetes.csv", index=False)

print("\nDataset downloaded successfully!")
print("Dataset Shape:", df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nColumn Names:")
print(df.columns.tolist())

print("\nTarget Distribution:")
print(df["Outcome"].value_counts())

print("\nCSV saved at dataset/diabetes.csv")
