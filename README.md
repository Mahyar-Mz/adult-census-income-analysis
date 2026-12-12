# Adult Census Income Analysis

\<p align="center">   \<strong>Exploratory Data Analysis · Data Preprocessing · Interactive Visualization\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.14-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.14-blue?logo=python\&logoColor=white)" alt="Python">   \<img src="[https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)" alt="Pandas">   \<img src="[https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?logo=plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?logo=plotly)" alt="Plotly">   \<img src="[https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit)" alt="Streamlit">   \<img src="[https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest](https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest)" alt="Pytest"> \</p>

## Overview

Adult Census Income Analysis is a Python-based data analysis project focused on exploring demographic and employment-related attributes and understanding their relationship with income categories.

The project follows a structured data analysis workflow, including exploratory data analysis, data cleaning, preprocessing, visualization, and interactive dashboard development.

It uses the Adult Census Income dataset provided for academic coursework.

## Features

- **Exploratory Data Analysis:** Examine dataset structure, numerical attributes, unique values, and missing data.
- **Data Preprocessing:** Handle missing values and group infrequent native-country categories.
- **Data Visualization:** Generate statistical charts using Matplotlib and Seaborn.
- **Interactive Dashboard:** Explore key statistics and data distributions through Streamlit and Plotly.
- **Automated Testing:** Validate important preprocessing functions using Pytest.

## Visualizations

The project generates the following visualizations:

### Income Distribution
![Income Distribution](outputs/figures/income_distribution.png)

### Age Distribution
![Age Distribution](outputs/figures/age_distribution.png)

### Working Hours by Income
![Working Hours by Income](outputs/figures/working_hours_by_income.png)

### Education and Income
![Education and Income](outputs/figures/education_income.png)

### Correlation Matrix
![Correlation Matrix](outputs/figures/correlation_matrix.png)

### Native Country Distribution
![Native Country Distribution](outputs/figures/native_country_distribution.png)


## Interactive Dashboard

The project includes an interactive dashboard built with Streamlit and Plotly.

Dashboard features include:

- Key statistical indicators
- Income category filtering
- Income distribution
- Age distribution
- Education and income analysis
- Weekly working hours comparison
- Native country statistics

## Technologies

| Technology | Purpose                        |
| ---------- | ------------------------------ |
| Python     | Core programming language      |
| Pandas     | Data manipulation and analysis |
| NumPy      | Numerical computing            |
| Matplotlib | Data visualization             |
| Seaborn    | Statistical visualization      |
| Plotly     | Interactive charts             |
| Streamlit  | Interactive dashboard          |
| Pytest     | Automated testing              |

## Project Structure

```text
adult-census-income-analysis/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   └── README.md
│
├── dist/
│
├── outputs/
│   └── figures/
│
├── src/
│   ├── explore.py
│   ├── preprocess.py
│   ├── visualize.py
│   └── dashboard.py
│
├── tests/
│   └── test_preprocess.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Mahyar-Mz/adult-census-income-analysis.git
```

Navigate to the project directory:

```bash
cd adult-census-income-analysis
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Place the original dataset at:

```text
data/adult.csv
```

## Usage

Run the analysis:

```bash
python src/explore.py
```

Run data preprocessing:

```bash
python src/preprocess.py
```

Generate visualizations:

```bash
python src/visualize.py
```

Launch the interactive dashboard:

```bash
streamlit run src/dashboard.py
```

Open the dashboard in your browser:

```text
http://localhost:8501
```

Run automated tests:

```bash
pytest -v
```

## Dataset

The project uses the Adult Census Income dataset supplied as part of university coursework.

- **Records:** 32,561
- **Attributes:** 15
- **Target attribute:** Income
- **Income categories:** `<=50K` and `>50K`

The dataset is not included in this repository. Users must provide their own authorized copy.

## Testing

Automated tests are implemented using Pytest to validate core preprocessing operations.

Current test coverage includes:

- Missing value handling
- Rare country grouping

## Project Scope

This project focuses on data analysis and visualization.

Machine learning model development and predictive classification are outside the current scope.

## Author

**Mahyar Mazloomzade**

Computer Engineering Student
Shiraz University

GitHub: [Mahyar-Mz](https://github.com/Mahyar-Mz)

---

\<p align="center">   \<strong>Built with Python and curiosity.\</strong> \</p>
