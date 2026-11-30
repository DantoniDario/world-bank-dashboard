import json
from datetime import datetime, timezone
from pathlib import Path

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

import requests

# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

BASE_URL = "https://api.worldbank.org/v2"

START_YEAR = 2000
END_YEAR = 2025

INDICATORS = {
    "NY.GDP.MKTP.CD": "GDP",
    "NY.GDP.PCAP.CD": "GDP per capita",
    "NY.GDP.MKTP.KD.ZG": "GDP growth",
    "FP.CPI.TOTL.ZG": "Inflation",
    "SL.UEM.TOTL.ZS": "Unemployment",
    "SP.POP.TOTL": "Population",
}

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_FOLDER = PROJECT_ROOT / "data" / "raw"

# Reuse one HTTP session for all API requests
session = requests.Session()

retry_strategy = Retry(
    total=3,
    connect=3,
    read=3,
    status=3,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"],
)

adapter = HTTPAdapter(max_retries=retry_strategy)

session.mount("https://", adapter)
session.mount("http://", adapter)


# --------------------------------------------------
# GENERIC API PAGINATION
# --------------------------------------------------

def fetch_all_pages(url, params):
    """Retrieve all pages returned by a World Bank API endpoint."""

    params = params.copy()
    params["format"] = "json"
    params["per_page"] = 1000
    params["page"] = 1

    response = session.get(url, params=params, timeout=(15, 120))
    response.raise_for_status()

    result = response.json()

    if not result or len(result) < 2 or result[0] is None:
        return []

    metadata = result[0]
    observations = result[1] or []

    total_pages = metadata.get("pages", 1)

    print(f"Total API pages: {total_pages}")

    for page in range(2, total_pages + 1):

        params["page"] = page

        response = session.get(url, params=params, timeout=(15, 120))
        response.raise_for_status()

        page_result = response.json()

        if len(page_result) > 1 and page_result[1]:
            observations.extend(page_result[1])

    return observations


# --------------------------------------------------
# GET ALL INDIVIDUAL ECONOMIES
# --------------------------------------------------

def get_country_codes():
    """Retrieve individual economies and exclude aggregate entities."""

    print("Retrieving World Bank economy list...")

    url = f"{BASE_URL}/country"

    economies = fetch_all_pages(url, {})

    country_codes = []

    for economy in economies:

        # Aggregates have region.id = "NA"
        if economy.get("region", {}).get("id") == "NA":
            continue

        iso3_code = economy.get("id")

        if iso3_code:
            country_codes.append(iso3_code)

    country_codes.sort()

    print(f"Found {len(country_codes)} individual economies.")

    return country_codes


# --------------------------------------------------
# EXTRACT INDICATOR DATA
# --------------------------------------------------


def extract_indicator(indicator_code, country_codes):

    print(f"\nExtracting indicator: {indicator_code}")

    # Split countries into batches of 20
    batch_size = 20

    observations = []

    batches = [
        country_codes[i:i + batch_size]
        for i in range(0, len(country_codes), batch_size)
    ]

    print(f"Total batches: {len(batches)}")

    for batch_number, batch in enumerate(batches, start=1):

        print(
            f"Processing batch {batch_number}/{len(batches)} "
            f"({len(batch)} economies)..."
        )

        url = (
            f"{BASE_URL}/country/"
            f"{';'.join(batch)}/indicator/"
            f"{indicator_code}"
        )

        params = {
            "date": f"{START_YEAR}:{END_YEAR}"
        }

        batch_observations = fetch_all_pages(url, params)

        observations.extend(batch_observations)

        print(
            f"Batch {batch_number} completed: "
            f"{len(batch_observations)} observations"
        )

    print(f"Total observations: {len(observations)}")

    return observations

# --------------------------------------------------
# MAIN EXTRACTION PROCESS
# --------------------------------------------------

def main():

    RAW_FOLDER.mkdir(parents=True, exist_ok=True)

    # Step 1: Retrieve all individual economies
    country_codes = get_country_codes()

    if not country_codes:
        raise RuntimeError("No individual economies were retrieved.")

    # Step 2: Extract all indicators
    raw_data = {}

    for code, name in INDICATORS.items():

        print(f"\nProcessing {name}...")

        observations = extract_indicator(code, country_codes)

        raw_data[code] = observations

    # Step 3: Save raw API observations
    output_file = RAW_FOLDER / "world_bank_raw.json"

    with open(output_file, "w", encoding="utf-8") as file:

        json.dump(
            {
                "extracted_at": datetime.now(timezone.utc).isoformat(),
                "countries": country_codes,
                "indicators": INDICATORS,
                "start_year": START_YEAR,
                "end_year": END_YEAR,
                "data": raw_data,
            },
            file,
            indent=4,
            ensure_ascii=False,
        )

    print("\nExtraction completed!")
    print(f"Economies: {len(country_codes)}")
    print(f"Indicators: {len(INDICATORS)}")
    print(f"File saved at: {output_file}")


if __name__ == "__main__":
    main()
