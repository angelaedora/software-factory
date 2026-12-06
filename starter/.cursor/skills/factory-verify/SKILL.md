---
name: factory-verify
description: Verify finished work against the spec with two independent validators, the code-level verifier and the black-box user-tester, and combine their results.
disable-model-invocation: true
---
# Verify

Validators judge work they didn't write.

1. Find the spec in `docs/factory/specs/` and its validation contract (from `contract-template.md`). If there is no contract, write one from the spec's acceptance criteria first and stop for human approval; do not write it from the implementation.
2. Run the `verifier` subagent: tests, code review against each criterion, scope creep.
3. Run the `user-tester` subagent: each criterion through the running app. If a project-local `verify-<app>` skill exists, user-tester uses it as the harness; fold any evidence it captures into the table.
4. Combine into one table: criterion, verifier result, user-tester result, evidence. A criterion passes only if every validator the contract names passes it.
5. Paste the table into the PR's `## Evidence` section. List anything neither validator could check.
6. On any FAIL, return to implementation. Do not edit the contract to make it pass.
