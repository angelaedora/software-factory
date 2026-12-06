---
name: factory-prune
description: Find stale, duplicate or contradicted agent instructions and notes, and open a deletion PR for a human to review.
disable-model-invocation: true
---
# Prune factory context

Agents append to instructions and notes but rarely delete. Old rulings pile up and contradict newer ones. This skill removes them.

## Scope
`AGENTS.md`, `.cursor/rules/*.mdc`, `.cursor/skills/*/SKILL.md`, and `docs/factory/**/*.md` (skip `docs/factory/specs/` and `docs/factory/plans/`, which are records).

## Steps
1. Inventory every instruction or note in scope. For each, record: file, line, claim.
2. Label each one:
   - keep: still true and still needed
   - stale: refers to code, tools or paths that no longer exist (check with search)
   - duplicate: says the same as another item (keep the clearest one)
   - contradicted: a newer item or the code says otherwise
3. Never delete an item that a hook, lint, test or CI step enforces. List those as keep.
4. Prefer deleting over rewording. Do not add new rules in this PR.
5. Open one PR titled `prune: <scope>` with the deletions, and a table in the description: item, label, evidence (search result, newer rule, or commit).
6. For a second opinion, ask a fresh subagent to review the table before opening the PR.
