# Stage 1 Spec: AI4I Binary Failure Prediction

## Goal

Build the first honest ML workflow for the project: binary failure prediction using the public AI4I 2020 Predictive Maintenance dataset.

This stage is about getting the modeling core right:

- define a realistic target
- exclude leakage-prone columns
- compare simple baselines
- evaluate with the right metrics
- inspect model mistakes

## Target

`Machine failure`

Allowed values:

- `0`: no failure
- `1`: failure

## Inputs

Allowed Stage 1 features:

- `Type`
- `Air temperature [K]`
- `Process temperature [K]`
- `Rotational speed [rpm]`
- `Torque [Nm]`
- `Tool wear [min]`

## Exclusions

The model must not use:

- `UDI`
- `Product ID`
- `Machine failure`
- `TWF`
- `HDF`
- `PWF`
- `OSF`
- `RNF`

Reason:

- `UDI` and `Product ID` are identifiers
- failure subtype indicators are target-adjacent for the binary task

## Dataset and Split Rules

- Dataset: UCI AI4I 2020 Predictive Maintenance
- Split: stratified train / validation / test
- Validation and test must preserve class proportions closely enough for stable metric interpretation

## Required Models

- majority-class baseline
- logistic regression baseline
- random forest comparison model

## Required Outputs

- saved model artifact
- validation metrics table
- test metrics table
- confusion matrix
- error analysis grouped by product type
- working `train`, `evaluate`, and `predict` CLI workflows

## Metrics

Stage 1 reports:

- accuracy
- precision
- recall
- F1
- confusion matrix

Primary emphasis:

- recall matters because missed failures are costly
- precision remains visible because false alarms reduce trust

## Non-Goals

Do not add in Stage 1:

- API serving
- Docker
- deployment
- drift monitoring
- SECOM support
- C-MAPSS support
- deep learning models

## Acceptance Criteria

- AI4I data can be loaded and validated
- excluded columns are not used as features
- `train` writes a model artifact and reports
- `evaluate` can load the saved model and regenerate test metrics
- `predict` can score one JSON observation
- tests cover data validation and workflow behavior

