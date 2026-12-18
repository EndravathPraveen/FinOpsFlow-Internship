
import pandas as pd
from pathlib import Path

# Original FOCUS field to standardized field mapping
field_mapping = {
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
    "ConsumedUnit": "UsageUnit",
    "BilledCost": "BilledCost",
    "EffectiveCost": "EffectiveCost"
}

# Create mapping DataFrame
mapping_df = pd.DataFrame(
    list(field_mapping.items()),
    columns=["Original_Field", "Standardized_Field"]
)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = BASE_DIR / "dataset" / "field_mapping.csv"

# Save mapping documentation
mapping_df.to_csv(OUTPUT_FILE, index=False)

# Display results
print("FINOPSFLOW FIELD MAPPING")
print("-" * 40)
print(mapping_df.to_string(index=False))
print("\nTotal mapped fields:", len(mapping_df))
print("\nMapping file saved at:", OUTPUT_FILE)
