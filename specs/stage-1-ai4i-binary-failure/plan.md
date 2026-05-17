# Stage 1 Plan

## Summary

Stage 1 uses the existing script-first project layout and keeps the ML core explicit. The implementation stays in classical structured-data workflows, with code split into:

- data validation and feature extraction
- model construction
- evaluation
- train / evaluate / predict workflows

## Design Decisions

- Treat AI4I as a controlled learning dataset, not proof of industrial performance
- Keep leakage policy explicit in both docs and code
- Use majority baseline, logistic regression, and random forest as the first comparison set
- Use CLI workflows instead of notebooks as the primary reproducible interface
- Preserve room for Stage 2 branching without prematurely generalizing everything

## Artifact Contract

- model artifact under `artifacts/models/`
- metrics and error analysis under `artifacts/reports/`
- one JSON input example under `examples/`
- framing documentation in `docs/`

## Validation Strategy

- use stratified split
- compare models on validation first
- evaluate selected model on test
- inspect error concentration by product type

## Agent Handoff Notes

Appropriate agent tasks in this stage:

- improve validation checks
- extend report generation
- add tests
- refine framing docs

Do not offload tiny modeling experiments into formal tasks unless they affect stage acceptance criteria.

