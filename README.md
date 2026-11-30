# World Bank Economic Dashboard

## Project Overview

An end-to-end data engineering and analytics project using World Bank economic indicators to analyse and compare economic performance across 217 individual economies.

The project retrieves historical economic data from the World Bank API, processes and cleans it using Python, stores it in PostgreSQL, and generates an analytical dataset for visualization in Tableau Public.

The pipeline is automated, from API extraction to the final dashboard-ready CSV export.

## Technologies

- Python 3.12
- World Bank API
- Pandas
- Requests
- PostgreSQL 16
- SQLAlchemy
- Docker / Docker Compose
- Pytest
- Git / GitHub
- Tableau Public

## Data

**Geographical coverage**

217 individual economies retrieved dynamically from the World Bank API. Aggregate entities are excluded.

**Economic indicators**

Six indicators are collected:

- GDP
- GDP per capita
- GDP growth
- Inflation
- Unemployment
- Population

**Historical coverage:** 2000–2025.

**Data volume:** 33,852 observations before analytical aggregation (based on the current extraction).

## Project Structure

```text
data_engineer_project/
├── data/
│   ├── raw/
│   │   └── world_bank_raw.json
│   └── processed/
│       ├── world_bank_data.csv
│       └── economic_dashboard.csv
├── notebooks/
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
├── sql/
│   └── create_economic_view.sql
├── tests/
│   ├── test_extract.py
│   ├── test_transform.py
│   └── test_load.py
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/DantoniDario/world-bank-dashboard.git
cd world-bank-dashboard
```

### 2. Create a Python virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local environment file:

```bash
cp .env.example .env
```

Update `.env` with your local database credentials.

Example configuration:

```dotenv
DB_HOST=localhost
DB_PORT=5433
DB_NAME=world_bank_db
DB_USER=data_user
DB_PASSWORD=your_local_password
```

### 5. Start PostgreSQL

Make sure Docker Desktop is running.

```bash
docker compose up -d
```

### 6. Run the complete data pipeline

Execute the following command from the project root:

```bash
python -m src.main
```

The pipeline automatically performs the following steps:

1. **Extract:** Retrieves individual economies and six economic indicators from the World Bank API.
2. **Transform:** Cleans, validates, removes duplicate observations and structures the raw data.
3. **Load:** Loads the processed observations into PostgreSQL.
4. **Create analytical view:** Recreates the SQL view `vw_economic_indicators`.
5. **Export:** Generates the dashboard-ready CSV file for Tableau Public.

### 7. Run automated tests

Execute:

```bash
python -m pytest -v
```

The test suite covers:

- API pagination.
- Filtering of aggregate economies.
- Country batching.
- Data transformation and duplicate removal.
- Missing values and multiple indicators.
- Database loading and dashboard CSV export.

## Data Architecture

The project follows a simple extract, transform and load (ETL) architecture.

```text
World Bank API
      |
      v
Python Extraction
      |
      v
Raw JSON
      |
      v
Python Transformation
      |
      v
Processed CSV
      |
      v
PostgreSQL
      |
      v
Analytical SQL View
      |
      v
Dashboard CSV
      |
      v
Tableau Public
```

## PostgreSQL Database

The database contains two main analytical objects:

**1. `world_bank_indicators` — Table**

Stores the processed observations in indicator-based format, with one record per country, indicator and year.

Current volume: 33,852 records.

**2. `vw_economic_indicators` — SQL View**

Transforms the indicator-based dataset into a country-year structure.

It provides one row per country and year, with the six economic indicators represented as separate columns.

Current volume: 5,642 records.

## Analytical Dataset

The final dataset is exported to:

```text
data/processed/economic_dashboard.csv
```

It contains the analytical country-year structure and is designed for use in Tableau Public.

## Visualization

Tableau Public is used to create interactive visualizations and compare economic indicators across individual economies.

The dashboard-ready CSV is generated automatically by the Python pipeline, allowing the Tableau data source to be refreshed after subsequent extractions.