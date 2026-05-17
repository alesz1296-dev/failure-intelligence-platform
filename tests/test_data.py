import pandas as pd
import pytest

from failure_intelligence.config import ALLOWED_FEATURES, TARGET_COLUMN
from failure_intelligence.data import DataValidationError, split_features_and_target


def valid_frame():
    return pd.DataFrame(
        {
            "Type": ["M", "L"],
            "Air temperature [K]": [298.1, 299.2],
            "Process temperature [K]": [308.6, 309.1],
            "Rotational speed [rpm]": [1551, 1408],
            "Torque [Nm]": [42.8, 46.3],
            "Tool wear [min]": [0, 15],
            "Machine failure": [0, 1],
            "TWF": [0, 0],
            "HDF": [0, 1],
        }
    )


def test_split_features_and_target_uses_allowed_features_only():
    x, y = split_features_and_target(valid_frame())

    assert list(x.columns) == ALLOWED_FEATURES
    assert y.name == TARGET_COLUMN
    assert "TWF" not in x.columns
    assert "HDF" not in x.columns


def test_validation_rejects_invalid_target_labels():
    df = valid_frame()
    df.loc[0, TARGET_COLUMN] = 2

    with pytest.raises(DataValidationError):
        split_features_and_target(df)

