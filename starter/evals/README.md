# Evals

Source idea: Lee Robinson, "Recursive Model Improvement" (AI Engineer, 2026): models will read git history, forks or test files to pass a test rather than solve the task. Keep some acceptance tests where the agent can't see them.

- `evals/holdout/`: acceptance tests agents never see. Humans write and run them (for example in CI with a separate job). A held-out test that agents start passing near 100% of the time has done its job: retire it into the normal suite and write a new one.
- Agents can't edit anything under `evals/` (`guard-write.sh`) and can't read `evals/holdout/` (`guard-holdout.sh` plus `.cursorignore`).

## Limits
`.cursorignore` does not stop terminal commands or MCP tools. `guard-holdout.sh` pattern-matches shell commands, which is best effort: an agent could still reach the files another way (a script that builds the path, a fork, the CI log). For strong isolation, keep held-out tests outside this repo, e.g. a private repo checked out only in CI.
