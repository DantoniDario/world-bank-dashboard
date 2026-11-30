import pandas as pd

from src.transform import transform_data


def test_transform_data():

    raw_data = {
        "data": {
            "NY.GDP.MKTP.CD": [
                {
                    "countryiso3code": "CHE",
                    "country": {"value": "Switzerland"},
                    "date": "2020",
                    "value": 752000000000
                },
                {
                    "countryiso3code": "USA",
                    "country": {"value": "United States"},
                    "date": "2020",
                    "value": 21000000000000
                },
                {
                    "countryiso3code": "CHE",
                    "country": {"value": "Switzerland"},
                    "date": "2020",
                    "value": 752000000000
                },
                {
                    "countryiso3code": "",
                    "country": {"value": "Invalid country"},
                    "date": "2020",
                    "value": 100
                }
            ]
        }
    }

    df = transform_data(raw_data)

    assert len(df) == 2
    assert set(df["country_code"]) == {"CHE", "USA"}
    assert pd.api.types.is_integer_dtype(df["year"])
    assert pd.api.types.is_numeric_dtype(df["value"])

    swiss_gdp = df.loc[
        df["country_code"] == "CHE", "value"
    ].iloc[0]

    assert swiss_gdp == 752000000000


def test_missing_values_are_preserved():

    raw_data = {
        "data": {
            "NY.GDP.MKTP.CD": [
                {
                    "countryiso3code": "CHE",
                    "country": {"value": "Switzerland"},
                    "date": "2020",
                    "value": None
                }
            ]
        }
    }

    df = transform_data(raw_data)

    assert len(df) == 1
    assert pd.isna(df.iloc[0]["value"])


def test_multiple_indicators():

    raw_data = {
        "data": {
            "NY.GDP.MKTP.CD": [
                {
                    "countryiso3code": "CHE",
                    "country": {"value": "Switzerland"},
                    "date": "2020",
                    "value": 752000000000
                }
            ],
            "SP.POP.TOTL": [
                {
                    "countryiso3code": "CHE",
                    "country": {"value": "Switzerland"},
                    "date": "2020",
                    "value": 8630000
                }
            ]
        }
    }

    df = transform_data(raw_data)

    assert len(df) == 2
    assert df["indicator_code"].nunique() == 2
