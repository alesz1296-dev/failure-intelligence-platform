"""Evaluation utilities for Stage 1 binary failure prediction."""

from __future__ import annotations

from dataclasses import asdict, dataclass

import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)


@dataclass(frozen=True)
class ClassificationMetrics:
    accuracy: float
    precision: float
    recall: float
    f1: float
    confusion_matrix: list[list[int]]


def evaluate_binary_classifier(model, x: pd.DataFrame, y: pd.Series) -> ClassificationMetrics:
    """Evaluate a classifier using metrics that expose imbalanced-class behavior."""
    predictions = model.predict(x)
    return ClassificationMetrics(
        accuracy=float(accuracy_score(y, predictions)),
        precision=float(precision_score(y, predictions, zero_division=0)),
        recall=float(recall_score(y, predictions, zero_division=0)),
        f1=float(f1_score(y, predictions, zero_division=0)),
        confusion_matrix=confusion_matrix(y, predictions, labels=[0, 1]).tolist(),
    )


def metrics_to_frame(metrics_by_model: dict[str, ClassificationMetrics]) -> pd.DataFrame:
    """Convert model metrics into a compact comparison table."""
    rows = []
    for model_name, metrics in metrics_by_model.items():
        row = asdict(metrics)
        row["model"] = model_name
        rows.append(row)
    return pd.DataFrame(rows).set_index("model")


def error_analysis_by_type(model, x: pd.DataFrame, y: pd.Series) -> pd.DataFrame:
    """Summarize errors by AI4I product type."""
    predictions = pd.Series(model.predict(x), index=x.index, name="prediction")
    analysis = x[["Type"]].copy()
    analysis["actual"] = y
    analysis["prediction"] = predictions
    analysis["is_error"] = analysis["actual"] != analysis["prediction"]
    return (
        analysis.groupby("Type", dropna=False)
        .agg(
            examples=("is_error", "size"),
            errors=("is_error", "sum"),
            error_rate=("is_error", "mean"),
            actual_failures=("actual", "sum"),
            predicted_failures=("prediction", "sum"),
        )
        .sort_values("error_rate", ascending=False)
    )

