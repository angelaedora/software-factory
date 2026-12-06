# The `agent-written` label

Source idea: Addy Osmani and Manish Kapoor, "How Anthropic Merges 30,000 Code Changes a Day" (AI Engineer, 2026): at that volume, every change needs a human who owns it and evidence that it works, and you need to be able to tell agent changes apart.

## Why
- Auditability: filter agent PRs for review load, defect rate and reverts (`is:pr label:agent-written`).
- Accountability: every agent PR names a human `Owner:`.
- Evidence: reviewers see test output and UI proof without re-running it.

## Set up once per repo
```bash
gh label create agent-written --color F9C6D8 --description "Opened by an agent; needs Owner and Evidence"
```

## Enforcement
`.github/workflows/agent-pr-evidence.yml` fails labelled PRs whose body lacks `## Evidence` or an `Owner:` line.

## Optional: route by label
A Cursor automation can use the "pull request label changed" trigger to start an agent (for example a reviewer) when `agent-written` is added. See https://cursor.com/docs/cloud-agent/automations.
