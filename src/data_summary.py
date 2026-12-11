
import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent

file_path = project_path / "dataset" / "cloud_billing_data.csv"

df = pd.read_csv(file_path)

print("FINOPSFLOW DATA SUMMARY")

print("\nTotal Records:")
print(len(df))

print("\nTotal Columns:")
print(len(df.columns))

print("\nCloud Providers:")
print(df["ProviderName"].value_counts())

print("\nTop 10 Cloud Services:")
print(df["ServiceName"].value_counts().head(10))

print("\nTotal Billed Cost:")
print(df["BilledCost"].sum())

print("\nTotal Effective Cost:")
print(df["EffectiveCost"].sum())
