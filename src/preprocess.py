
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

    if df.empty:
        raise ValueError("The dataset is empty.")

    required_columns = ["native-country", "income"]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    print(f"Dataset loaded successfully: {df.shape[0]} rows, "
          f"{df.shape[1]} columns")

    return df



def handle_missing_values(df):
    """Replace missing values using mode for categorical and median for numerical columns."""
    df = df.copy()
    df = df.replace("?", pd.NA)

    # Detect numeric columns that were loaded as strings
    for col in df.columns:
        if df[col].dtype == "object":
            converted = pd.to_numeric(df[col], errors="coerce")

            if converted.notna().sum() > 0:
                non_missing = df[col].notna().sum()

                if converted.notna().sum() == non_missing:
                    df[col] = converted

    missing_before = df.isna().sum().sum()

    print("\nMissing values before preprocessing:")
    print(df.isna().sum()[df.isna().sum() > 0])

    categorical_columns = df.select_dtypes(
        include=["object", "category", "string"]
    ).columns

    numerical_columns = df.select_dtypes(
        include="number"
    ).columns

    print("\nFilling missing categorical values:")

    for col in categorical_columns:
        missing_count = df[col].isna().sum()

        if missing_count > 0:
            mode_values = df[col].mode()

            if mode_values.empty:
                raise ValueError(
                    f"Cannot fill '{col}': no available mode."
                )

            mode_value = mode_values[0]
            df[col] = df[col].fillna(mode_value)

            print(
                f"{col}: filled {missing_count} values "
                f"with mode '{mode_value}'"
            )

    print("\nFilling missing numerical values:")

    for col in numerical_columns:
        missing_count = df[col].isna().sum()

        if missing_count > 0:
            median_value = df[col].median()

            if pd.isna(median_value):
                raise ValueError(
                    f"Cannot fill '{col}': no available median."
                )

            df[col] = df[col].fillna(median_value)

            print(
                f"{col}: filled {missing_count} values "
                f"with median '{median_value}'"
            )

    missing_after = df.isna().sum().sum()

    print(f"\nTotal missing values before: {missing_before}")
    print(f"Total missing values after: {missing_after}")

    return df

def group_rare_countries(df):
    """Group countries with fewer than the configured threshold into 'Others'."""
    df = df.copy()

    if "native-country" not in df.columns:
        raise ValueError(
            "Required column 'native-country' not found."
        )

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
    print(f"Frequency threshold: {RARE_COUNTRY_THRESHOLD}")
    print(f"Rare countries merged: {rare_count}")
    print(f"Rows affected: {affected_rows}")
    print(
        "Unique countries after grouping:",
        df["native-country"].nunique()
    )

    return df



def save_dataset(df):
    """Validate and save the preprocessed dataset."""
    if df.empty:
        raise ValueError("Cannot save an empty dataset.")

    missing_count = df.isna().sum().sum()

    if missing_count > 0:
        raise ValueError(
            f"Cannot save dataset: {missing_count} missing values remain."
        )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(OUTPUT_PATH, index=False)

    print(f"\nProcessed dataset saved to: {OUTPUT_PATH}")
    print(f"Final dataset shape: {df.shape}")
    print(f"Remaining missing values: {missing_count}")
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
