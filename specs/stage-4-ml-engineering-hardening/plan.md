# Stage 4 Plan

## Summary

Harden what already exists instead of rewriting it. Strengthen reproducibility, metadata, and interface clarity while keeping the script-first architecture understandable.

## Design Decisions

- preserve `train`, `evaluate`, and `predict` as the primary user-facing workflows
- strengthen saved artifact metadata before adding service interfaces
- expand tests around behavior that would hurt downstream service work

## Agent Handoff Notes

Good agent tasks:

- artifact metadata improvements
- CLI polish
- workflow refactors that preserve external behavior
- test expansion

