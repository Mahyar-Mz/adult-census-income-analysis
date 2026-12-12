
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "dist" / "adult_preprocessed.csv"


st.set_page_config(
    page_title="Adult Census Income Dashboard",
    page_icon="📊",
    layout="wide"
)


st.markdown("""
<style>
    .stApp {
        background-color: #F7F9FC;
    }

    h1, h2, h3 {
        color: #17365D;
    }

    [data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #E3EAF3;
        padding: 18px;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            "Dataset not found. Run preprocess.py first."
        )

    df = pd.read_csv(DATA_PATH)
    df["income"] = df["income"].astype(str).str.strip()

    return df


try:
    df = load_data()
except (FileNotFoundError, pd.errors.ParserError) as error:
    st.error(str(error))
    st.stop()


st.title("Adult Census Income Dashboard")
st.caption("Exploratory analysis of demographic and income data.")

st.sidebar.header("Dashboard Filters")

income_options = sorted(df["income"].dropna().unique())

selected_income = st.sidebar.multiselect(
    "Income Category",
    options=income_options,
    default=income_options
)

filtered_df = df[df["income"].isin(selected_income)].copy()

if filtered_df.empty:
    st.warning("No records match the selected filters.")
    st.stop()


total_records = len(filtered_df)
average_age = filtered_df["age"].mean()
average_hours = filtered_df["hours-per-week"].mean()

high_income_percentage = (
    filtered_df["income"].eq(">50K").mean() * 100
)


st.subheader("Key Statistics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", f"{total_records:,}")
col2.metric("Average Age", f"{average_age:.1f} years")
col3.metric("Average Weekly Hours", f"{average_hours:.1f}")
col4.metric("Income >50K", f"{high_income_percentage:.1f}%")


st.divider()

left_col, right_col = st.columns(2)


with left_col:
    st.subheader("Income Distribution")

    income_counts = (
        filtered_df["income"]
        .value_counts()
        .rename_axis("Income")
        .reset_index(name="Count")
    )

    fig = px.bar(
        income_counts,
        x="Income",
        y="Count",
        color="Income",
        color_discrete_sequence=["#9CC2E5", "#356FA8"],
        template="plotly_white"
    )

    fig.update_layout(showlegend=False)

    st.plotly_chart(fig, use_container_width=True)


with right_col:
    st.subheader("Age Distribution")

    fig = px.histogram(
        filtered_df,
        x="age",
        color="income",
        nbins=30,
        barmode="overlay",
        opacity=0.7,
        color_discrete_sequence=["#9CC2E5", "#356FA8"],
        labels={
            "age": "Age",
            "count": "Number of Individuals",
            "income": "Income"
        },
        template="plotly_white"
    )

    st.plotly_chart(fig, use_container_width=True)


st.divider()

left_col, right_col = st.columns(2)


with left_col:
    st.subheader("Income by Education")

    education_data = (
        filtered_df.assign(
            high_income=filtered_df["income"].eq(">50K")
        )
        .groupby(["education", "education-num"], as_index=False)
        .agg(high_income_percentage=("high_income", "mean"))
        .sort_values("education-num")
    )

    education_data["high_income_percentage"] *= 100

    fig = px.bar(
        education_data,
        x="education",
        y="high_income_percentage",
        color_discrete_sequence=["#5B91C5"],
        labels={
            "education": "Education Level",
            "high_income_percentage": "Income >50K (%)"
        },
        template="plotly_white"
    )

    fig.update_layout(xaxis_tickangle=-40)

    st.plotly_chart(fig, use_container_width=True)


with right_col:
    st.subheader("Working Hours by Income")

    fig = px.box(
        filtered_df,
        x="income",
        y="hours-per-week",
        color="income",
        color_discrete_sequence=["#9CC2E5", "#356FA8"],
        labels={
            "income": "Income Category",
            "hours-per-week": "Hours per Week"
        },
        template="plotly_white"
    )

    fig.update_layout(showlegend=False)

    st.plotly_chart(fig, use_container_width=True)


st.divider()

st.subheader("Top Native Countries")

country_data = (
    filtered_df["native-country"]
    .value_counts()
    .head(10)
    .reset_index()
)

country_data.columns = ["Country", "Count"]

fig = px.bar(
    country_data,
    x="Count",
    y="Country",
    orientation="h",
    color_discrete_sequence=["#5B91C5"],
    template="plotly_white"
)

fig.update_layout(
    yaxis={"categoryorder": "total ascending"},
    xaxis_title="Number of Individuals",
    yaxis_title="Native Country"
)

st.plotly_chart(fig, use_container_width=True)


st.caption("Adult Census Income Analysis | Python, Pandas, Plotly & Streamlit")
