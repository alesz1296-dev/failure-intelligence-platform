# Stage 5 Plan

## Summary

Add a thin service layer around the validated ML core. Do not let the service redefine the modeling behavior; it should expose the existing workflows cleanly and safely.

## Design Decisions

- use a small API surface first
- keep schema and version behavior explicit
- preserve compatibility with saved model artifacts from Stage 4

## Agent Handoff Notes

Good agent tasks:

- FastAPI scaffolding
- request/response validation
- batch scoring endpoint or job path
- structured logging
- API tests

