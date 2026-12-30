# FinOpsFlow – Weeks 1 & 2 Progress Report

## 1. Project Overview

**Project Name:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

**Objective:** Analyze cloud billing data, standardize billing records, perform cost analysis, and prepare data for unit economics and dashboard development.

**Dataset:** Sample FOCUS-format cloud billing dataset.

- Original Records: 10,000
- Original Columns: 44
- Cloud Providers: AWS, Microsoft, Oracle
- Currency: USD

## 2. Week 1 – Data Collection and Cleaning

### Data Quality Checks
- Original Records: 10,000
- Cleaned Records: 10,000
- Original Columns: 44
- Cleaned Columns: 44
- Missing Values: 91,019
- Exact Duplicate Records: 0

### Cleaning Activities
- Loaded and explored the cloud billing dataset using Pandas.
- Performed data summary and cost analysis.
- Validated billing dates and cost values.
- Removed exact duplicate records.
- Converted available billing date columns.
- Preserved missing values and negative costs for further investigation.
- Generated cleaned CSV and Parquet files.
- Created a data cleaning report.

### Week 1 Output Files
- `cloud_billing_data_cleaned.csv`
- `cloud_billing_data_cleaned.parquet`
- `REPORT.md`

## 3. Week 2 – Data Standardization and SQL/dbt Analysis

### 3.1 Data Standardization

Standardized the existing FOCUS-format billing dataset into 13 selected common fields.

Fields include:
- Provider
- AccountId
- Currency
- BillingStartDate
- BillingEndDate
- Service
- ServiceType
- Region
- Resource
- UsageQuantity
- UsageUnit
- BilledCost
- EffectiveCost

Output:
- 10,000 records
- 13 standardized columns
- Standardized CSV and Parquet files
- Field mapping documentation

### 3.2 DuckDB Integration

- Loaded standardized Parquet data into DuckDB.
- Created the `standardized_cloud_billing` table.
- Performed SQL-based cost analysis.
- Analyzed provider costs, service costs, monthly trends, and resource costs.

### 3.3 dbt Transformations

Installed and configured:
- dbt Core 1.12.8
- dbt-duckdb 1.12.0

Created three dbt models:
1. `stg_cloud_billing` – staging and filtering billing records.
2. `provider_cost_analysis` – aggregated cost analysis by provider and currency.
3. `service_cost_analysis` – aggregated cost analysis by service, service type, and currency.

### 3.4 Provider Analysis

| Provider | Records | Billed Cost (USD) | Effective Cost (USD) |
|---|---:|---:|---:|
| AWS | 9,441 | 112.1662 | 55.0000 |
| Microsoft | 491 | 34.0750 | 41.3619 |
| Oracle | 68 | 5.1889 | 5.0000 |

### 3.5 dbt Testing and Documentation

- Configured not-null tests for Provider, Currency, BilledCost, and EffectiveCost.
- All four data quality tests passed.
- Generated dbt documentation.
- Verified all three models in the dbt documentation interface.

### Week 2 Output Files
- `cloud_billing_data_standardized.csv`
- `cloud_billing_data_standardized.parquet`
- `field_mapping.csv`
- `standardized_duckdb.py`
- `standardized_sql_queries.py`
- `standardized_data_validation.py`
- `finopsflow_dbt/` dbt project and models

## 4. Final Verification

Complete dbt build results:

| Check | Result |
|---|---:|
| Staging view | PASS |
| Provider cost model | PASS |
| Service cost model | PASS |
| Data quality tests | 4/4 PASS |
| Total operations | 7/7 PASS |
| Errors | 0 |
| Warnings | 0 |

## 5. Tools and Technologies

- Python
- Pandas
- NumPy
- CSV and Parquet
- DuckDB
- SQL
- dbt Core
- dbt-duckdb
- Git and GitHub

## 6. Conclusion

Weeks 1 and 2 covered data exploration, cleaning, standardization, DuckDB integration, SQL analysis, dbt transformations, testing, and documentation.

The prepared dataset and analytical models provide a foundation for the next stages of the FinOpsFlow project, including user activity integration, cloud cost per active user, trend analysis, anomaly detection, and dashboard development.




# Week 3 – DAU Integration, Unit Economics and Anomaly Detection

## 1. Daily Active Users (DAU) Dataset

- Created a synthetic daily active users dataset using Python, Pandas and NumPy.
- Dataset contains 61 daily records from September 1, 2024 to October 31, 2024.
- Minimum active users: 728.
- Maximum active users: 1,094.
- Validation completed with no missing values or duplicate dates.

## 2. Cloud Billing and DAU Integration

- Integrated standardized cloud billing data with monthly DAU summaries.
- Calculated monthly average DAU and total daily active users.
- Calculated billed cost and effective cost per average DAU.

| Month | Average DAU | Billed Cost | Billed Cost per Average DAU |
|---|---:|---:|---:|
| September 2024 | 847.67 | 151.416480 | 0.178627 |
| October 2024 | 1007.90 | 0.013611 | 0.000014 |

## 3. Provider-wise Cost Analysis

Analyzed AWS, Microsoft and Oracle billing costs.

- AWS billed cost: 112.1662.
- Microsoft billed cost: 34.0750.
- Oracle billed cost: 5.1889.
- AWS contributed 74.08% of September billed cost.
- Microsoft contributed 22.50%.
- Oracle contributed 3.42%.

## 4. Cloud Cost Anomaly Detection

Implemented the Interquartile Range (IQR) method to identify unusually high positive billing costs separately for each provider.

| Provider | High Cost Candidates |
|---|---:|
| AWS | 981 |
| Microsoft | 77 |
| Oracle | 5 |
| **Total** | **1,063** |

- Identified 193 negative billed-cost records for separate credit and adjustment review.
- Generated `dataset/cloud_cost_anomaly_report.csv` containing 1,256 records.

## 5. Validation Results

- DAU dataset validation: Passed.
- Billing and DAU integration validation: Passed.
- Provider cost analysis validation: Passed.
- Anomaly report validation: Passed.
- Missing Resource values: 57, inherited from the source dataset.
- IQR upper-limit values are intentionally blank for negative-cost review records.

## 6. Limitations

- DAU figures are synthetic sample data, not actual customer activity.
- October billing contains only two records, so its cost figures should not be interpreted as representative monthly cloud spending.
- IQR identifies statistical candidates, not confirmed billing errors.
- Negative billing costs may represent credits or adjustments and require further investigation.

## 7. Tools Used

Python, Pandas, NumPy, CSV, IQR Statistical Method and GitHub.

**Week 3 Status: Completed**