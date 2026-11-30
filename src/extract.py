
import requests
import json
from pathlib import Path
from datetime import datetime, timezone

# Project configuration
BASE_URL = "https://api.worldbank.org/v2"

COUNTRIES = ["CHE", "FRA", "DEU", "ITA", "USA"]

INDICATORS = {
    "NY.GDP.MKTP.CD": "GDP",
    "NY.GDP.PCAP.CD": "GDP per capita",
    "NY.GDP.MKTP.KD.ZG": "GDP growth",
    "FP.CPI.TOTL.ZG": "Inflation",
    "SL.UEM.TOTL.ZS": "Unemployment",
    "SP.POP.TOTL": "Population"
}

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_FOLDER = PROJECT_ROOT / "data" / "raw"


def extract_indicator(indicator_code):

    url = (
        f"{BASE_URL}/country/"
        f"{';'.join(COUNTRIES)}/indicator/"
        f"{indicator_code}"
    )

    params = {
        "format": "json",
        "per_page": 1000,
        "date": "2000:2025"
    }

    response = requests.get(
        url,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    result = response.json()

    if not result or len(result) < 2:
        return []

    metadata = result[0]
    observations = result[1] or []

    # Handle pagination
    total_pages = metadata.get("pages", 1)

    for page in range(2, total_pages + 1):

        params["page"] = page

        response = requests.get(
            url,
            params=params,
            timeout=60
        )

        response.raise_for_status()

        page_result = response.json()

        if len(page_result) > 1 and page_result[1]:
            observations.extend(page_result[1])

    return observations


def main():

    RAW_FOLDER.mkdir(parents=True, exist_ok=True)

    raw_data = {}

    for code, name in INDICATORS.items():

        print(f"Extracting {name}...")

        observations = extract_indicator(code)

        raw_data[code] = observations

        print(f"Retrieved {len(observations)} observations")

    # Save original API observations
    output_file = RAW_FOLDER / "world_bank_raw.json"

    with open(output_file, "w", encoding="utf-8") as file:

        json.dump(
            {
                "extracted_at": datetime.now(timezone.utc).isoformat(),
                "data": raw_data
            },
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nExtraction completed!")
    print(f"File saved at: {output_file}")


if __name__ == "__main__":
    main()
