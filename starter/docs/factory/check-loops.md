# Inner, outer and meta check loops

Source idea: Dru Knox, "Harness Engineering: How to Build a Software Factory" (AI Engineer, 2026). Split checks by cost. Cheap checks run on every agent turn; expensive ones run once per PR; a third loop studies failures and improves the first two.

| Loop | When | What | In this starter |
|---|---|---|---|
| Inner | Every agent turn, seconds | lint, type check, fast unit tests | `stop` hook `require-tests.sh` runs `make test` (`loop_limit: 3`) |
| Outer | Once per PR, minutes to hours | mutation testing, slow integration/e2e, agent QA of the running app | `.github/workflows/outer-loop.yml` runs `make test-deep` |
| Meta | Weekly | read failures and reverts, add or tune checks | `/correct` if pstack is installed, otherwise `/factory-correct`; or `/factory-skill-improver`. Otherwise by hand |

## Suggested Makefile targets
The starter has no Makefile, so this PR doesn't add one. In your project:
```make
test-fast:   ## inner loop: what the stop hook should run
	<unit tests only>
test-deep:   ## outer loop: run once per PR
	<integration + e2e + mutation testing>
```
Then point `require-tests.sh` at `make test-fast` if `make test` is slow.

## Optional: agent QA in the outer loop
A Cursor automation with the "pull request opened" (or "pushed") trigger can start a cloud agent that runs the app, tries the acceptance criteria and comments the result. See https://cursor.com/docs/cloud-agent/automations. Keep it off the inner loop: it is slow and costs model time.
