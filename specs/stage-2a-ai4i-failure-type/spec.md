# Stage 2A Spec: AI4I Failure Type Classification

## Goal

Extend the project from binary failure prediction to multiclass failure-type classification using AI4I labels.

This stage teaches:

- target redesign
- multiclass metrics
- class confusion analysis
- stricter per-class reasoning

## Candidate Target

Failure type derived from AI4I subtype indicators:

- `TWF`
- `HDF`
- `PWF`
- `OSF`
- `RNF`
- plus `no_failure` where appropriate

## Key Questions Locked by This Stage

- define one multiclass label representation
- decide how to represent rows with no failure
- keep feature policy leakage-aware under the new target

## Required Outputs

- multiclass target definition doc
- per-class metrics
- multiclass confusion matrix
- error analysis describing most-confused classes

## Acceptance Criteria

- a single documented multiclass target exists
- feature exclusions are revised for the new target
- evaluation includes per-class behavior
- the repo can explain which failure types are hardest to separate

