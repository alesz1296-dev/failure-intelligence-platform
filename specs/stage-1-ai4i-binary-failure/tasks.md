# Stage 1 Tasks

## Status

Current stage: partially implemented

## Completed Core Tasks

- define Stage 1 binary target
- define allowed and excluded columns
- implement data loading and validation
- implement baseline and comparison models
- implement `train`, `evaluate`, and `predict`
- generate metrics and grouped error analysis
- add focused tests

## Remaining Stage 1 Tasks

- download and inspect the real AI4I CSV locally
- confirm the exact header names in the downloaded file
- run `train` on the real dataset
- review validation and test metrics
- inspect the confusion matrix and product-type error breakdown
- summarize first findings in a short stage result note

## Bounded Agent Tasks

1. Dataset inspection
   Verify real dataset headers, class distribution, and any discrepancies from the documented schema.

2. Report refinement
   Improve report readability if current CSV outputs are too raw for review.

3. Stage result summary
   Write a concise implementation/result note once the first real training pass is complete.

