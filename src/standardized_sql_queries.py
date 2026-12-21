
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_FILE = BASE_DIR / "finopsflow.duckdb"

con = duckdb.connect(str(DATABASE_FILE), read_only=True)

print("FINOPSFLOW STANDARDIZED SQL ANALYSIS")

print("\n1. TOTAL CLOUD COST")
print(con.execute("""
SELECT
    ROUND(SUM(BilledCost), 4) AS Total_Billed_Cost,
    ROUND(SUM(EffectiveCost), 4) AS Total_Effective_Cost
FROM standardized_cloud_billing
""").fetchdf())

print("\n2. PROVIDER-WISE COST")
print(con.execute("""
SELECT Provider,
       ROUND(SUM(BilledCost), 4) AS Billed_Cost,
       ROUND(SUM(EffectiveCost), 4) AS Effective_Cost
FROM standardized_cloud_billing
GROUP BY Provider
ORDER BY Billed_Cost DESC
""").fetchdf())

print("\n3. TOP 10 SERVICES")
print(con.execute("""
SELECT Service,
       ROUND(SUM(BilledCost), 4) AS Total_Billed_Cost
FROM standardized_cloud_billing
GROUP BY Service
ORDER BY Total_Billed_Cost DESC
LIMIT 10
""").fetchdf())

print("\n4. MONTHLY COST TREND")
print(con.execute("""
SELECT DATE_TRUNC('month', BillingStartDate) AS Billing_Month,
       ROUND(SUM(BilledCost), 4) AS Billed_Cost,
       ROUND(SUM(EffectiveCost), 4) AS Effective_Cost
FROM standardized_cloud_billing
GROUP BY Billing_Month
ORDER BY Billing_Month
""").fetchdf())

print("\n5. TOP 10 RESOURCES")
print(con.execute("""
SELECT Provider, Service, Resource,
       ROUND(SUM(BilledCost), 4) AS Total_Billed_Cost
FROM standardized_cloud_billing
GROUP BY Provider, Service, Resource
ORDER BY Total_Billed_Cost DESC
LIMIT 10
""").fetchdf())

con.close()

print("\nSQL analysis completed successfully!")
