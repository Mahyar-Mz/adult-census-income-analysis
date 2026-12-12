
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "dist" / "adult_preprocessed.csv"
FIGURES_DIR = ROOT / "outputs" / "figures"


def load_dataset():
    """Load the preprocessed dataset."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            "Preprocessed dataset not found. Run preprocess.py first."
        )

    df = pd.read_csv(DATA_PATH, skipinitialspace=True)

    required_columns = [
        "age",
        "education",
        "education-num",
        "hours-per-week",
        "income",
    ]

    missing = [col for col in required_columns if col not in df.columns]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df["income"] = df["income"].astype(str).str.strip()

    return df


def setup_style():
    """Configure a clean and consistent visualization style."""
    sns.set_theme(
        style="whitegrid",
        context="notebook",
        font_scale=1.0
    )

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)


def save_chart(filename):
    """Save the current chart."""
    output_path = FIGURES_DIR / filename

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Saved: {output_path.name}")


def plot_income_distribution(df):
    """Visualize the distribution of income categories."""
    plt.figure(figsize=(8, 5))

    sns.countplot(
        data=df,
        x="income",
        hue="income",
        palette="Blues",
        legend=False
    )

    plt.title("Income Distribution", fontsize=15, fontweight="bold")
    plt.xlabel("Income Category")
    plt.ylabel("Number of Individuals")

    save_chart("income_distribution.png")


def plot_age_distribution(df):
    """Visualize age distribution by income category."""
    plt.figure(figsize=(10, 5))

    sns.histplot(
        data=df,
        x="age",
        hue="income",
        bins=30,
        multiple="layer",
        palette="Blues",
        alpha=0.6
    )

    plt.title("Age Distribution by Income", fontsize=15, fontweight="bold")
    plt.xlabel("Age")
    plt.ylabel("Number of Individuals")

    save_chart("age_distribution.png")


def plot_working_hours(df):
    """Compare weekly working hours across income categories."""
    plt.figure(figsize=(8, 5))

    sns.boxplot(
        data=df,
        x="income",
        y="hours-per-week",
        hue="income",
        palette="Blues",
        legend=False
    )

    plt.title("Weekly Working Hours by Income", fontsize=15, fontweight="bold")
    plt.xlabel("Income Category")
    plt.ylabel("Hours per Week")

    save_chart("working_hours_by_income.png")


def plot_education_income(df):
    """Show the percentage of high-income individuals by education."""
    education_order = (
        df[["education", "education-num"]]
        .drop_duplicates()
        .sort_values("education-num")["education"]
        .tolist()
    )

    education_data = (
        df.assign(high_income=df["income"].eq(">50K"))
        .groupby("education", observed=True)["high_income"]
        .mean()
        .mul(100)
        .reindex(education_order)
        .reset_index(name="high_income_percentage")
    )

    plt.figure(figsize=(12, 6))

    sns.barplot(
        data=education_data,
        x="education",
        y="high_income_percentage",
        color="#7DA9D8"
    )

    plt.title(
        "High-Income Percentage by Education Level",
        fontsize=15,
        fontweight="bold"
    )
    plt.xlabel("Education Level")
    plt.ylabel("Individuals Earning >50K (%)")
    plt.xticks(rotation=40, ha="right")

    save_chart("education_income.png")


def plot_correlation_matrix(df):
    """Visualize correlations between numerical attributes."""
    numeric_df = df.select_dtypes(include="number")
    correlation = numeric_df.corr()

    plt.figure(figsize=(10, 7))

    sns.heatmap(
        correlation,
        annot=True,
        fmt=".2f",
        cmap="Blues",
        linewidths=0.5,
        square=True
    )

    plt.title("Correlation Matrix", fontsize=15, fontweight="bold")

    save_chart("correlation_matrix.png")


def main():
    """Generate all project visualizations."""
    print("=" * 55)
    print("ADULT CENSUS INCOME - DATA VISUALIZATION")
    print("=" * 55)

    df = load_dataset()
    setup_style()

    print(f"\nDataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    print("\nGenerating visualizations...")

    plot_income_distribution(df)
    plot_age_distribution(df)
    plot_working_hours(df)
    plot_education_income(df)
    plot_correlation_matrix(df)

    print("\nAll visualizations generated successfully!")


if __name__ == "__main__":
    main()
