
# Healthcare Data Integration Platform

An end-to-end batch Data Engineering project that processes healthcare datasets using Python, PySpark, MySQL, and a Bronze-Silver-Gold data lake architecture.

## Project Overview

This project demonstrates how raw healthcare data can be ingested, cleaned, validated, transformed, and converted into analytics-ready datasets.

The project uses synthetic healthcare data for demonstration and learning purposes.

## Technologies Used

- Python
- Pandas
- PySpark
- MySQL
- SQL
- Power BI
- Git and GitHub

## Architecture

Raw CSV Datasets
       |
       v
Data Cleaning and Validation
       |
       v
Bronze Layer
       |
       v
Silver Layer
       |
       v
Gold Layer
       |
       v
PySpark Transformations
       |
       v
Analytics-ready CSV Files
       |
       v
MySQL and Power BI

## Dataset Details

| Dataset | Records |
|---|---:|
| Patients | 1,000 |
| Appointments | 2,000 |
| Laboratory | 1,500 |
| Billing | 2,000 |
| Total | 6,500 |

## Key Features

- Automated data cleaning and validation.
- Bronze, Silver, and Gold data lake architecture.
- PySpark-based data transformations.
- MySQL database integration.
- SQL analytical queries.
- Automated ETL pipeline execution.
- Gold layer data quality validation.
- Power BI healthcare analytics dashboard.

## Pipeline Execution

Activate the Python virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run the complete pipeline:

```powershell
python python/run_pipeline.py
```

## Data Quality Results

- No missing values in validated Gold datasets.
- No duplicate rows in validated Gold datasets.
- Appointment totals reconciled: 2,000.
- Billing totals reconciled: 10,469,097.

## Project Status

Completed local data engineering pipeline with Python, PySpark, and MySQL.

Azure cloud deployment is not included in this version.

## Disclaimer

All healthcare records are synthetic and generated for educational purposes. No real patient information is used.
