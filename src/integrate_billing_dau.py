import pandas as pd

billing = pd.read_csv("dataset/cloud_billing_data_standardized.csv")
dau = pd.read_csv("dataset/dau_data.csv")

billing["Month"] = pd.to_datetime(billing["BillingStartDate"]).dt.to_period("M").astype(str)
dau["Date"] = pd.to_datetime(dau["Date"])
dau["Month"] = dau["Date"].dt.to_period("M").astype(str)

monthly_billing = billing.groupby("Month").agg(
    TotalBilledCost=("BilledCost", "sum"),
    TotalEffectiveCost=("EffectiveCost", "sum")
).reset_index()

monthly_dau = dau.groupby("Month").agg(
    Days=("Date", "count"),
    AverageDAU=("ActiveUsers", "mean"),
    TotalDailyActiveUsers=("ActiveUsers", "sum")
).reset_index()

result = pd.merge(monthly_billing, monthly_dau, on="Month", how="inner")

result["AverageDAU"] = result["AverageDAU"].round(2)
result["BilledCostPerAverageDAU"] = (
    result["TotalBilledCost"] / result["AverageDAU"]
).round(6)
result["EffectiveCostPerAverageDAU"] = (
    result["TotalEffectiveCost"] / result["AverageDAU"]
).round(6)

result.to_csv("dataset/cloud_cost_dau_monthly.csv", index=False)

print("BILLING AND DAU INTEGRATION")
print("=" * 50)
print(result.to_string(index=False))
print("\nIntegration file created successfully.")