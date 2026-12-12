from pathlib import Path
import pandas as pd

# Find the main project folder (the one that contains "data" and "src")
ROOT = Path(__file__).resolve().parent.parent

# Load the dataset
# skipinitialspace=True removes extra spaces after commas
df = pd.read_csv(ROOT / "data" / "adult.csv", skipinitialspace=True)

# In this dataset, missing values are written as "?"
# We change them to real missing values (NaN) so pandas can find them
df = df.replace("?", pd.NA)

# Fill missing values with the mode (the most common value)
# We only do this for text (categorical) columns
cat_cols = df.select_dtypes(exclude="number").columns
for col in cat_cols:
    if df[col].isna().any():                # does this column have missing values?
        mode_value = df[col].mode()[0]      # find the most common value
        df[col] = df[col].fillna(mode_value)  # fill the gaps with it
        print(f"{col}: filled with mode '{mode_value}'")

# Count how many times each country appears
country_counts = df["native-country"].value_counts()

# Find countries that appear fewer than 40 times
rare = country_counts[country_counts < 40].index

# Replace all those rare countries with one new value: "Others"
df["native-country"] = df["native-country"].replace(list(rare), "Others")

# Show how many different countries are left
print("\nUnique native-country values after merging:",
      df["native-country"].nunique())

# Save the cleaned data to dist/adult_preprocessed.csv
out_dir = ROOT / "dist"
out_dir.mkdir(exist_ok=True)   # create the "dist" folder if it doesn't exist
df.to_csv(out_dir / "adult_preprocessed.csv", index=False)
print("Saved to dist/adult_preprocessed.csv")
