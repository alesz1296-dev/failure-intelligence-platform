# Failure Intelligence Platform

An evolving ML project for predictive maintenance and manufacturing quality.

This repository starts with a deliberately narrow Stage 1 goal: binary failure prediction on the public UCI AI4I 2020 Predictive Maintenance dataset. The project is designed to grow from a clear modeling core into a production-style ML system.

## Project Story

The long-term goal is to build a failure intelligence platform that can:

- predict whether a machine or process state is likely to fail
- explain the operational tradeoff between missed failures and false alarms
- compare simple baselines against stronger models
- preserve reproducible training and evaluation artifacts
- eventually expose model predictions through production-style workflows

The first stage is intentionally classical ML. No deep learning, agents, or RAG yet.

## Dataset Progression

1. **AI4I 2020 Predictive Maintenance** for binary classification, class imbalance, metrics, baselines, feature engineering, and error analysis.
2. **UCI SECOM** later for semiconductor manufacturing quality: high-dimensional data, missing values, and stronger portfolio relevance.
3. **NASA C-MAPSS** optional later for time-series degradation and remaining useful life prediction.

## Stage 1 Framing

We want to predict whether a machine will fail using only observation-time machine/process features so a monitoring system can flag risky cases for review. Missed failures are costly, so recall matters, but precision must remain credible enough that alerts are not ignored.

See [docs/stage-1-ai4i-framing.md](docs/stage-1-ai4i-framing.md).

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

Implemented now:

- Stage 1 problem framing
- AI4I schema and leakage-aware feature policy
- train / validation / test split
- majority-class baseline
- logistic regression baseline
- random forest comparison model
- metrics report
- confusion matrix
- error analysis by product type
- saved model artifact
- focused unit tests

Deferred intentionally:

- FastAPI service
- Docker
- model registry
- dashboards
- drift monitoring
- SECOM and C-MAPSS stages

Those come after the ML core is validated.
