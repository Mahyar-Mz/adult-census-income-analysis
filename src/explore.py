
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "adult.csv"
FIGURES_DIR = ROOT / "outputs" / "figures"


def load_dataset():
    """Load the Adult Census Income dataset."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH, skipinitialspace=True)

    required_columns = ["workclass", "native-country"]
    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    return df


def analyze_numeric_columns(df):
    """Display numerical attributes."""
    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    print("\n1) Numerical attributes:")
    print(numeric_cols)


def analyze_unique_values(df):
    """Display the number of unique values in each attribute."""
    print("\n2) Unique values per attribute:")
    print(df.nunique())


def analyze_workclass(df):
    """Display unique workclass values."""
    print("\n3) Unique values of workclass:")
    print(df["workclass"].unique())


def analyze_missing_values(df):
    """Display missing value counts and percentages."""
    df_na = df.replace("?", pd.NA)

    missing_count = df_na.isna().sum()
    missing_count = missing_count[missing_count > 0]

    missing_percentage = (
        df_na.isna().mean() * 100
    ).loc[missing_count.index]

    missing_summary = pd.DataFrame({
        "Missing Count": missing_count,
        "Missing Percentage": missing_percentage.round(2)
    })

    print("\n4) Missing values:")
    if missing_summary.empty:
        print("No missing values found.")
    else:
        print(missing_summary)


def analyze_us_population(df):
    """Calculate the percentage of individuals from the United States."""
    us_percentage = (
        (df["native-country"] == "United-States").mean() * 100
    )

    print(
        f"\n5) Percentage natively from the US: "
        f"{us_percentage:.2f}%"
    )


def plot_native_countries(df):
    """Plot individuals by native country, excluding the United States."""
    counts = (
        df.loc[
            df["native-country"] != "United-States",
            "native-country"
        ]
        .replace("?", pd.NA)
        .dropna()
        .value_counts()
        .sort_values(ascending=False)
    )

    if counts.empty:
        print("\n6) No country data available for plotting.")
        return

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(14, 7))

    counts.plot(
        kind="bar",
        color="steelblue",
        edgecolor="black",
        linewidth=0.5
    )

    plt.title(
        "Number of Individuals by Native Country",
        fontsize=14,
        fontweight="bold"
    )
    plt.xlabel("Native Country", fontsize=11)
    plt.ylabel("Number of Individuals", fontsize=11)
    plt.xticks(rotation=45, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()

    output_path = FIGURES_DIR / "native_country_distribution.png"
    plt.savefig(output_path, dpi=300, bbox_inches="tight")

    print(f"\n6) Chart saved to: {output_path}")

    plt.show()
    plt.close()


def main():
    """Run all exploratory data analysis steps."""
    print("=" * 55)
    print("ADULT CENSUS INCOME - EXPLORATORY DATA ANALYSIS")
    print("=" * 55)

    df = load_dataset()

    print(f"\nDataset shape: {df.shape[0]} rows, {df.shape[1]} columns")

    analyze_numeric_columns(df)
    analyze_unique_values(df)
    analyze_workclass(df)
    analyze_missing_values(df)
    analyze_us_population(df)
    plot_native_countries(df)

    print("\nExploratory data analysis completed successfully.")


if __name__ == "__main__":
    main()
