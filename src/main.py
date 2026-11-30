from src.extract import main as extract_data
from src.transform import main as transform_data
from src.load import load_data


def main():

    print("\n" + "=" * 50)
    print("WORLD BANK DATA PIPELINE")
    print("=" * 50)

    # STEP 1: Extract
    print("\n[1/3] EXTRACTING DATA")
    extract_data()

    # STEP 2: Transform
    print("\n[2/3] TRANSFORMING DATA")
    transform_data()

    # STEP 3: Load and export
    print("\n[3/3] LOADING DATA")
    load_data()

    print("\n" + "=" * 50)
    print("PIPELINE COMPLETED SUCCESSFULLY!")
    print("=" * 50)


if __name__ == "__main__":
    main()
