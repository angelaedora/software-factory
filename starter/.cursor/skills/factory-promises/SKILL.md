---
name: factory-promises
description: Propose the smallest check that enforces each product promise in docs/factory/promises.md that has no check yet.
disable-model-invocation: true
---
# Enforce product promises

1. Read `docs/factory/promises.md`. Pick rows marked `NO CHECK YET`.
2. For each, find where the promise lives in code and propose the smallest check that fails when it breaks: a test, a lint rule, or a CI step. Prefer an existing test file and pattern.
3. Prove the check: show that it fails on a deliberately broken version (revert the break before committing).
4. Update only the "Enforced by" and "Runs where" cells for that row. Do not add, remove or reword promises; propose those in the PR description for a human.
5. Open one PR per promise. Paste the failing-then-passing output in the PR.
