
import json
import pandas as pd
from pathlib import Path

# Import indicator definitions from extraction module
from src.extract import INDICATORS

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_FILE = PROJECT_ROOT / "data" / "raw" / "world_bank_raw.json"
PROCESSED_FOLDER = PROJECT_ROOT / "data" / "processed"


def load_raw_data():

    with open(RAW_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def transform_data(raw_data):

    records = []

    for indicator_code, observations in raw_data["data"].items():

        indicator_name = INDICATORS[indicator_code]

        for item in observations:

            country_code = item.get("countryiso3code")
            country_name = item.get("country", {}).get("value")
            year = item.get("date")
            value = item.get("value")

            # Skip observations with invalid identifiers
            if not country_code or not year:
                continue

            records.append({
                "country_code": country_code,
                "country": country_name,
                "indicator_code": indicator_code,
                "indicator_name": indicator_name,
                "year": int(year),
                "value": value
            })

    df = pd.DataFrame(records)

    # Ensure correct data types
    df["year"] = df["year"].astype("int64")
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    # Remove duplicate observations
    df = df.drop_duplicates(
        subset=["country_code", "indicator_code", "year"]
    )

    # Sort data
    df = df.sort_values(
        by=["country_code", "indicator_code", "year"]
    )

    return df


def main():

    print("Loading raw data...")

    raw_data = load_raw_data()

    print("Transforming data...")

    df = transform_data(raw_data)

    # Create output folder
    PROCESSED_FOLDER.mkdir(parents=True, exist_ok=True)

    # Save processed dataset
    output_file = PROCESSED_FOLDER / "world_bank_data.csv"

    df.to_csv(output_file, index=False)

    print("\nTransformation completed!")

    print(f"Total observations: {len(df)}")
    print(f"Countries: {df['country_code'].nunique()}")
    print(f"Indicators: {df['indicator_code'].nunique()}")
    print(f"Years: {df['year'].min()} - {df['year'].max()}")
    print(f"Missing values: {df['value'].isna().sum()}")

    print(f"\nFile saved at: {output_file}")

    print("\nPreview:")
    print(df.head(10).to_string(index=False))


if __name__ == "__main__":
    main()
