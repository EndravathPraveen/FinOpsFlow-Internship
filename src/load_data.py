
import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent

file_path = project_path / "dataset" / "cloud_billing_data.csv"

df = pd.read_csv(file_path)

print("FOCUS Dataset Loaded Successfully!")

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())
