# Adult Census Income Analysis

An exploratory data analysis and data preprocessing project based on the Adult Census Income dataset.

## Overview

This project explores demographic and employment-related data to identify patterns and better understand the characteristics of individuals in the dataset.

The project currently focuses on:
- Exploring numerical and categorical attributes.
- Identifying missing values.
- Analyzing native-country distributions.
- Preprocessing missing and infrequent categorical values.
- Exporting a cleaned dataset for further analysis.

## Technologies

- Python
- Pandas
- Matplotlib
- Git & GitHub

## Project Structure

```text
adult-census-income-analysis/
│
├── data/                 # Raw dataset (not tracked by Git)
├── dist/                 # Processed dataset (not tracked by Git)
│
├── src/
│   ├── explore.py        # Exploratory data analysis
│   └── preprocess.py     # Data cleaning and preprocessing
│
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Mahyar-Mz/adult-census-income-analysis.git
cd adult-census-income-analysis
```

### 2. Install dependencies

```bash
pip install pandas matplotlib
```

### 3. Add the dataset

Place the `adult.csv` dataset inside the `data/` directory.

### 4. Run exploratory data analysis

```bash
python src/explore.py
```

### 5. Run data preprocessing

```bash
python src/preprocess.py
```

The processed dataset will be saved to:

```text
dist/adult_preprocessed.csv
```

## Dataset

The project uses the Adult Census Income dataset provided as part of university coursework.

The dataset contains demographic and employment-related attributes.

The raw and processed CSV files are excluded from this repository.

## Project Status

Currently under development.

Future improvements may include:
- More comprehensive statistical analysis.
- Advanced data visualizations.
- Interactive dashboards.
- Automated data quality tests.

## Author

**Mahyar Mazloomzade**

Computer Engineering Student  
Shiraz University

[GitHub Profile](https://github.com/Mahyar-Mz)