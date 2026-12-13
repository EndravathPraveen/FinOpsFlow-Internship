
import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent

csv_path = project_path / "dataset" / "cloud_billing_data.csv"
parquet_path = project_path / "dataset" / "cloud_billing_data.parquet"

df = pd.read_csv(csv_path)

df.to_parquet(parquet_path, engine="pyarrow", index=False)

print("CSV TO PARQUET CONVERSION SUCCESSFUL")

print("\nOriginal CSV Shape:")
print(df.shape)

parquet_df = pd.read_parquet(parquet_path)

print("\nParquet Shape:")
print(parquet_df.shape)

print("\nParquet File Location:")
print(parquet_path)

print("\nFirst 5 Records:")
print(parquet_df.head())
