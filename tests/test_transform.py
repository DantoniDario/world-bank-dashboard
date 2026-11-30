
from src.transform import load_raw_data, transform_data


def test_transformation():

    raw_data = load_raw_data()
    df = transform_data(raw_data)

    # Check that data exists
    assert not df.empty

    # Check expected countries
    assert df["country_code"].nunique() == 5

    # Check expected indicators
    assert df["indicator_code"].nunique() == 6

    # Check unique observations
    assert not df.duplicated(
        subset=["country_code", "indicator_code", "year"]
    ).any()

    # Check data types
    assert df["year"].dtype == "int64"

    print("All transformation tests passed!")


if __name__ == "__main__":
    test_transformation()
