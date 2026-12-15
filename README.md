# FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

## Project Overview
FinOpsFlow is a cloud cost analytics project that analyses cloud billing data to understand provider-wise expenses, service costs, and monthly effective costs.

## Project Objectives
- Load and explore cloud billing datasets.
- Analyse cloud spending across providers and services.
- Validate billing data.
- Convert CSV data into Parquet format.
- Store and query billing data using DuckDB.
- Generate useful insights from cloud billing records.

## Dataset
- Total Records: 10,000
- Total Columns: 44
- Format: CSV and Parquet
- Dataset Location: `dataset/`

## Technologies Used
- Python
- Pandas
- PyArrow
- Parquet
- DuckDB
- SQL
- Git and GitHub

## Project Structure
```text
FinOpsFlow-Internship/
├── dataset/
│   ├── cloud_billing_data.csv
│   └── cloud_billing_data.parquet
├── src/
│   ├── data_summary.py
│   ├── load_data.py
│   ├── cost_analysis.py
│   ├── data_validation.py
│   ├── convert_parquet.py
│   ├── duckdb_setup.py
│   └── duckdb_queries.py
├── app.py
├── README.md
└── finopsflow.duckdb
```

## Week 1 Progress
1. Dataset loading and exploration.
2. Initial cloud cost summary.
3. Provider-wise and service-wise cost analysis.
4. Data validation.
5. CSV to Parquet conversion.
6. DuckDB database setup.
7. SQL query testing.

## Future Work
- FOCUS billing data standardization.
- AWS and Azure billing column mapping.
- EffectiveCost normalization.
- Cloud cost aggregation and analysis.
- Unit economics and dashboard development.
- Cost anomaly detection.

## Project Status
Week 1 development completed. Further implementation will continue in Week 2.