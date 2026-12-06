---
name: factory-spec
description: Turn a request or ticket into a reviewable spec in docs/factory/specs/. Use before any implementation.
disable-model-invocation: true
---
# Write a spec
1. Restate the intent in 3 sentences. List non-goals.
2. List acceptance criteria as testable statements (these become tests in evals/ or tests/).
3. List touched areas and any protected paths involved. If protected paths are involved, mark "HUMAN REQUIRED".
4. Save to docs/factory/specs/<yyyy-mm-dd>-<slug>.md and stop for human approval.
