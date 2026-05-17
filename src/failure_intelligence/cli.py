"""Command-line interface for Failure Intelligence workflows."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict

from failure_intelligence.workflows import (
    evaluate_workflow,
    predict_workflow,
    train_workflow,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Failure Intelligence Platform CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    train = subparsers.add_parser("train", help="Train Stage 1 models")
    train.add_argument("--data", required=True, help="Path to AI4I CSV")
    train.add_argument(
        "--model-output",
        default="artifacts/models/stage1_failure_model.joblib",
        help="Path to save selected model artifact",
    )
    train.add_argument(
        "--report-dir",
        default="artifacts/reports",
        help="Directory for metrics and error analysis reports",
    )

    evaluate = subparsers.add_parser("evaluate", help="Evaluate a saved model")
    evaluate.add_argument("--data", required=True, help="Path to AI4I CSV")
    evaluate.add_argument("--model", required=True, help="Path to saved model artifact")
    evaluate.add_argument(
        "--report-dir",
        default="artifacts/reports",
        help="Directory for metrics and error analysis reports",
    )

    predict = subparsers.add_parser("predict", help="Predict one JSON observation")
    predict.add_argument("--model", required=True, help="Path to saved model artifact")
    predict.add_argument("--input", required=True, help="Path to observation JSON")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "train":
        result = train_workflow(args.data, args.model_output, args.report_dir)
        output = {
            "selected_model": result["selected_model"],
            "model_output": result["model_output"],
            "test_metrics": asdict(result["test_metrics"]),
        }
    elif args.command == "evaluate":
        result = evaluate_workflow(args.data, args.model, args.report_dir)
        output = {"test_metrics": asdict(result["test_metrics"])}
    else:
        output = predict_workflow(args.model, args.input)

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()

