
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_FILE = BASE_DIR / "finopsflow.duckdb"

con = duckdb.connect(str(DATABASE_FILE), read_only=True)

print("FINOPSFLOW STANDARDIZED DATA VALIDATION")
print("=" * 45)

total_records = con.execute("""
SELECT COUNT(*)
FROM standardized_cloud_billing
""").fetchone()[0]

duplicate_records = con.execute("""
SELECT COUNT(*) - COUNT(DISTINCT
    (Provider, AccountId, BillingStartDate, Service, Resource, BilledCost))
FROM standardized_cloud_billing
""").fetchone()[0]

missing_costs = con.execute("""
SELECT COUNT(*)
FROM standardized_cloud_billing
WHERE BilledCost IS NULL OR EffectiveCost IS NULL
""").fetchone()[0]

negative_costs = con.execute("""
SELECT COUNT(*)
FROM standardized_cloud_billing
WHERE BilledCost < 0 OR EffectiveCost < 0
""").fetchone()[0]

print("Total records:", total_records)
print("Duplicate records:", duplicate_records)
print("Missing cost records:", missing_costs)
print("Negative cost records:", negative_costs)

print("\nProvider record counts:")
print(con.execute("""
SELECT Provider, COUNT(*) AS Total_Records
FROM standardized_cloud_billing
GROUP BY Provider
ORDER BY Provider
""").fetchdf())

con.close()

print("\nData validation completed successfully!")
