# FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

## Project Overview
FinOpsFlow is a cloud cost analytics project that analyzes cloud billing data to understand provider-wise expenses, service costs, and cost trends.

## Project Objectives
- Load and explore cloud billing datasets.
- Clean and validate billing records.
- Standardize billing data into common fields.
- Analyze cloud spending across providers and services.
- Store and query billing data using DuckDB.
- Build analytical models using dbt.
- Prepare data for cost-per-user analysis and anomaly detection.

## Dataset
- Total Records: 10,000
- Original Columns: 44
- Providers: AWS, Microsoft, Oracle
- Currency: USD
- Format: CSV and Parquet
- Dataset Location: `dataset/`

Note: The project uses a sample FOCUS-format cloud billing dataset.

## Technologies Used
- Python
- Pandas
- NumPy
- PyArrow
- CSV and Parquet
- DuckDB
- SQL
- dbt Core
- dbt-duckdb
- Git and GitHub

## Week 1 – Data Collection and Cleaning
- Loaded and explored 10,000 billing records.
- Performed initial cost analysis.
- Validated billing data.
- Removed exact duplicate records.
- Preserved missing values and negative costs for further investigation.
- Converted CSV data into Parquet format.
- Created a DuckDB database and performed SQL queries.
- Generated a data cleaning report.

## Week 2 – Standardization and dbt Analysis
- Standardized 10,000 records into 13 common fields.
- Generated standardized CSV and Parquet datasets.
- Created field mapping documentation.
- Integrated standardized data with DuckDB.
- Performed provider-wise and service-wise SQL analysis.
- Configured dbt Core with DuckDB.
- Created three dbt models:
  1. `stg_cloud_billing`
  2. `provider_cost_analysis`
  3. `service_cost_analysis`
- Implemented four data quality tests.
- Generated dbt documentation.

### Provider Cost Analysis

| Provider | Records | Billed Cost (USD) | Effective Cost (USD) |
|---|---:|---:|---:|
| AWS | 9,441 | 112.1662 | 55.0000 |
| Microsoft | 491 | 34.0750 | 41.3619 |
| Oracle | 68 | 5.1889 | 5.0000 |

### dbt Build Verification
- Models: 3
- Data quality tests: 4/4 passed
- Total operations: 7/7 passed
- Errors: 0
- Warnings: 0

## Project Structure

```text
FinOpsFlow-Internship/
├── dataset/
├── src/
├── finopsflow_dbt/
│   └── models/
│       └── finopsflow/
│           ├── stg_cloud_billing.sql
│           ├── provider_cost_analysis.sql
│           ├── service_cost_analysis.sql
│           └── schema.yml
├── REPORT.md
├── README.md
├── app.py
└── finopsflow.duckdb
```

## Future Work – Weeks 3 and 4
- Daily Active Users (DAU) integration.
- Cloud cost per active user calculation.
- Cost trend analysis.
- Cost anomaly detection.
- Dashboard development.
- Final project report and presentation.

## Project Status
Week 1 and Week 2 technical work completed. Week 3 and Week 4 activities are pending.