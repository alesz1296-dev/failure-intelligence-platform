# Stage 2B Plan

## Summary

Introduce a new dataset branch instead of overloading the AI4I branch. The SECOM path should share the same high-level workflow shape while allowing dataset-specific preprocessing and evaluation.

## Design Decisions

- keep SECOM as a separate branch of the project stages
- build reusable preprocessing hooks where helpful, but avoid premature generic abstractions
- treat missing-value handling as a first-class requirement

## Agent Handoff Notes

Good agent tasks:

- dataset loader and validation
- preprocessing implementation
- evaluation/report generation

