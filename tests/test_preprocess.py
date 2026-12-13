
import pandas as pd

from src.preprocess import (
    handle_missing_values,
    group_rare_countries,
)


def test_handle_missing_values():
    df = pd.DataFrame({
        "workclass": ["Private", "?", "Private"],
        "occupation": ["Sales", "?", "Tech"],
        "age": [20, 30, 40],
    })

    result = handle_missing_values(df)

    assert result.isna().sum().sum() == 0
    assert "?" not in result["workclass"].values
    assert "?" not in result["occupation"].values


def test_group_rare_countries():
    df = pd.DataFrame({
        "native-country": (
            ["United-States"] * 40
            + ["Canada"] * 40
            + ["Peru"] * 3
        )
    })

    result = group_rare_countries(df)

    assert (result["native-country"] == "Others").sum() == 3
    assert "Peru" not in result["native-country"].values
    assert "Canada" in result["native-country"].values


def test_numeric_missing_values():
    df = pd.DataFrame({
        "age": [20, "?", 40]
    })

    result = handle_missing_values(df)

    assert result.isna().sum().sum() == 0
    assert result["age"].iloc[1] == 30
