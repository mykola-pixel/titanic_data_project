import pandas as pd
from src.transform import clean_data


def test_clean_data_removes_duplicates():
    df = pd.DataFrame(
        {
            "PassengerId": [1, 1, 2],
            "Age": [22, 22, 30],
        }
    )

    result = clean_data(df)

    assert len(result) == 2
    assert result["PassengerId"].is_unique


def test_clean_data_fills_missing_age():
    df = pd.DataFrame(
        {
            "PassengerId": [1, 2, 3],
            "Age": [20.0, None, 40.0],
        }
    )

    result = clean_data(df)

    assert result["Age"].isna().sum() == 0
    assert result.loc[1, "Age"] == 30.0


def test_clean_data_does_not_modify_original():
    df = pd.DataFrame(
        {
            "PassengerId": [1, 2],
            "Age": [20.0, None],
        }
    )

    original = df.copy()

    clean_data(df)

    pd.testing.assert_frame_equal(df, original)
