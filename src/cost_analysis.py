
import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent
file_path = project_path / "dataset" / "cloud_billing_data.csv"

df = pd.read_csv(file_path)

print("FINOPSFLOW - CLOUD COST ANALYSIS")

print("\n1. Total Billed Cost:")
print(df["BilledCost"].sum())

print("\n2. Total Effective Cost:")
print(df["EffectiveCost"].sum())

print("\n3. Provider-wise Billed Cost:")
print(df.groupby("ProviderName")["BilledCost"].sum())

print("\n4. Top 10 Expensive Services:")
print(df.groupby("ServiceName")["BilledCost"].sum().sort_values(ascending=False).head(10))

print("\n5. Average Billed Cost:")
print(df["BilledCost"].mean())

print("\n6. Highest Cost Record:")
print(df.loc[df["BilledCost"].idxmax(), ["ProviderName", "ServiceName", "BilledCost"]])
