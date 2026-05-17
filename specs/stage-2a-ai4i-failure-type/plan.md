# Stage 2A Plan

## Summary

Reuse the Stage 1 pipeline shape, but replace the binary target with a documented multiclass label. Keep train / evaluate / predict flows aligned with the new target while preserving reproducible reports.

## Design Decisions

- derive a single multiclass label before training
- keep feature policy explicit because subtype columns change role under this task
- prioritize confusion matrix interpretation and per-class metrics over headline accuracy

## Agent Handoff Notes

Good agent tasks:

- target derivation implementation
- multiclass metric reporting
- evaluation doc updates

