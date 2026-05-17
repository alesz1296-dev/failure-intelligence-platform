# Spec Workflow

This directory is the stage-governance and agent-handoff layer for `failure-intelligence-platform`.

It exists to make major project stages explicit before implementation expands:

- what the stage is trying to achieve
- what is in scope and out of scope
- which interfaces and artifacts matter
- how success will be evaluated
- which implementation tasks can be delegated to AI agents

## Working Rule

Use specs at stage boundaries.

Do not force every micro-experiment through the full spec workflow.

That means:

- Stage or branch milestone: write `spec.md`, `plan.md`, and `tasks.md`
- Small feature tweak or exploratory plot: keep it lightweight

## Structure

Each stage directory contains:

- `spec.md`: goal, inputs, exclusions, outputs, constraints, acceptance criteria
- `plan.md`: implementation design and behavior decisions
- `tasks.md`: bounded execution tasks suitable for handoff to AI agents

## Current Stage Map

- `stage-1-ai4i-binary-failure`
- `stage-2a-ai4i-failure-type`
- `stage-2b-secom-quality-classification`
- `stage-3-model-comparison`
- `stage-4-ml-engineering-hardening`
- `stage-5-production-service`

## Suggested Spec Kit Usage

If you choose to use GitHub Spec Kit directly, use it to reinforce this structure:

- generate or refine stage specs
- turn stage specs into concrete implementation plans
- generate task lists for agent execution
- keep stage decisions grounded as the repo grows

Recommended fit:

- strong fit for Stage 2 and later
- moderate fit for Stage 1
- weak fit for tiny exploratory ML experiments

