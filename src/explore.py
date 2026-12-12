from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Find the main project folder (the one that contains "data" and "src")
ROOT = Path(__file__).resolve().parent.parent

# Load the dataset
# skipinitialspace=True removes extra spaces after commas
df = pd.read_csv(ROOT / "data" / "adult.csv", skipinitialspace=True)

# Step 1: Find the numerical columns (columns with numbers)
numeric_cols = df.select_dtypes(include="number").columns.tolist()
print("1) Numerical attributes:", numeric_cols)

# Step 2: Count how many different values each column has
print("\n2) Unique values per attribute:")
print(df.nunique())

# Step 3: Show all the different values in the "workclass" column
print("\n3) Unique values of workclass:")
print(df["workclass"].unique())

# Step 4: Find missing values
# In this dataset, missing values are written as "?"
# We change "?" to real missing values (NaN) so pandas can count them
df_na = df.replace("?", pd.NA)
missing = df_na.isna().sum()       # count missing values in each column
missing = missing[missing > 0]     # keep only columns that have missing values
print("\n4) Attributes with missing values (count):")
print(missing)

# Step 5: Percentage of people born in the United States
# (df["native-country"] == "United-States") gives True/False for each person
# .mean() of True/False gives the fraction of True, then we multiply by 100
us_pct = (df["native-country"] == "United-States").mean() * 100
print(f"\n5) Percentage natively from the US: {us_pct:.2f}%")

# Step 6: Bar plot of native countries (without the United States)
# Remove US rows, then count how many people come from each country
# value_counts() already sorts from biggest to smallest
counts = (
    df.loc[df["native-country"] != "United-States", "native-country"]
    .value_counts()
)
# "?" means missing, not a real country, so we remove it from the plot
counts = counts.drop("?", errors="ignore")

# Draw the plot
plt.figure(figsize=(12, 6))
counts.plot(kind="bar")
plt.title("Number of Individuals by Native Country (excluding United-States)")
plt.xlabel("Native country")
plt.ylabel("Number of individuals")
plt.xticks(rotation=90)   # turn country names so they don't overlap
plt.tight_layout()        # make everything fit in the window
plt.show()                # open the plot window