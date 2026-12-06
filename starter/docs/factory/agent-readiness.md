# Agent readiness checklist

Source idea: Davis Palmie, "The Software Factory: From Bug Report to Production Code" (AI Engineer, 2026). Before scaling agents on a repo, check that it gives them what a new engineer would need. Agents amplify whatever is there, good or bad.

| Pillar | Ready means | Check |
|---|---|---|
| 1. Validation | Linters and formatters run with one command and fail on violations | `make lint` exits non-zero on a planted violation |
| 2. Build | One command builds from a clean checkout | `make build` on a fresh clone |
| 3. Feedback loops | Fast tests an agent can run constantly, and they cover the code it will touch | `make test` time and pass/fail; coverage for target dirs |
| 4. Docs | `AGENTS.md` lists commands and rules; specs live in `docs/factory/specs/` | files exist and commands in them work |
| 5. Dev environment | Reproducible setup for local and cloud agents | `.cursor/environment.json` exists (https://cursor.com/docs/cloud-agent/setup) |
| 6. Modularity | Changes stay local; clear module boundaries and owners | `CODEOWNERS` exists; reference pattern in `src/example/` |
| 7. Observability | Agent and humans can see what the code does at runtime | logs/metrics/traces reachable from a dev run |
| 8. Security scanning | Secrets and dependency scanning run in CI | CI config contains a secret and dependency scan |

## Known gaps in this starter
- No `.cursor/environment.json` (pillar 5).
- No `CODEOWNERS` file, though `AGENTS.md` and `guard-write.sh` refer to it (pillar 6).
- No CI security scan (pillar 8).

Run `/factory-readiness` to write `docs/factory/readiness-report.md`.
