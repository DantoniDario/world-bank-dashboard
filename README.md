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

## Setup and Installation

### Prerequisites

Before running the project, make sure you have installed:

- **Python 3.12** or compatible version