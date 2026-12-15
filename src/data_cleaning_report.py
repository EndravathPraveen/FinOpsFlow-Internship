
import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent

raw_file = project_path / "dataset" / "cloud_billing_data.csv"
cleaned_file = project_path / "dataset" / "cloud_billing_data_cleaned.csv"

raw_df = pd.read_csv(raw_file)
cleaned_df = pd.read_csv(cleaned_file)

report = f"""# FinOpsFlow - Data Cleaning Report

## 1. Dataset Overview
- Original Records: {len(raw_df)}
- Cleaned Records: {len(cleaned_df)}
- Original Columns: {len(raw_df.columns)}
- Cleaned Columns: {len(cleaned_df.columns)}

## 2. Data Quality Checks
- Missing Values in Original Data: {raw_df.isnull().sum().sum()}
- Missing Values in Cleaned Data: {cleaned_df.isnull().sum().sum()}
- Duplicate Records in Cleaned Data: {cleaned_df.duplicated().sum()}

## 3. Cleaning Steps
- Created a separate cleaned CSV copy.
- Removed exact duplicate records.
- Converted available billing date columns.
- Preserved missing values and negative costs for further review.
- Original dataset was not modified.

## 4. Output Files
- cloud_billing_data_cleaned.csv
- cloud_billing_data_cleaned.parquet

## 5. Conclusion
The cleaned dataset was saved separately.
Missing values and negative costs require further investigation.
"""

output_file = project_path / "REPORT.md"
output_file.write_text(report, encoding="utf-8")

print("DATA CLEANING REPORT CREATED")
print("Report saved at:", output_file)
