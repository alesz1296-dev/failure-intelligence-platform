"""Shared configuration for the Stage 1 AI4I workflow."""

from __future__ import annotations

TARGET_COLUMN = "Machine failure"

ALLOWED_FEATURES = [
    "Type",
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
]

NUMERIC_FEATURES = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
]

CATEGORICAL_FEATURES = ["Type"]

LEAKAGE_OR_EXCLUDED_COLUMNS = [
    "UDI",
    "Product ID",
    "TWF",
    "HDF",
    "PWF",
    "OSF",
    "RNF",
]

EXPECTED_COLUMNS = ALLOWED_FEATURES + [TARGET_COLUMN]

