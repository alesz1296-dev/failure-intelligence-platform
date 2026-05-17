# Failure Intelligence Platform

Production-minded ML project for predictive maintenance and manufacturing quality.

This project builds an evolving machine-learning system for failure prediction, starting with a leakage-aware binary classifier on the public UCI AI4I 2020 Predictive Maintenance dataset. The goal is to demonstrate practical ML engineering: problem framing, baseline comparison, class-imbalance-aware metrics, confusion matrix analysis, error analysis, reproducible training workflows, and a path toward production-style inference.

## Why This Project Exists

Many ML demos stop at training a model and reporting accuracy. This project is designed to show the engineering work around the model:

- defining a realistic prediction target
- excluding leakage-prone columns
- comparing against simple baselines
- evaluating precision, recall, F1, and confusion matrix
- inspecting model errors instead of trusting one score
- preserving repeatable train/evaluate/predict workflows

The long-term direction is to grow this into a production-style ML system for failure intelligence, manufacturing quality, and operational decision support.

## Project Direction

The platform evolves in stages:

1. Binary failure prediction using AI4I.
2. Manufacturing quality classification using SECOM.
3. Model comparison and explainability.
4. Reproducible ML engineering workflows.
5. Production-style inference, batch scoring, monitoring, and service APIs.

Stage 1 intentionally focuses on classical ML before adding service infrastructure.

## Dataset Progression

1. **AI4I 2020 Predictive Maintenance** for binary classification, class imbalance, metrics, baselines, feature engineering, and error analysis.
2. **UCI SECOM** later for semiconductor manufacturing quality: high-dimensional data, missing values, and stronger portfolio relevance.
3. **NASA C-MAPSS** optional later for time-series degradation and remaining useful life prediction.

## Stage 1 Framing

We want to predict whether a machine will fail using only observation-time machine/process features so a monitoring system can flag risky cases for review. Missed failures are costly, so recall matters, but precision must remain credible enough that alerts are not ignored.

See [docs/stage-1-ai4i-framing.md](docs/stage-1-ai4i-framing.md).

AI4I is synthetic, so this stage is used for controlled ML workflow development rather than proof of real industrial performance.

## Workflows

Install dependencies:

```powershell
python -m pip install -e ".[dev]"
```

Place the AI4I CSV at:

```text
data/raw/ai4i2020.csv
```

Or download it from UCI:

```powershell
python scripts/download_ai4i.py
```

Train:

```powershell
python -m failure_intelligence.cli train --data data/raw/ai4i2020.csv
```

Evaluate:

```powershell
python -m failure_intelligence.cli evaluate --data data/raw/ai4i2020.csv --model artifacts/models/stage1_failure_model.joblib
```

Predict one observation from JSON:

```powershell
python -m failure_intelligence.cli predict --model artifacts/models/stage1_failure_model.joblib --input examples/ai4i_observation.json
```

## Current Scope

Implemented in Stage 1:

- leakage-aware feature policy for AI4I
- stratified train / validation / test split
- majority-class baseline
- logistic regression baseline
- random forest comparison model
- validation and test metrics
- confusion matrix
- error analysis by product type
- saved model artifact
- CLI workflows for train, evaluate, and predict
- focused tests for data validation and model workflow behavior

Deferred intentionally:

- FastAPI service
- Docker
- model registry
- dashboards
- drift monitoring
- SECOM and C-MAPSS stages

Those come after the ML core is validated.
