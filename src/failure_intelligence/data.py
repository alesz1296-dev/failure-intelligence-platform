"""Data loading and validation for the AI4I Stage 1 workflow."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from failure_intelligence.config import (
    ALLOWED_FEATURES,
    EXPECTED_COLUMNS,
    LEAKAGE_OR_EXCLUDED_COLUMNS,
    TARGET_COLUMN,
)


class DataValidationError(ValueError):
    """Raised when input data does not match the expected Stage 1 schema."""


def load_ai4i_csv(path: str | Path) -> pd.DataFrame:
    """Load the AI4I CSV and normalize a common exported index column."""
    data_path = Path(path)
    if not data_path.exists():
        raise FileNotFoundError(f"Dataset not found: {data_path}")

    df = pd.read_csv(data_path)
    unnamed_columns = [col for col in df.columns if str(col).startswith("Unnamed:")]
    if unnamed_columns:
        df = df.drop(columns=unnamed_columns)
    return df


def validate_ai4i_dataframe(df: pd.DataFrame) -> None:
    """Validate the columns and target values needed for Stage 1."""
    missing = [col for col in EXPECTED_COLUMNS if col not in df.columns]
    if missing:
        raise DataValidationError(f"Missing expected columns: {missing}")

    invalid_labels = sorted(set(df[TARGET_COLUMN].dropna()) - {0, 1})
    if invalid_labels:
        raise DataValidationError(
            f"Target column {TARGET_COLUMN!r} must contain only 0/1 labels; "
            f"found {invalid_labels}"
        )

    missing_values = df[EXPECTED_COLUMNS].isna().sum()
    missing_values = missing_values[missing_values > 0]
    if not missing_values.empty:
        raise DataValidationError(
            "Missing values found in Stage 1 columns: "
            f"{missing_values.to_dict()}"
        )


def split_features_and_target(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Return leakage-aware features and the binary failure target."""
    validate_ai4i_dataframe(df)
    leakage_used = [col for col in LEAKAGE_OR_EXCLUDED_COLUMNS if col in ALLOWED_FEATURES]
    if leakage_used:
        raise DataValidationError(f"Leakage columns configured as features: {leakage_used}")

    x = df[ALLOWED_FEATURES].copy()
    y = df[TARGET_COLUMN].astype(int).copy()
    return x, y

