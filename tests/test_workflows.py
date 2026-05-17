from pathlib import Path

import pandas as pd

from failure_intelligence.evaluation import evaluate_binary_classifier
from failure_intelligence.modeling import build_logistic_regression_pipeline
from failure_intelligence.workflows import make_splits, train_workflow


def sample_ai4i_like_frame(rows: int = 60) -> pd.DataFrame:
    records = []
    for idx in range(rows):
        failure = 1 if idx % 10 == 0 else 0
        records.append(
            {
                "Type": ["L", "M", "H"][idx % 3],
                "Air temperature [K]": 298.0 + (idx % 5),
                "Process temperature [K]": 308.0 + (idx % 7),
                "Rotational speed [rpm]": 1400 + idx,
                "Torque [Nm]": 35.0 + (idx % 11),
                "Tool wear [min]": 220 if failure else idx % 120,
                "Machine failure": failure,
                "UDI": idx,
                "Product ID": f"P-{idx}",
                "TWF": 0,
                "HDF": 0,
                "PWF": 0,
                "OSF": 0,
                "RNF": 0,
            }
        )
    return pd.DataFrame(records)


def test_model_metrics_are_in_valid_range():
    df = sample_ai4i_like_frame()
    x = df[
        [
            "Type",
            "Air temperature [K]",
            "Process temperature [K]",
            "Rotational speed [rpm]",
            "Torque [Nm]",
            "Tool wear [min]",
        ]
    ]
    y = df["Machine failure"]
    x_train, _, x_test, y_train, _, y_test = make_splits(x, y)

    model = build_logistic_regression_pipeline()
    model.fit(x_train, y_train)
    metrics = evaluate_binary_classifier(model, x_test, y_test)

    assert 0.0 <= metrics.accuracy <= 1.0
    assert 0.0 <= metrics.precision <= 1.0
    assert 0.0 <= metrics.recall <= 1.0
    assert 0.0 <= metrics.f1 <= 1.0
    assert len(metrics.confusion_matrix) == 2


def test_train_workflow_writes_model_and_reports(tmp_path: Path):
    data_path = tmp_path / "ai4i.csv"
    model_path = tmp_path / "model.joblib"
    report_dir = tmp_path / "reports"
    sample_ai4i_like_frame(90).to_csv(data_path, index=False)

    result = train_workflow(data_path, model_path, report_dir)

    assert result["selected_model"] == "random_forest"
    assert model_path.exists()
    assert (report_dir / "validation_metrics.csv").exists()
    assert (report_dir / "test_metrics.csv").exists()
    assert (report_dir / "test_error_analysis_by_type.csv").exists()

