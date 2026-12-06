# Project agent guide
## Commands
- Build: `make build`   Test: `make test`   Lint: `make lint`   Run: `make dev`
## Rules of the road
- Work from the spec in docs/factory/specs/. If no spec, stop and ask.
- One task = one branch = one PR. Keep PRs small.
- Never edit: evals/, .cursor/, .github/, CODEOWNERS, anything under crypto/ or auth/ (humans only).
- Never mark work done until `make test` and `make lint` pass; paste the output summary in the PR.
- Prefer existing patterns: see src/example/ for the reference implementation.
- If pstack is installed, use the mapped skills in `docs/factory/pstack.md` by name. For corrections use `/correct`, not `/factory-correct`. If pstack is not installed, follow the factory skills only.
