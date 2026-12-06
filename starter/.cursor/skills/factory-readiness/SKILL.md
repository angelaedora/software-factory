---
name: factory-readiness
description: Audit this repo against docs/factory/agent-readiness.md and write a PASS/FAIL report with evidence for each pillar.
disable-model-invocation: true
---
# Agent readiness audit

1. Read `docs/factory/agent-readiness.md`.
2. For each of the eight pillars, run its check or find the file it names.
3. Write `docs/factory/readiness-report.md`: date, commit SHA, then one row per pillar with PASS, FAIL or UNKNOWN, and the evidence (the command and its result, or the file path).
4. Never write PASS without a command output or file that proves it. If you can't run a check, write UNKNOWN and why.
5. End with the three highest-value fixes, smallest first. Do not make the fixes in this run.
