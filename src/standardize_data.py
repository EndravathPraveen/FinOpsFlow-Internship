
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "dataset" / "cloud_billing_data_cleaned.parquet"
OUTPUT_CSV = BASE_DIR / "dataset" / "cloud_billing_data_standardized.csv"
OUTPUT_PARQUET = BASE_DIR / "dataset" / "cloud_billing_data_standardized.parquet"

# Load cleaned dataset
df = pd.read_parquet(INPUT_FILE)

print("FINOPSFLOW DATA STANDARDIZATION")
print("Original shape:", df.shape)

# Select common cloud billing fields
standardized_df = df[
    [
        "ProviderName",
        "BillingAccountId",
        "BillingCurrency",
        "BillingPeriodStart",
        "BillingPeriodEnd",
        "ServiceName",
        "ServiceCategory",
        "RegionId",
        "ResourceId",
        "ConsumedQuantity",
        "ConsumedUnit",
        "BilledCost",
        "EffectiveCost"
    ]
].copy()

# Standardize column names
standardized_df = standardized_df.rename(columns={
    "ProviderName": "Provider",
    "BillingAccountId": "AccountId",
    "BillingCurrency": "Currency",
    "BillingPeriodStart": "BillingStartDate",
    "BillingPeriodEnd": "BillingEndDate",
    "ServiceName": "Service",
    "ServiceCategory": "ServiceType",
    "RegionId": "Region",
    "ResourceId": "Resource",
    "ConsumedQuantity": "UsageQuantity",
    "ConsumedUnit": "UsageUnit"
})

# Standardize text values
text_columns = [
    "Provider", "Currency", "Service",
    "ServiceType", "Region", "UsageUnit"
]

for column in text_columns:
    standardized_df[column] = (
        standardized_df[column]
        .astype("string")
        .str.strip()
    )

# Convert date columns
standardized_df["BillingStartDate"] = pd.to_datetime(
    standardized_df["BillingStartDate"], errors="coerce"
)

standardized_df["BillingEndDate"] = pd.to_datetime(
    standardized_df["BillingEndDate"], errors="coerce"
)

# Save standardized dataset
standardized_df.to_csv(OUTPUT_CSV, index=False)
standardized_df.to_parquet(OUTPUT_PARQUET, index=False)

print("\nStandardized shape:", standardized_df.shape)
print("\nStandardized columns:")
print(standardized_df.columns.tolist())

print("\nProvider counts:")
print(standardized_df["Provider"].value_counts())

print("\nStandardized dataset saved successfully!")
print("CSV:", OUTPUT_CSV)
print("Parquet:", OUTPUT_PARQUET)
