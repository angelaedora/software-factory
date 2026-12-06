---
name: guardrail-review
description: Review guard hit logs against the guardrail registry and propose retiring guards that have not fired in N days.
disable-model-invocation: true
---
# Review guardrails

Input: N days (default 90).

1. Read `docs/factory/guardrails.md` and `.cursor/logs/guard-hits.jsonl`. If the log is missing or empty, say so and stop: no log is not evidence a guard is unused.
2. For each guard, count hits and find the last hit. Update the "Last fired" cell.
3. List guards with no hits in N days whose "Retire when" condition is met. Skip guards marked "Never".
4. For each candidate, explain what would catch the same mistake without it (CI, branch protection, a test). If nothing would, keep it.
5. Open one PR that updates the registry and, separately listed, proposes the removals. Do not remove hooks or edit `.cursor/hooks.json` yourself; a human does that.
