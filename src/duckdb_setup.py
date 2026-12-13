
import duckdb
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent

parquet_path = project_path / "dataset" / "cloud_billing_data.parquet"
database_path = project_path / "finopsflow.duckdb"

connection = duckdb.connect(str(database_path))

connection.execute("""
CREATE OR REPLACE TABLE cloud_billing AS
SELECT *
FROM read_parquet(?)
""", [str(parquet_path)])

print("FINOPSFLOW DUCKDB SETUP SUCCESSFUL")

print("\nTotal Records:")
print(connection.execute(
    "SELECT COUNT(*) FROM cloud_billing"
).fetchone()[0])

print("\nTotal Columns:")
print(len(connection.execute(
    "DESCRIBE cloud_billing"
).fetchall()))

print("\nTable Preview:")
print(connection.execute(
    "SELECT * FROM cloud_billing LIMIT 5"
).df())

connection.close()
