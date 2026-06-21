# Mutual Fund Analytics Project – Day 1 Data Ingestion

## Project Overview

This project focuses on collecting, validating, and analyzing mutual fund data from multiple sources. Day 1 covers project setup, data ingestion, NAV data collection, fund master exploration, and AMFI code validation.

---

## Project Structure

```text
MutualFundAnalytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
├── sql/
├── dashboard/
├── reports/
│
├── data_ingestion.py
├── live_nav_fetch.py
├── requirements.txt
└── README.md
```

---

## Objectives

* Create project folder structure
* Initialize Git repository
* Install required dependencies
* Load and inspect all CSV datasets
* Fetch live NAV data from MFAPI
* Fetch NAV data for selected mutual fund schemes
* Explore fund master dataset
* Validate AMFI scheme codes
* Generate data quality reports

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Plotly
* SQLAlchemy
* Requests
* SciPy
* Jupyter Notebook
* Git
* GitHub

---

## Installation

### Clone the Repository

```bash
git clone <repository-url>
cd MutualFundAnalytics
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Scripts

### data_ingestion.py

This script performs:

* Loading all CSV datasets from `data/raw`
* Displaying dataset shape
* Displaying column data types
* Displaying first five records
* Identifying missing values
* Identifying duplicate records
* Generating data quality summaries

Run:

```bash
python data_ingestion.py
```

### live_nav_fetch.py

This script fetches historical NAV data from MFAPI and saves it as CSV files.

Funds Covered:

* HDFC Top 100 Direct (125497)
* SBI Bluechip (119551)
* ICICI Bluechip (120503)
* Nippon Large Cap (118632)
* Axis Bluechip (119092)
* Kotak Bluechip (120841)

Run:

```bash
python live_nav_fetch.py
```

---

## Reports Generated

### Data Quality Summary

Location:

```text
reports/day1_data_quality_summary.txt
```

Contains:

* Dataset statistics
* Missing values analysis
* Duplicate records analysis
* Data anomalies
* Recommendations

### AMFI Validation Report

Location:

```text
reports/amfi_validation_report.txt
```

Contains:

* Scheme code validation
* Missing AMFI codes
* Duplicate codes
* Validation summary

---

## Git Commands

```bash
git init
git add .
git commit -m "Day 1: Data ingestion complete"
git branch -M main
git remote add origin <repository-url>
git push -u origin main
```

---

## Deliverables

* ✓ Project folder structure created
* ✓ Git repository initialized
* ✓ requirements.txt created
* ✓ data_ingestion.py implemented
* ✓ live_nav_fetch.py implemented
* ✓ CSV datasets loaded and inspected
* ✓ Live NAV data fetched from MFAPI
* ✓ NAV data collected for key mutual fund schemes
* ✓ Fund master exploration completed
* ✓ AMFI code validation completed
* ✓ Data quality summary generated
* ✓ GitHub repository updated with Day 1 commit

---

Akarsh Dubey
