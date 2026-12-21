
import duckdb
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_FILE = BASE_DIR / "finopsflow.duckdb"
PARQUET_FILE = BASE_DIR / "dataset" / "cloud_billing_data_standardized.parquet"

con = duckdb.connect(str(DATABASE_FILE))


con.execute(f"""
    CREATE OR REPLACE TABLE standardized_cloud_billing AS
    SELECT *
    FROM read_parquet('{PARQUET_FILE.as_posix()}')
""")


print("FINOPSFLOW STANDARDIZED DUCKDB TABLE")
print("------------------------------------")

total_records = con.execute(
    "SELECT COUNT(*) FROM standardized_cloud_billing"
).fetchone()[0]

print("Total records:", total_records)

print("\nTable columns:")
columns = con.execute(
    "DESCRIBE standardized_cloud_billing"
).fetchall()

for column in columns:
    print(column[0], "-", column[1])

print("\nProvider-wise costs:")
result = con.execute("""
    SELECT
        Provider,
        ROUND(SUM(BilledCost), 4) AS Total_Billed_Cost,
        ROUND(SUM(EffectiveCost), 4) AS Total_Effective_Cost
    FROM standardized_cloud_billing
    GROUP BY Provider
    ORDER BY Total_Billed_Cost DESC
""").fetchdf()

print(result)

con.close()

print("\nStandardized DuckDB table created successfully!")
