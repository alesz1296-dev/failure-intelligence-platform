"""Train, evaluate, and predict workflows for the project CLI."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.model_selection import train_test_split

from failure_intelligence.data import load_ai4i_csv, split_features_and_target
from failure_intelligence.evaluation import (
    error_analysis_by_type,
    evaluate_binary_classifier,
    metrics_to_frame,
)
from failure_intelligence.modeling import (
    build_logistic_regression_pipeline,
    build_majority_baseline,
    build_random_forest_pipeline,
)


def make_splits(x: pd.DataFrame, y: pd.Series):
    """Create train, validation, and test splits with preserved class balance."""
    x_train, x_temp, y_train, y_temp = train_test_split(
        x,
        y,
        test_size=0.30,
        stratify=y,
        random_state=42,
    )
    x_val, x_test, y_val, y_test = train_test_split(
        x_temp,
        y_temp,
        test_size=0.50,
        stratify=y_temp,
        random_state=42,
    )
    return x_train, x_val, x_test, y_train, y_val, y_test


def train_workflow(
    data_path: str | Path,
    model_output: str | Path = "artifacts/models/stage1_failure_model.joblib",
    report_dir: str | Path = "artifacts/reports",
) -> dict[str, object]:
    """Train Stage 1 models and save the selected model plus evaluation reports."""
    df = load_ai4i_csv(data_path)
    x, y = split_features_and_target(df)
    x_train, x_val, x_test, y_train, y_val, y_test = make_splits(x, y)

    models = {
        "majority_baseline": build_majority_baseline(),
        "logistic_regression": build_logistic_regression_pipeline(),
        "random_forest": build_random_forest_pipeline(),
    }

    metrics = {}
    for model_name, model in models.items():
        model.fit(x_train, y_train)
        metrics[model_name] = evaluate_binary_classifier(model, x_val, y_val)

    selected_name = "random_forest"
    selected_model = models[selected_name]
    test_metrics = evaluate_binary_classifier(selected_model, x_test, y_test)
    error_analysis = error_analysis_by_type(selected_model, x_test, y_test)

    model_output = Path(model_output)
    report_dir = Path(report_dir)
    model_output.parent.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        {
            "model": selected_model,
            "selected_model": selected_name,
            "feature_columns": list(x.columns),
            "target_column": y.name,
        },
        model_output,
    )

    metrics_to_frame(metrics).to_csv(report_dir / "validation_metrics.csv")
    metrics_to_frame({"selected_test": test_metrics}).to_csv(report_dir / "test_metrics.csv")
    error_analysis.to_csv(report_dir / "test_error_analysis_by_type.csv")

    return {
        "selected_model": selected_name,
        "model_output": str(model_output),
        "validation_metrics": metrics_to_frame(metrics),
        "test_metrics": test_metrics,
        "error_analysis": error_analysis,
    }


def evaluate_workflow(
    data_path: str | Path,
    model_path: str | Path,
    report_dir: str | Path = "artifacts/reports",
) -> dict[str, object]:
    """Evaluate a saved model on a fresh deterministic test split."""
    bundle = joblib.load(model_path)
    df = load_ai4i_csv(data_path)
    x, y = split_features_and_target(df)
    _, _, x_test, _, _, y_test = make_splits(x, y)

    metrics = evaluate_binary_classifier(bundle["model"], x_test, y_test)
    error_analysis = error_analysis_by_type(bundle["model"], x_test, y_test)

    report_dir = Path(report_dir)
    report_dir.mkdir(parents=True, exist_ok=True)
    metrics_to_frame({"selected_test": metrics}).to_csv(report_dir / "test_metrics.csv")
    error_analysis.to_csv(report_dir / "test_error_analysis_by_type.csv")

    return {"test_metrics": metrics, "error_analysis": error_analysis}


def predict_workflow(model_path: str | Path, input_path: str | Path) -> dict[str, object]:
    """Predict failure risk for one observation stored as JSON."""
    bundle = joblib.load(model_path)
    with Path(input_path).open("r", encoding="utf-8") as file:
        payload = json.load(file)

    x = pd.DataFrame([payload])
    model = bundle["model"]
    prediction = int(model.predict(x)[0])
    probability = None
    if hasattr(model, "predict_proba"):
        probability = float(model.predict_proba(x)[0][1])

    return {
        "prediction": prediction,
        "prediction_label": "failure" if prediction == 1 else "no_failure",
        "failure_probability": probability,
    }

