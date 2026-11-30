import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text

# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")

CSV_PATH = PROJECT_ROOT / "data" / "processed" / "world_bank_data.csv"
VIEW_SQL_PATH = PROJECT_ROOT / "sql" / "create_economic_view.sql"
DASHBOARD_CSV_PATH = (
    PROJECT_ROOT / "data" / "processed" / "economic_dashboard.csv"
)

# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

def get_engine():

    connection_url = URL.create(
        drivername="postgresql+psycopg",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME"),
    )

    return create_engine(connection_url)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

def load_data():

    engine = get_engine()

    print("Reading processed data...")

    df = pd.read_csv(CSV_PATH)

    print(f"Found {len(df)} records.")

    # Step 1: Drop the analytical view before replacing its table
    print("Removing existing analytical view...")

    with engine.begin() as connection:
        connection.execute(
            text("DROP VIEW IF EXISTS vw_economic_indicators")
        )

    # Step 2: Replace the PostgreSQL table
    print("Loading data into PostgreSQL...")

    df.to_sql(
        name="world_bank_indicators",
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=1000,
    )

    print("Data successfully loaded!")

    # Step 3: Recreate the analytical view
    print("Recreating analytical SQL view...")

    view_sql = VIEW_SQL_PATH.read_text(encoding="utf-8")

    with engine.begin() as connection:
        connection.exec_driver_sql(view_sql)

    print("Analytical view successfully created!")

    # Step 4: Verify the database records
    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT COUNT(*) FROM world_bank_indicators")
        )

        count = result.scalar()

    print(f"Records in PostgreSQL: {count}")

    # Step 5: Export the analytical view for Tableau
    print("Exporting analytical dataset...")

    dashboard_df = pd.read_sql_query(
        "SELECT * FROM vw_economic_indicators ORDER BY country, year",
        con=engine,
    )

    dashboard_df.to_csv(DASHBOARD_CSV_PATH, index=False)

    print(f"Dashboard records: {len(dashboard_df)}")
    print(f"Dashboard CSV saved at: {DASHBOARD_CSV_PATH}")

    print("\nLoading process completed!")


if __name__ == "__main__":
    load_data()
