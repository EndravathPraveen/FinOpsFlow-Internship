
import duckdb
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent
database_path = project_path / "finopsflow.duckdb"

connection = duckdb.connect(str(database_path))

print("FINOPSFLOW - DUCKDB SQL QUERY TESTING")

print("\n1. Total Billing Records:")
print(connection.execute("""
SELECT COUNT(*)
FROM cloud_billing
""").fetchone()[0])

print("\n2. Provider-wise Billed Cost:")
print(connection.execute("""
SELECT ProviderName, SUM(BilledCost) AS TotalCost
FROM cloud_billing
GROUP BY ProviderName
ORDER BY TotalCost DESC
""").df())

print("\n3. Top 10 Expensive Services:")
print(connection.execute("""
SELECT ServiceName, SUM(BilledCost) AS TotalCost
FROM cloud_billing
GROUP BY ServiceName
ORDER BY TotalCost DESC
LIMIT 10
""").df())

print("\n4. Monthly Effective Cost:")
print(connection.execute("""
SELECT
    DATE_TRUNC('month', CAST(BillingPeriodStart AS DATE)) AS BillingMonth,
    SUM(EffectiveCost) AS TotalEffectiveCost
FROM cloud_billing
GROUP BY BillingMonth
ORDER BY BillingMonth
""").df())

print("\n5. Average Effective Cost:")
print(connection.execute("""
SELECT AVG(EffectiveCost)
FROM cloud_billing
""").fetchone()[0])

connection.close()

print("\nSQL QUERY TESTING COMPLETED")
