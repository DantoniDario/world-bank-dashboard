
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text

# Load database credentials from .env
load_dotenv()

# Define the database connection
connection_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME"),
)

engine = create_engine(connection_url)

# Locate the transformed CSV
project_root = Path(__file__).resolve().parent.parent
csv_path = project_root / "data" / "processed" / "world_bank_data.csv"


def load_data():
    print("Reading processed data...")

    df = pd.read_csv(csv_path)

    print(f"Found {len(df)} records.")

    print("Loading data into PostgreSQL...")

    df.to_sql(
        name="world_bank_indicators",
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=1000,
    )

    print("Data successfully loaded!")

    # Verify the number of records in PostgreSQL
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT COUNT(*) FROM world_bank_indicators")
        )
        count = result.scalar()

    print(f"Records in PostgreSQL: {count}")


if __name__ == "__main__":
    load_data()
