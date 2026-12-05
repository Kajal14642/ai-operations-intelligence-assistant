# AI Operations Intelligence Assistant

A beginner-friendly, local-first project for analysing fictional business operations data.

## Version 1 goal
Load employee-month operational data from a predefined CSV file, validate it, calculate basic KPIs, and produce clear reports.

## Project structure
- `data/raw/` — original input files (keep unchanged)
- `data/processed/` — validated/cleaned output files
- `database/` — local SQLite database (created during development)
- `src/` — application source code
- `reports/` — generated reports
- `tests/` — automated tests
- `requirements.txt` — Python dependencies

## Data grain
One row represents one employee for one month.
The combination of `employee_id` + `month` should be unique.

## Data fields
- `employee_id`: employee identifier (text)
- `employee_name`: employee name (text)
- `region`: business region (text)
- `month`: reporting month in YYYY-MM format
- `revenue_lakh`: revenue in INR lakh (number, zero or greater)
- `target_lakh`: target in INR lakh (number, zero or greater)
- `onboarding_count`: number of onboardings (whole number, zero or greater)

## Safety
This starter project uses synthetic sample data only. Do not place employer, customer, or other confidential information in this project.
## Features

- Load operational data from a CSV file.
- Validate required fields and identify missing values.
- Detect duplicate employee-month records.
- Identify invalid revenue, target and onboarding values.
- Separate clean records from exception records.
- Store records in a local SQLite database.
- Calculate revenue, target achievement and onboarding KPIs.
- Display business performance through a Streamlit dashboard.
- Filter dashboard data by month.
- Export clean records, exception reports and KPI summaries to Excel.

## Installation

1. Install Python.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.
4. Install dependencies:

```bash
pip install -r requirements.txt
```
## Running the Application

### 1. Process the sample data

Run this command from the project root:

```bash
python -m src.app
```

### 2. Launch the dashboard

```bash
python -m streamlit run src/dashboard.py
```

Open the local URL displayed in the terminal, usually:

http://localhost:8501

## Running Tests

Run the automated test suite:

```bash
python -m pytest -v
```

## Technology Stack

- Python
- Pandas
- SQLite
- Streamlit
- Plotly
- Pytest
- Excel export using Pandas and OpenPyXL

## Current Project Status

Version 1 includes data loading, validation, exception handling, KPI calculations, SQLite storage, an interactive dashboard and Excel report generation.
