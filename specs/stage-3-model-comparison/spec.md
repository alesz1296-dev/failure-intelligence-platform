# Stage 3 Spec: Model Comparison and Explainability

## Goal

Compare multiple classical ML model families under stable evaluation conditions and add explainability artifacts suitable for structured data.

## Models in Scope

- logistic regression
- decision tree
- random forest
- gradient boosting or XGBoost-style equivalent when added

## Comparison Rules

- keep dataset split stable
- keep target stable within a branch
- keep feature policy stable unless the experiment explicitly changes features
- report metrics consistently

## Required Outputs

- comparison table
- selected model rationale
- feature importance or permutation importance artifact
- documentation of tradeoffs

## Acceptance Criteria

- model comparison is reproducible
- selected model is justified by stated criteria
- explainability output exists

