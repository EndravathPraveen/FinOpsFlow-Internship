import pandas as pd

billing = pd.read_csv("dataset/cloud_billing_data_standardized.csv")
dau = pd.read_csv("dataset/dau_data.csv")

billing["Month"] = pd.to_datetime(
    billing["BillingStartDate"]
).dt.to_period("M").astype(str)

dau["Date"] = pd.to_datetime(dau["Date"])
dau["Month"] = dau["Date"].dt.to_period("M").astype(str)

provider_analysis = billing.groupby(
    ["Month", "Provider"]
).agg(
    Records=("Provider", "size"),
    TotalBilledCost=("BilledCost", "sum"),
    TotalEffectiveCost=("EffectiveCost", "sum")
).reset_index()

monthly_dau = dau.groupby("Month").agg(
    AverageDAU=("ActiveUsers", "mean")
).reset_index()

monthly_total = billing.groupby("Month").agg(
    MonthlyTotalBilledCost=("BilledCost", "sum")
).reset_index()

result = provider_analysis.merge(
    monthly_dau, on="Month", how="left"
)

result = result.merge(
    monthly_total, on="Month", how="left"
)

result["BilledCostSharePercent"] = (
    result["TotalBilledCost"] /
    result["MonthlyTotalBilledCost"] * 100
).round(2)

result["ProviderCostPerOverallAverageDAU"] = (
    result["TotalBilledCost"] / result["AverageDAU"]
).round(6)

result.to_csv(
    "dataset/provider_cost_dau_analysis.csv",
    index=False
)

print("PROVIDER COST AND DAU ANALYSIS")
print("=" * 65)
print(result.to_string(index=False))
print("\nAnalysis file created successfully.")