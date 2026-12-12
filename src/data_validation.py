
import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent
file_path = project_path / "dataset" / "cloud_billing_data.csv"

print("FINOPSFLOW - DATA VALIDATION")

if not file_path.exists():
    print("ERROR: Dataset file not found!")
    exit()

df = pd.read_csv(file_path)

print("\n1. Dataset File:")
print("File found successfully")

print("\n2. Dataset Shape:")
print(df.shape)

print("\n3. Required Columns:")
required_columns = ["ProviderName", "ServiceName", "BilledCost", "EffectiveCost"]

for column in required_columns:
    if column in df.columns:
        print(column, "- Available")
    else:
        print(column, "- Missing")

print("\n4. Missing Values:")
print(df.isnull().sum().sum())

print("\n5. Duplicate Records:")
print(df.duplicated().sum())

print("\n6. Invalid Cost Values:")
print((df["BilledCost"] < 0).sum() + (df["EffectiveCost"] < 0).sum())

print("\n7. Date Validation:")
df["BillingPeriodStart"] = pd.to_datetime(
    df["BillingPeriodStart"], errors="coerce"
)
print("Invalid dates:", df["BillingPeriodStart"].isnull().sum())

print("\nDATA VALIDATION COMPLETED")
