
import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent

csv_file = project_path / "dataset" / "cloud_billing_data_cleaned.csv"
parquet_file = project_path / "dataset" / "cloud_billing_data_cleaned.parquet"

df = pd.read_csv(csv_file)

df.to_parquet(parquet_file, engine="pyarrow", index=False)

parquet_df = pd.read_parquet(parquet_file)

print("CLEANED CSV TO PARQUET CONVERSION SUCCESSFUL")
print("\nCSV Records:", len(df))
print("Parquet Records:", len(parquet_df))
print("Parquet Columns:", len(parquet_df.columns))
print("Saved File:", parquet_file)
