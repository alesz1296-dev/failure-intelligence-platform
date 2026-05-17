# Stage 1: AI4I Binary Failure Prediction

## Problem Statement

We want to predict whether a machine will fail using machine/process features available at the time of observation so a monitoring system can flag high-risk cases for engineering or maintenance review.

The prediction target is binary:

- `0`: no machine failure
- `1`: machine failure

## Why Binary First

Binary failure prediction is the cleanest first framing because it teaches the core ML loop without adding unnecessary complexity:

- target definition
- leakage-aware feature selection
- class imbalance
- baseline comparison
- precision / recall tradeoff
- confusion matrix reading
- error analysis

Failure-type classification is useful later, but starting there would mix several learning goals at once.

## Allowed Inputs

The Stage 1 model may use observation-time features only:

- `Type`
- `Air temperature [K]`
- `Process temperature [K]`
- `Rotational speed [rpm]`
- `Torque [Nm]`
- `Tool wear [min]`

## Excluded Columns

The following columns are excluded:

- `UDI`: row identifier
- `Product ID`: product identifier
- `Machine failure`: target label
- `TWF`, `HDF`, `PWF`, `OSF`, `RNF`: failure-type indicators

Failure-type indicators are excluded because they are target-adjacent. For binary failure prediction, using them would make the first task less honest and would weaken the lesson about leakage.

## Primary Tradeoff

False negatives are missed failures. They are costly because the system failed to flag a risky machine state.

False positives are false alarms. They are costly because they waste attention and can reduce trust in the monitoring system.

For Stage 1, recall is important, but precision must remain visible. We will report:

- accuracy
- precision
- recall
- F1
- confusion matrix

## Dataset Limitation

AI4I is synthetic. That is acceptable for learning the ML workflow, but it should not be presented as proof of real industrial performance.

The portfolio-quality project should later add SECOM for semiconductor manufacturing quality and possibly NASA C-MAPSS for time-series prognostics.

