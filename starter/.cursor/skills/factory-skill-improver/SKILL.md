---
name: factory-skill-improver
description: Improve one named skill from how it performed in recent PRs and human feedback, and propose the edit as a PR.
disable-model-invocation: true
---
# Improve one skill

Input: one skill name under `.cursor/skills/`. One skill per run.

1. Refuse if the name is `factory-skill-improver`. This skill never edits itself.
2. Read the skill's `SKILL.md`.
3. Collect feedback from the last 30 days with `gh`: PRs whose body or branch mentions the skill, their review comments, PRs that were reverted, and any notes in `docs/factory/skill-feedback/<name>.md` if it exists.
   Example: `gh pr list --state all --search "<name> in:body" --json number,title,state,url`, then `gh pr view <n> --comments`.
4. Group feedback into repeated problems. Ignore one-off comments.
5. Propose the smallest edit to `SKILL.md` that addresses the top one to three problems. Quote the feedback behind each change.
6. Commit on branch `skill-update/<name>` and open a PR for a human to review. Never merge it.
