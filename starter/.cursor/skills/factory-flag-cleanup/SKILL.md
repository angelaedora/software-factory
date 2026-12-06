---
name: factory-flag-cleanup
description: Remove fully rolled-out feature flags and their dead code paths, one PR per flag, from a list a human provides.
disable-model-invocation: true
---
# Clean up stale feature flags

Input: a list of flags a human or ticket says are fully rolled out, with the state to keep (on or off). Do not decide staleness yourself. Cap: at most N flags per run (default 5).

For each flag, on its own branch `maintenance/flag-<name>`:
1. Find every reference (code, config, tests, docs). If it is referenced in a place you can't change (for example `auth/` or `crypto/`), skip the flag and report.
2. Keep the branch for the rolled-out state; delete the other branch and the flag check.
3. Delete or update tests for the removed state; keep tests for the kept behavior.
4. Remove the flag definition from the flag system's config.
5. Run `make test` and `make lint`. Open one PR per flag: flag name, kept state, references removed, test output.
6. Append the result to the run summary: landed, skipped (why), or failed.
