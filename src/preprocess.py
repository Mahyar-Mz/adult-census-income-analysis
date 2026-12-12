
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "adult.csv"
OUTPUT_PATH = ROOT / "dist" / "adult_preprocessed.csv"

RARE_COUNTRY_THRESHOLD = 40


def load_dataset():
    """Load the raw dataset and validate required columns."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH, skipinitialspace=True)

    required_columns = ["native-country"]
    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    return df


def handle_missing_values(df):
    """Replace '?' with missing values and fill categorical columns with mode."""
    df = df.replace("?", pd.NA)

    missing_before = df.isna().sum().sum()

    print("\nMissing values before preprocessing:")
    print(df.isna().sum()[df.isna().sum() > 0])

    categorical_columns = df.select_dtypes(
        exclude="number"
    ).columns

    print("\nFilling missing categorical values:")

    for col in categorical_columns:
        missing_count = df[col].isna().sum()

        if missing_count > 0:
            mode_values = df[col].mode()

            if mode_values.empty:
                print(f"{col}: skipped (no available mode)")
                continue

            mode_value = mode_values[0]
            df[col] = df[col].fillna(mode_value)

            print(
                f"{col}: filled {missing_count} values "
                f"with mode '{mode_value}'"
            )

    missing_after = df.isna().sum().sum()

    print(f"\nTotal missing values before: {missing_before}")
    print(f"Total missing values after: {missing_after}")

    return df


def group_rare_countries(df):
    """Group countries with fewer than 40 records into 'Others'."""
    country_counts = df["native-country"].value_counts()

    rare_countries = country_counts[
        country_counts < RARE_COUNTRY_THRESHOLD
    ].index

    rare_count = len(rare_countries)
    affected_rows = df["native-country"].isin(rare_countries).sum()

    df["native-country"] = df["native-country"].replace(
        list(rare_countries),
        "Others"
    )

    print("\nRare country grouping:")
    print(f"Rare countries merged: {rare_count}")
    print(f"Rows affected: {affected_rows}")
    print(
        "Unique countries after grouping:",
        df["native-country"].nunique()
    )

    return df


def save_dataset(df):
    """Save the preprocessed dataset."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(OUTPUT_PATH, index=False)

    print(f"\nProcessed dataset saved to: {OUTPUT_PATH}")


def main():
    """Run the complete preprocessing pipeline."""
    print("=" * 55)
    print("ADULT CENSUS INCOME - DATA PREPROCESSING")
    print("=" * 55)

    df = load_dataset()

    print(f"\nOriginal dataset shape: {df.shape}")

    df = handle_missing_values(df)
    df = group_rare_countries(df)

    save_dataset(df)

    print("\nPreprocessing completed successfully.")


if __name__ == "__main__":
    main()
