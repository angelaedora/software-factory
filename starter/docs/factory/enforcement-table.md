# Rule enforcement table

The table `/correct` (or `/factory-correct` when pstack is not installed) asks for: each rule an agent must follow, what enforces it, and the real past mistake the check was proven against. A rule with nothing in "Enforced by" is prose only and is the first candidate for a check. Drop a row once its mistake can no longer happen.

| Rule (from) | Enforced by | Proven against (past mistake) |
|---|---|---|
| Never read secret files (`AGENTS.md`) | Hook `.cursor/hooks/guard-read.sh` (`beforeReadFile`, fail closed) | not yet recorded |
| No risky shell: `rm -rf`, force push, `curl \| sh`, `chmod -R 777` (`AGENTS.md`) | Hook `.cursor/hooks/guard-shell.sh` (`beforeShellExecution`) | not yet recorded |
| Never edit `evals/`, `.cursor/`, `.github/`, `CODEOWNERS`, `crypto/`, `auth/` (`AGENTS.md`) | Hook `.cursor/hooks/guard-write.sh` (`preToolUse` Write) | not yet recorded |
| Don't stop until `make test` passes (`AGENTS.md`) | Stop hook `.cursor/hooks/require-tests.sh` (`loop_limit: 3`) | not yet recorded |
| `make lint` passes before a PR (`AGENTS.md`) | prose only (CI step recommended) | - |
| Work from a spec in `docs/factory/specs/` (`AGENTS.md`) | prose only | - |
| One task = one branch = one PR; keep PRs small (`AGENTS.md`) | prose only | - |
| Prefer existing patterns in `src/example/` (`AGENTS.md`) | prose only | - |
| Feature flag new behavior when the repo has flags (`factory-core.mdc`) | prose only | - |
| In crypto/FIPS code agents only describe patches; humans write every line (`crypto-boundary.mdc`) | `guard-write.sh` blocks writes under `crypto/`; `fips/` and `*openssl*` files are prose only | - |

"not yet recorded": the check exists but no real past mistake is logged against it. `/correct` or `/factory-correct` asks you to prove each check fails on one.
