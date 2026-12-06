# pstack (optional)

pstack is Lauren Tan's (poteto's) skill pack for Cursor: https://github.com/cursor/plugins/tree/main/pstack (MIT, Copyright (c) 2026 Lauren Tan).

## What this repo vendors
Only `correct`, as `.cursor/skills/factory-correct/` (renamed so it can't clash with a global install; licence kept next to it). It is one self-contained file with no dependencies on the rest of pstack.

## What it doesn't, and why
| Skill | What it does | Why not vendored |
|---|---|---|
| `no-prose` | Audits agent-facing prose and replaces rules that code, types, lints or tests can enforce | Depends on pstack's `principle-encode-lessons-in-structure` skill and its eval playbook; a partial copy would break |
| `principle-encode-lessons-in-structure` | When you write the same instruction twice, encode it in structure | Part of pstack's principle set |
| `setup-pstack` | Configures model choices for pstack itself | Only useful with the full pack |

## Install the full pack
In Cursor: `/add-plugin pstack`. Then:
- `/correct` (or this repo's `/factory-correct`) after repeated corrections.
- `/no-prose` periodically on `AGENTS.md` and `.cursor/rules/` to cut prose that a check now enforces.
Unverified: `/add-plugin pstack` is the install command shown in pstack's listing; not run from this repo.
