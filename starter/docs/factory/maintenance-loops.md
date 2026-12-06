# Maintenance loops

Source idea: "Building Blocks for Uber's Software Factory" (AI Engineer, 2026). Uber runs maintenance as skills on a schedule: managed in one place, run when CI is quiet, and capped so humans aren't flooded.

## Loop shape
- **One place:** each loop is a skill in `.cursor/skills/` plus one automation. List them below.
- **When:** Sunday, when CI is free.
- **Cap:** at most N diffs per run (start with 5) so Monday's review queue stays small.
- **Feedback:** record each diff as landed or rejected (and why) in the run summary; feed rejections back into the skill.

## Loops
| Loop | Skill | Schedule | Cap | Input |
|---|---|---|---|---|
| Stale feature flags | `/factory-flag-cleanup` | Sun 02:00 | 5 PRs | list of rolled-out flags from a human or ticket |

## Set up the automation
Create a Cursor automation with a cron trigger (`0 2 * * 0`), the repository set, and instructions "run /factory-flag-cleanup with cap 5 for flags: <list or ticket query>". See https://cursor.com/docs/cloud-agent/automations.
Unverified: invoking a `disable-model-invocation` skill by name from automation instructions; if it doesn't work, paste the skill steps into the instructions.
