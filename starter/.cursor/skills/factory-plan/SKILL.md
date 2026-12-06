---
name: factory-plan
description: Turn an approved spec into a saved implementation plan (architecture, program design, vertical slices) and stop for human approval.
disable-model-invocation: true
---
# Plan

`factory-implement` reads "the saved plan"; this skill writes it.

1. Read the approved spec in `docs/factory/specs/`. If it isn't approved, stop.
2. Small task (one file, no new types or interfaces, under about 50 lines)? Say "no plan needed" and stop.
3. Read the code the spec touches. Prefer existing patterns (`src/example/`).
4. Copy `docs/factory/templates/plan.md` to `docs/factory/plans/<yyyy-mm-dd>-<slug>.md` and fill it:
   - Architecture: components touched and how they connect.
   - Program design: new or changed types and function signatures, written out.
   - Vertical slices: each slice is shippable on its own and ends with a check (test name or command).
   - Risks and open questions.
5. Stop and ask a human to approve the plan. Do not write code in this run.
