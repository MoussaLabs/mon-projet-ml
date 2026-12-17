import pandas as pd

from src.data.load_data import split_data


def test_split_data():
    df = pd.DataFrame({"a": range(10), "target": [0, 1] * 5})
    X_train, X_test, y_train, y_test = split_data(df, "target", test_size=0.2)
    assert len(X_train) == 8
    assert len(X_test) == 2
    assert "target" not in X_train.columns
