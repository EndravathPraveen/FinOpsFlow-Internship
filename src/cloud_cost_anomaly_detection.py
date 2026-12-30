import pandas as pd

df = pd.read_csv("dataset/cloud_billing_data_standardized.csv")

anomaly_results = []

positive_costs = df[df["BilledCost"] > 0]

for provider, group in positive_costs.groupby("Provider"):
    q1 = group["BilledCost"].quantile(0.25)
    q3 = group["BilledCost"].quantile(0.75)
    iqr = q3 - q1
    upper_limit = q3 + (1.5 * iqr)

    anomalies = group[group["BilledCost"] > upper_limit].copy()

    anomalies["AnomalyType"] = "High Positive Cost - IQR"
    anomalies["IQRUpperLimit"] = upper_limit

    anomaly_results.append(anomalies)

negative_costs = df[df["BilledCost"] < 0].copy()

negative_costs["AnomalyType"] = "Negative Cost - Review Credit"
negative_costs["IQRUpperLimit"] = None

anomaly_results.append(negative_costs)

result = pd.concat(anomaly_results, ignore_index=True)

result["Month"] = pd.to_datetime(
    result["BillingStartDate"]
).dt.to_period("M").astype(str)

columns = [
    "Month",
    "Provider",
    "Service",
    "Resource",
    "BillingStartDate",
    "BilledCost",
    "EffectiveCost",
    "AnomalyType",
    "IQRUpperLimit"
]

result = result[columns]

result.to_csv(
    "dataset/cloud_cost_anomaly_report.csv",
    index=False
)

print("CLOUD COST ANOMALY DETECTION")
print("=" * 55)
print("Total High Cost Candidates:",
      (result["AnomalyType"] == "High Positive Cost - IQR").sum())
print("Negative Cost Review Records:",
      (result["AnomalyType"] == "Negative Cost - Review Credit").sum())
print("\nProvider-wise High Cost Candidates:")
print(
    result[result["AnomalyType"] == "High Positive Cost - IQR"]
    .groupby("Provider").size().to_string()
)
print("\nAnomaly report created successfully.")