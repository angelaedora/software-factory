# Skill improvement loop

Source idea: Suraj Gupta, "Building Self-Improving Agent Software Factories" (AI Engineer, 2026). Skills go stale as the code and models change. An outer-loop agent reads how a skill performed and what humans said, and proposes an edit.

## Feedback sources
- Review comments on PRs that used the skill.
- Reverted PRs (strong negative signal).
- Thumbs up/down or notes you keep in `docs/factory/skill-feedback/<skill>.md` (optional, free text, one line per note).

## Why changes go through git
Every skill change is a PR on `skill-update/<name>`: reviewable, attributable, and revertible. The improver never edits itself and never merges.

## Optional: weekly automation
Create a Cursor automation with a cron schedule (for example Monday 09:00) and instructions "run /factory-skill-improver for <skill>". Set the repository explicitly; scheduled automations need one to make code changes (https://cursor.com/docs/cloud-agent/automations). Rotate the skill name or run one automation per skill.
Unverified: invoking a `disable-model-invocation` skill by name from automation instructions; if it doesn't work, paste the skill steps into the instructions.
