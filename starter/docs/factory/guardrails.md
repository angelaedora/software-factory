# Guardrail registry

Source idea: Jediah Katz, "Is the Agent Harness Dead?" (AI Engineer, 2026). Cursor keeps its harness guardrails ("shims") in one place, logs each time one is used, and has a bot propose removing ones that stop firing as models improve. Guards are debt: each one should earn its place.

Hits are logged by `.cursor/hooks/lib/log-hit.sh` to `.cursor/logs/guard-hits.jsonl` (git-ignored). Review with `/guardrail-review`.

| Guard | Why it exists | Added | Owner | Last fired | Retire when |
|---|---|---|---|---|---|
| `guard-read` (`beforeReadFile`) | Agents must not read `.env`, keys, credentials | 2026-11 | @owner | see log | Never: secrets policy |
| `guard-shell` (`beforeShellExecution`) | Blocks `rm -rf`, force push, `curl \| sh`, `chmod -R 777` | 2026-11 | @owner | see log | No hits in 90 days and CI/branch protection cover the same risk |
| `guard-write` (`preToolUse` Write) | Human-only paths: `evals/`, `.cursor/`, `.github/`, `CODEOWNERS`, `crypto/`, `auth/` | 2026-11 | @owner | see log | Never for `crypto/`, `auth/`; review the rest yearly |
| `guard-holdout` (`beforeReadFile`, `beforeShellExecution`) | Agents must not read `evals/holdout/` | 2026-12 | @owner | see log | Never: held-out tests must stay hidden from agents |
| `require-tests` (`stop`, `loop_limit: 3`) | Agent can't finish with failing `make test` | 2026-11 | @owner | not logged (not a deny) | CI gates cover it and agents stop finishing red |
| `crypto-boundary.mdc` (rule) | Humans write crypto/FIPS code | 2026-11 | @owner | not logged (rule) | Never |

## Rules
- New guard: add a row in the same PR, and call `log-hit.sh <name>` on its deny branch.
- Retiring a guard is a human decision in a PR. The skill only proposes.

Unverified: in cloud agents the log is written on the agent's machine and is lost when it ends, so "last fired" only reflects local use until the log is shipped somewhere persistent.
