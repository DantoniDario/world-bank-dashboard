# World Bank Economic Dashboard

## Project Overview

An end-to-end data engineering and analytics project using World Bank economic indicators to compare the economic performance of Switzerland, France, Germany, Italy and the United States.

The project retrieves data from the World Bank API, processes it using Python, stores it in PostgreSQL and prepares an analytical dataset for visualization in Tableau Public.

## Technologies

- Python 3.12
- World Bank API
- Pandas
- PostgreSQL 16
- SQLAlchemy
- Docker
- Git / GitHub
- Tableau Public

## Data

Five countries:
- Switzerland (CHE)
- France (FRA)
- Germany (DEU)
- Italy (ITA)
- United States (USA)

Six economic indicators:
- GDP
- GDP per capita
- GDP growth
- Inflation
- Unemployment
- Population

Historical coverage: 2000–2025.

## Project Structure

```text
data_engineer_project/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
├── sql/
│   └── create_economic_view.sql
├── tests/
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

```bash
cp .env.example .env
```

Update `.env` with your local database credentials.

### 5. Start PostgreSQL

Make sure Docker Desktop is running.

```bash
docker compose up -d
```

### 6. Run the data pipeline

Extract data from the World Bank API:

```bash
python -m src.extract
```

Transform the raw data:

```bash
python -m src.transform
```

Load the processed data into PostgreSQL:

```bash
python -m src.load
```

### 7. Create the analytical SQL view

```bash
docker exec -i world_bank_postgres psql -U data_user -d world_bank_db < sql/create_economic_view.sql
```

### 8. Run tests

```bash
python -m pytest tests/ -v
```

## Analytical Dataset

The SQL view `vw_economic_indicators` transforms the indicator-based dataset into a country-year structure.

It provides one row per country and year, with economic indicators represented as separate columns.

## Visualization

Tableau Public is used to create interactive visualizations comparing economic indicators across the five countries.
