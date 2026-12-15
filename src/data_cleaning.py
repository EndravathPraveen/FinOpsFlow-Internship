
import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent

input_file = project_path / "dataset" / "cloud_billing_data.csv"
output_file = project_path / "dataset" / "cloud_billing_data_cleaned.csv"

df = pd.read_csv(input_file)

print("FINOPSFLOW - DATA CLEANING")

print("\nOriginal Records:", len(df))

# Remove exact duplicate records
df = df.drop_duplicates()

# Convert available date columns
date_columns = [
    "BillingPeriodStart",
    "BillingPeriodEnd"
]

for column in date_columns:
    if column in df.columns:
        df[column] = pd.to_datetime(df[column], errors="coerce")

# Preserve missing values and negative costs for review
print("\nMissing Values:", df.isnull().sum().sum())
print("Duplicate Records:", df.duplicated().sum())

# Save cleaned copy without changing original data
df.to_csv(output_file, index=False)

print("\nCleaned Records:", len(df))
print("Cleaned Dataset Saved:", output_file)
print("\nDATA CLEANING COMPLETED")

