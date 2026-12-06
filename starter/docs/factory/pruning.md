# Pruning factory context

Source idea: Steve Yegge, "Software Factories: Escape from Trash Mountain" (AI Engineer, 2026). Agents write every ruling into an append-only record that nobody cleans up, and they avoid deleting text. His fix is to bring in another model and cut aggressively.

## Cadence
- Monthly, or whenever `AGENTS.md` plus `.cursor/rules/` grows past a size you choose.
- Run `/factory-prune`. It opens a deletion PR; a human reviews and merges.

## Measure
Record in the PR description: total lines in scope before and after.

## Optional: run it on a schedule
Create a Cursor automation with a scheduled trigger (for example monthly) whose instructions are "run /factory-prune". Set the repository explicitly: scheduled automations do not use a repository by default.
Unverified: whether a scheduled automation can invoke a skill that has `disable-model-invocation: true` by name. If not, paste the skill steps into the automation instructions.
