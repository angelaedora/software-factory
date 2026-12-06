# Software Factory in Cursor

Source talk: "Building your own software factory" – Eric Zakariasson (Cursor), AI Engineer workshop.
YouTube: https://www.youtube.com/watch?v=rnDm57Py54A (posted 2026-04-28, ~83 min, ~50 min of it Q&A).
Transcript: /workspace/yt/rnDm57Py54A/transcript.txt (YouTube auto-captions, so wording is approximate).
Cursor features below were checked against cursor.com/docs on 2026-11-28 unless marked UNVERIFIED.

---------------------------------------------------------------------
## 1. Talk summary
---------------------------------------------------------------------

Thesis (0:00-4:30): Most people pair-program with one agent (levels 2-3 on Dan Shapiro's autonomy ladder).
A "software factory" is the far end of that ladder: a mostly black-box ("dark factory") system where agents plan, write,
test, review and ship code and the human supplies intent, goals and accountability. Eric says Cursor is NOT there yet;
parts of the product/company run fairly autonomously. He compares it to a hardware factory: assembly lines, many people,
management and observability.

Why build one (3:14-5:00): throughput (agents run 24/7), consistent output from assembly lines, and leverage of human taste.
If agents feel "probabilistic" and random, that is a sign you need more guardrails.

What a factory needs ("primitives and patterns", 5:00-10:47):
- Codebase structure: modular, co-located code and existing usage patterns/boilerplate agents can copy ("in distribution").
- Guardrails: rules, checks, hooks. Example hook: block agents from touching encryption/auth code. Rules should
  EMERGE when you see agents go off the rails (SOP style), not be installed wholesale up front. Tests so the agent can verify itself.
- Enablers: skills, MCP, external context, an environment the agent can start itself (dev server, no human in loop).
  Example skill: "add a feature flag" so agents ship changes behind a flag.
- Checklist: runnable? accessible context (Linear/Notion/Datadog/Slack)? verifiable (unit/integration/UI tests)?

Demo (10:47-16:30): Cursor 3 (agent-first UI, no VS Code), a music-app side project he built without writing code:
AGENTS.md, Playwright e2e tests so the agent verifies its own work, Bugbot for PR review, and updated cloud agents
(each on its own VM, with computer use; agent returns a video of testing its own change).

Operating it (16:30-24:45): your job shifts worker -> manager, sync -> async.
- Scope and parallelize work (one unit of work = one agent) to avoid merge conflicts.
- Preserve "tribal knowledge" of the system; don't outsource understanding.
- Front-load context (plan or long spec) because you send agents off for longer.
- Isolation: he prefers a separate VM per agent. Worktrees share services/DB/cache, so side effects leak.
  VMs cost more and take more setup but scale to 100s-1000s of agents (Cursor probably runs "multiple thousands a day", his guess).
- Look for where a human is still copy-pasting (logs, tweets, Notion specs) and automate it. Catch agents going off-script:
  that is the flywheel for improving the factory (wrong schema naming -> rule; ugly UI -> design system).

Scaling and automations (24:45-31:00): use agents to mine your chat transcripts for repetitive tasks. Cursor internal automations he showed:
daily review (Slack+GitHub summary), read merged-PR human comments (high signal) to feed learning, "agentic code owner"
(CODEOWNERS were right ~80% of the time but blocked 20%; agent rates PR risk, approves low risk, pulls in prior authors on high risk),
and a continual-learning plugin that extracts rules/memories from transcripts. Later: you manage an agent that manages agents.

Takeaways (31:00-33:20): be clear on intent; do not outsource important decisions (safety, security, databases, payments,
auth); build tools/systems/flywheels; store context (transcripts, good artifacts); let agents be free
(Lovable "vent" Slack tool anecdote surfaced real harness problems).

Q&A highlights (33:40-1:21:30):
- Architecture quality (33:40): agents continue existing patterns, so give references; use one-off implementations then a refactor agent; expect humans to do more architectural review. "Tough problem."
- Team silos (35:30): every engineer builds their own factory/rules; cultural problem; treat factory components like code that goes through review; set up a forum/council.
- Mission-critical/brownfield (38:30): spend compute/tokens BEFORE a human gets involved; hand-written tests for critical parts, run a lot; security team's "security sentinel" automations checking specific invariants (~10 of them on PRs touching certain files); red-team; focus AI on quality and tests, not velocity. Humans stay accountable.
- Rules (40:30-45:30): a good rule is the bridge between model behavior and your intent. Example: Bugbot rule "never use foreign keys" in DB migrations (performance) because models default to adding them. For a brand-new product, use ephemeral specs/plans and let rules emerge.
- GUI/UAT (45:30-50:00): cloud agent + computer use clicks through the app and returns a video/screenshots; a Playwright/Puppeteer script is more deterministic and reviewable. Slow and token-hungry; he guessed ~$1 per turn for a heavy run (not measured).
- Prototype hand-off from PMs (53:00-57:30): hand off an interactive front-end prototype or a cloud-agent link as "intent", then rewrite; don't migrate vibe-coded prototypes.
- Brownouts/blackouts (58:00): humans stay accountable; observability, monitoring, tests; critical code possibly human-written or reviewed by 1-2 people.
- His own cadence (1:00): 5-10 cloud agents running async, ~4 repos at once; plan synchronously, execute asynchronously.
- Maintaining the factory (1:02): "somewhat unsolved". Keep a checked-in folder describing how things should work (markdown/rules), plus a council deciding what goes in.
- Linear/Slack (1:08): Linear ticket -> cloud agent; stale feature flag (100% for 2 weeks) auto-creates a ticket -> agent removes flag; Slack posts triaged by an agent/automation, duplicates checked, easy fixes started. Costly, he wouldn't recommend for everyone.
- Local execution (1:11): Cursor "worker": `agent worker start` runs the same orchestration on any machine (Mac mini, cloud VM) while still using Cursor's harness and frontier/Composer models. Computer use still early access at the time.
- Org (1:15): no strict Scrum; monthly goals; extreme individual ownership; structure by domain.
- Stuck agents (1:20): instrumentation for "ran X hours, touched no files, looping" is on Cursor's side.

Caveats on the talk itself: vendor talk by a Cursor engineer; anecdotal; few measured numbers (the figures above are his estimates);
it is a set of principles and war stories, not a step-by-step setup. The how-to below is MY mapping from the talk to current Cursor docs.

---------------------------------------------------------------------
## 2. Mapping: talk idea -> Cursor feature (verified)
---------------------------------------------------------------------

| Talk idea | Cursor feature | Status |
|---|---|---|
| Rules that emerge, SOP for agents | Project rules `.cursor/rules/*.mdc` (frontmatter: description, globs, alwaysApply); `AGENTS.md` (nested supported) | verified |
| Enablers / reusable procedures | Skills: `.cursor/skills/<name>/SKILL.md` (frontmatter name, description, paths, disable-model-invocation); also `.agents/skills/` | verified |
| "Commands" | Docs now steer slash commands -> skills (`/migrate-to-skills`). `.cursor/commands/` path | UNVERIFIED (not on fetched pages) |
| Guardrail hooks | `.cursor/hooks.json`, hooks incl. beforeShellExecution, beforeReadFile, preToolUse, afterFileEdit, subagentStart, stop; `failClosed`, `matcher`, `loop_limit`; exit code 2 = deny | verified |
| Verifier / reviewer roles | Subagents `.cursor/agents/*.md` (name, description, model, readonly, is_background) | verified |
| Plan before build | Plan Mode (Shift+Tab; save plan to workspace); CLI `--plan` / `--mode plan` | verified |
| Isolated parallel work (light) | Worktrees: Agents Window, `/worktree`, `/best-of-n`, `.cursor/worktrees.json`, CLI `-w/--worktree` | verified |
| Isolated parallel work (strong) | Cloud Agents: isolated VM per agent, `.cursor/environment.json`, secrets, outbound domain restriction, computer use, artifacts | verified |
| Run on your own box | `agent worker start` (Self-Hosted Machines), flags `--pool`, `--computer-use`, `--worker-dir` | verified |
| Headless / CI | `agent -p`, `--output-format`, `--force`, `--sandbox enabled|disabled`, `--trust`, permissions in `.cursor/cli.json` | verified |
| Automated review | Bugbot (`.cursor/BUGBOT.md`, `.cursor/config/bugbot.yaml`, `cursor review` / `bugbot run`, GitHub check `Cursor Bugbot`, Autofix, learned rules) | verified |
| Risk-based approval | Automations: "PR Routing & Approval" can route PRs and approve low-risk ones; Security Review | verified (existence) |
| Automations from events | Automations: cron, PR opened/pushed/merged, Slack, Linear, webhooks; `/automate` skill | verified |
| Ticket -> agent | Linear integration (assign issue to Cursor / `@Cursor`), Slack `@cursor`, GitHub `@cursor` on PR/issue | verified |
| Agent waits for CI / reviews | Cloud agent Subscriptions (`/subscribe`), auto-fix CI failures (GitHub Actions, Teams/Enterprise) | verified |
| Continual learning | Talk: a "continual learning" plugin from the marketplace. Bugbot "Automatically Learn Rules" switch exists in docs | plugin name UNVERIFIED; Bugbot switch verified |
| MCP context (Linear, Datadog, Slack) | `.cursor/mcp.json` / `~/.cursor/mcp.json`; HTTP MCP recommended for cloud agents | verified |
| Plan requirement | Cloud Agents need Premium+/Teams/Enterprise; Free and Plus don't include them | verified |

---------------------------------------------------------------------
## 3. Setup guide (step by step)
---------------------------------------------------------------------

Principle from the talk: build the factory in layers and let rules emerge from agent failures. Don't start with 40 rules.

### Step 0 - Decide your target level and blast radius
- Start at "level 3-4": agents write most code, you review PRs and watch traces. Not a dark factory.
- Write down the protected zones (for you: crypto code, auth, key handling, CI config, `.cursor/`).
  The talk's rule: humans decide security/auth/db/payments. Everything below enforces that.

### Step 1 - Make the repo agent-friendly (primitives)
1. Add `AGENTS.md` at the root (short: how to build, test, lint, run; where things live; do/don't). Add nested `AGENTS.md` in sub-areas.
2. Make "start the project" a one-liner agents already know: `package.json` start script / `make dev` / `just dev`.
   Talk (12:00): standard files = "in distribution", so the agent just finds them.
3. Keep reference implementations ("golden examples") the agent can copy; link them in AGENTS.md.
4. Add `docs/factory/` (specs, conventions, architecture notes, factory README). The talk's answer to "how do I keep a map of the factory": a checked-in folder + a small council that owns it.

### Step 2 - Make work verifiable (the part the talk says people under-invest in)
1. One command for each: unit tests, integration tests, lint, typecheck (document in AGENTS.md).
2. For UI: a Playwright e2e suite agents can run (the talk's demo did exactly this).
3. Add a `stop` hook that blocks "done" unless tests pass (example in section 4). Use `loop_limit` so it can't spin forever.
4. Keep acceptance tests/evaluators OUTSIDE what the agent may edit (see Guardrails).

### Step 3 - Guardrails first, before you scale
1. `.cursor/hooks.json` with `failClosed: true` for: protected-path writes, secret file reads, risky shell commands.
2. CLI permissions in `.cursor/cli.json`: deny `Read(.env*)`, `Write(**/*.pem)`, `Shell(rm)`, etc. Deny beats allow.
3. `.cursorignore` for files the agent should never see.
4. Server side: branch protection + CODEOWNERS on `.cursor/**`, `.github/**`, protected code, and the tests/evals directory.

### Step 4 - Skills and subagents (enablers)
1. Skills in `.cursor/skills/`: `factory-spec`, `factory-implement`, `factory-verify`, `factory-ship` (examples below). Use `disable-model-invocation: true` for ones that should only run when you type `/name`.
2. Subagents in `.cursor/agents/`: `verifier` (readonly) and `security-auditor` (readonly). Independent verification is the stated use case in the docs.
3. MCP: add Linear/Notion/Datadog/Slack via `.cursor/mcp.json` or Customize so humans stop copy-pasting context (talk, 22:00). Prefer HTTP MCP for cloud agents so credentials never sit in the VM.
4. Add a feature-flag skill (talk example) if you use flags: agents merge behind a flag, you flip it.
5. Recommended companion: install [pstack](https://github.com/cursor/plugins/tree/main/pstack) (Lauren Tan, MIT). In a Cursor chat the command from pstack's README and setup guide is:

```text
/add-plugin pstack
```

Sources: https://github.com/cursor/plugins/blob/main/pstack/README.md and https://github.com/cursor/plugins/blob/main/pstack/docs/guide/01-setup.md (not run from this repo). Then `/setup-pstack` once, and `/poteto-mode` when the work needs rigor. In a real project, accept the `/create-verification-skill` offer (`/factory-verify` stays the default gate; the offer is expected because it is not a `verify-*` harness). Use `/maintain-verification-skill` to keep the feature map current; it can sit in the weekly maintenance loop. The factory-to-pstack mapping is in `docs/factory/pstack.md`. If `/add-plugin` is not available, use the factory skills only; `/factory-correct` is the fallback for corrections. When pstack is installed, use `/correct` (not `/factory-correct`) and keep the rule table in `docs/factory/enforcement-table.md`.

### Step 5 - Pick isolation level for parallel agents
- Local, cheap: worktrees. Use `agent -w <name>` or `/worktree`. Put dependency/DB setup in `.cursor/worktrees.json`. Caveat from the talk: shared DB/cache/services leak side effects.
- Strong: Cloud Agents (isolated VM each). Configure the environment (`.cursor/environment.json` + install script, secrets as Runtime Secrets, restrict outbound domains). Review changes to environment.json like CI config (docs say so).
- Your own hardware / private network: `agent worker start` (add `--computer-use` if you want UI verification). Worker needs outbound HTTPS only.

### Step 6 - Wire the pipeline (spec -> plan -> implement -> verify -> PR -> review -> merge)
See section 5 (and the BPMN diagram in `index.html`). Start by running it manually in the IDE/CLI for 1-2 weeks, then automate stages one at a time. Maintenance loops are a separate scheduled process after merge.

### Step 7 - Review layer
1. Turn on Bugbot for the repo; commit `.cursor/BUGBOT.md` (rules like the talk's "no foreign keys" example, plus your crypto rules) and optionally `.cursor/config/bugbot.yaml`.
2. Require the `Cursor Bugbot` GitHub check in branch protection. Note: findings default to `neutral`, so requiring the check does not block merge on findings unless fail-on-unresolved is enabled for your org.
3. Optional: Security Review automation for sensitive paths; "PR Routing & Approval" only after an observe period (and exclude protected paths).

### Step 8 - Automations (talk 24:45-31:00)
Start with low-risk, read-mostly ones: daily summary, stale feature flag cleanup, Slack triage, "learn from merged PR comments". Use `/automate` to create them. Give service-account automations least privilege.

### Step 9 - Close the learning loop
- Weekly: ask an agent to mine your chat transcripts/PR comments for repeated corrections and propose rules/skills (the talk does this live at 24:45; Cursor has `/create-rule`, `/create-skill`). Humans approve rule changes via PR.
- Bugbot learned rules: review them periodically.

### Step 10 - Observe and scale
Track: runs that touched no files, loops, CI failure rates, revert rate, review comments per PR. Move from 3 -> 5 -> 10 agents only when review and verification keep up. Talk: you'll hit the limit of understanding what each agent did, so aggregate status upward.

---------------------------------------------------------------------
## 4. Starter files
---------------------------------------------------------------------

### Repo layout
```
.
├── AGENTS.md
├── CODEOWNERS                       # (or .github/CODEOWNERS) protect factory + evals
├── docs/factory/                    # specs, plans, promises, readiness, loops, registry, scorecard
├── evals/                           # acceptance tests (agents cannot edit)
│   └── holdout/                     # hidden from agents
├── .cursorignore                    # includes evals/holdout/
├── .github/
│   ├── pull_request_template.md     # Summary, Owner, Before, After, Evidence
│   └── workflows/                   # pr-diagram-check, agent-pr-evidence, outer-loop
├── oxlint.config.example.ts
├── scripts/factory-scorecard.sh
└── .cursor/
    ├── hooks.json
    ├── hooks/                       # guard-shell, guard-read, guard-write, guard-holdout, require-tests, lib/log-hit.sh
    ├── rules/                       # factory-core, crypto-boundary, corrections-become-checks, pstack-companion, pr-description, pr-provenance
    ├── skills/                      # see "Also in the starter pack" below
    ├── agents/                      # verifier, security-auditor, user-tester
    ├── BUGBOT.md
    ├── config/bugbot.yaml
    ├── cli.json
    ├── environment.json             # optional
    ├── worktrees.json
    └── worktree-setup.sh
```

### AGENTS.md
```md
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
```

### .cursor/rules/factory-core.mdc
```md
---
description: Core workflow rules for agent work in this repo
alwaysApply: true
---
- Follow spec -> plan -> implement -> verify -> PR. Do not skip verify.
- Put new behavior behind a feature flag when the repo has a flag system.
- If you are blocked by a protected path, stop and report; do not work around the guard.
```

### .cursor/rules/crypto-boundary.mdc
```md
---
description: Rules for code in the crypto boundary
globs: crypto/**, **/*openssl*
alwaysApply: false
---
- Agents may propose changes as a patch description only; humans write or review every line here.
- Do not change algorithm selection, key handling, entropy, or self-test code.
```

### .cursor/hooks.json
```json
{
  "version": 1,
  "hooks": {
    "beforeShellExecution": [
      { "command": ".cursor/hooks/guard-shell.sh", "failClosed": true, "timeout": 10 },
      { "command": ".cursor/hooks/guard-holdout.sh", "failClosed": true, "timeout": 10 }
    ],
    "beforeReadFile": [
      { "command": ".cursor/hooks/guard-read.sh", "failClosed": true, "timeout": 10 },
      { "command": ".cursor/hooks/guard-holdout.sh", "failClosed": true, "timeout": 10 }
    ],
    "preToolUse": [
      { "command": ".cursor/hooks/guard-write.sh", "matcher": "Write", "failClosed": true, "timeout": 10 }
    ],
    "stop": [
      { "command": ".cursor/hooks/require-tests.sh", "loop_limit": 3 }
    ]
  }
}
```

### .cursor/hooks/guard-shell.sh   (input has `command`; output permission allow|deny|ask)
```bash
#!/bin/bash
input=$(cat)
cmd=$(printf '%s' "$input" | jq -r '.command // ""')
if printf '%s' "$cmd" | grep -Eq '(^|[;&| ])(rm -rf|git push --force|git push -f|curl .*\| *(sh|bash)|chmod -R 777)'; then
  echo '{"permission":"deny","user_message":"Blocked risky command","agent_message":"This command is blocked by factory policy. Propose it to a human instead."}'
  exit 0
fi
echo '{"permission":"allow"}'
```

### .cursor/hooks/guard-read.sh   (input has `file_path`)
```bash
#!/bin/bash
input=$(cat)
p=$(printf '%s' "$input" | jq -r '.file_path // ""')
case "$p" in
  *.env|*.env.*|*.pem|*id_rsa*|*credentials*) echo '{"permission":"deny","user_message":"Secret file blocked"}' ;;
  *) echo '{"permission":"allow"}' ;;
esac
```

### .cursor/hooks/guard-write.sh
NOTE: the exact `tool_input` shape for the Write tool is UNVERIFIED, so this scans the raw JSON for protected paths (over-blocks rather than under-blocks).
```bash
#!/bin/bash
input=$(cat)
if printf '%s' "$input" | grep -Eq '(/|"|^)(evals/|\.cursor/|\.github/|crypto/|auth/|CODEOWNERS)'; then
  echo '{"permission":"deny","user_message":"Protected path","agent_message":"Edits to protected paths are human-only. Describe the change you need in the PR instead."}'
  exit 0
fi
echo '{"permission":"allow"}'
```

### .cursor/hooks/require-tests.sh   (stop hook: followup_message re-prompts the agent)
```bash
#!/bin/bash
cat >/dev/null
if ! make test >/tmp/factory-test.log 2>&1; then
  echo '{"followup_message":"Tests are failing (see /tmp/factory-test.log). Fix them before finishing."}'
else
  echo '{}'
fi
```
(Hooks fail OPEN by default unless `failClosed: true`; only permission hooks block on invalid JSON. `chmod +x` each script. Needs `jq`.)

On deny, `guard-read`, `guard-shell`, `guard-write` and `guard-holdout` call `.cursor/hooks/lib/log-hit.sh`, which appends a line to `.cursor/logs/guard-hits.jsonl` (git-ignored). `guard-holdout.sh` blocks reads of `evals/holdout/` on both `beforeReadFile` and `beforeShellExecution`.

### .cursor/skills/factory-spec/SKILL.md
```md
---
name: factory-spec
description: Turn a request or ticket into a reviewable spec in docs/factory/specs/. Use before any implementation.
disable-model-invocation: true
---
# Write a spec
1. Restate the intent in 3 sentences. List non-goals.
2. List acceptance criteria as testable statements (these become tests in evals/ or tests/).
3. List touched areas and any protected paths involved. If protected paths are involved, mark "HUMAN REQUIRED".
4. Save to docs/factory/specs/<yyyy-mm-dd>-<slug>.md and stop for human approval.
```

### .cursor/skills/factory-implement/SKILL.md
```md
---
name: factory-implement
description: Implement an approved spec on a branch with tests, then open a PR.
disable-model-invocation: true
---
# Implement
1. Read the approved spec and the saved plan. Do not expand scope.
2. Write/adjust tests first for each acceptance criterion.
3. Implement in small commits. Run `make test` and `make lint`.
4. Open a PR using the template; include test output and any risks.
```

### .cursor/agents/verifier.md
```md
---
name: verifier
description: Independent verifier. Use after implementation to check the work against the spec and run tests.
model: inherit
readonly: true
---
You verify completed work. Read the spec in docs/factory/specs/. Run the tests. Report PASS/FAIL per acceptance criterion,
what you could not verify, and any scope creep. Do not edit files.
```

### .cursor/agents/security-auditor.md
```md
---
name: security-auditor
description: Security reviewer for auth, crypto, secrets, input handling. Use on PRs touching sensitive areas.
model: inherit
readonly: true
---
Review the diff for injection, authz bypass, secret exposure, unsafe crypto use, and changes to protected paths.
Report findings by severity. Do not edit files.
```

### .cursor/BUGBOT.md
```md
- Flag any change under crypto/, auth/ unless the PR description says "HUMAN-REVIEWED".
- Flag edits to evals/, .cursor/, .github/ made in the same PR as feature code.
- Flag disabled/weakened tests or removed assertions.
```

### .cursor/config/bugbot.yaml  (Bugbot reads this from the PR BASE branch, so a PR can't change its own review settings)
```yaml
version: 1
triggers:
  drafts: false
  frequency: everyPush
review:
  effort: high
prSummary:
  mode: comment
  riskScore: true
autofix:
  mode: newBranch   # can lower, never raise, the dashboard setting
```

### .cursor/cli.json  (project CLI permissions; deny wins)
```json
{
  "permissions": {
    "allow": ["Shell(make)", "Shell(git)", "Read(**/*.md)"],
    "deny": ["Read(.env*)", "Write(**/*.pem)", "Write(evals/**)", "Write(.cursor/**)", "Shell(rm)"]
  }
}
```


### Also in the starter pack

These were added from later talks. They live under `starter/`. Copy what you need.

Skills
- `/factory-plan` — turn an approved spec into a saved plan and stop for human approval. Small tasks can skip a plan.
- `/factory-verify` — run the `verifier` and black-box `user-tester` subagents and paste the combined table into the PR's `## Evidence` section.
- `/factory-promises` — propose the smallest check for each product promise in `docs/factory/promises.md` that has no check yet. One PR per promise.
- `/factory-readiness` — audit the repo against an eight-pillar checklist and write a PASS/FAIL report. Do not make the fixes in that run.
- `/factory-correct` — fallback for the corrections loop when pstack is not installed (vendored from Lauren Tan's pstack `correct` skill, MIT). When pstack is installed, use `/correct` instead. Either way, keep the rule table in `docs/factory/enforcement-table.md`.
- `/factory-prune` — find stale or contradicted agent instructions and open a deletion PR for a human to review.
- `/factory-skill-improver` — improve one named skill from recent PR feedback. Opens a PR; never edits itself or merges.
- `/feature-flag` — ship new behavior behind a flag that defaults off, with tests for both states. Do not invent a flag system or flip flags in production.
- `/factory-flag-cleanup` — remove fully rolled-out flags from a list a human provides, one PR per flag, capped per run.
- `/guardrail-review` — read guard hit logs against the registry and propose retiring unused guards. A human removes hooks.
- `/pr-before-after` — write short Before and After Mermaid diagrams for the PR description.

Rules and PR checks
- `corrections-become-checks.mdc` — always apply: when a human corrects you, add a check, and record it in the enforcement table.
- `pr-description.mdc` and `pr-provenance.mdc` — agent PRs use the template: Summary, Owner, Before, After, Evidence.
- `.github/workflows/pr-diagram-check.yml` fails agent PRs (the `agent-written` label or a `factory/*` branch) that are missing filled Mermaid diagrams.
- `.github/workflows/agent-pr-evidence.yml` fails labelled PRs that are missing `Owner:` or `## Evidence`.

Loops, evals and other docs
- `.github/workflows/outer-loop.yml` runs expensive checks (`make test-deep`) once per ready PR. Cheap checks stay on the inner `stop` hook.
- `docs/factory/maintenance-loops.md` — weekly, capped maintenance (starting with flag cleanup).
- `docs/factory/skill-improvement-loop.md` — optional scheduled skill updates through git.
- `docs/factory/check-loops.md` — inner, outer and meta check loops.
- `docs/factory/scorecard.md` and `scripts/factory-scorecard.sh` — outcomes (defect rate, time to recovery), not PR counts.
- `docs/factory/anti-slop-lint.md` and `oxlint.config.example.ts` — pointers to ready-made lint rulesets; add them to `make lint`.
- `docs/factory/worktrees.md`, `.cursor/worktrees.json` and `worktree-setup.sh` — automatic setup for parallel worktrees. The setup script copies `.env.example`, never the real `.env`.
- `evals/holdout/` plus `.cursorignore` and `guard-holdout.sh` — acceptance tests agents must not read. Humans write and run them.
- `docs/factory/guardrails.md` — registry of guards, with a retire condition for each.

### Headless runs (CLI)
```bash
# plan only, in an isolated worktree
agent -p --plan -w feat-123 "Plan docs/factory/specs/2026-11-28-foo.md"
# implement; print mode rejects anything needing approval unless --force
agent -p --sandbox enabled -w feat-123 --output-format json "/factory-implement docs/factory/specs/2026-11-28-foo.md"
```
Notes: `--force`/`--yolo` runs everything not denied; avoid it in CI unless the environment itself is disposable. Slash-skill invocation in `-p` mode is UNVERIFIED, so if it doesn't expand, paste the skill text into the prompt.

---------------------------------------------------------------------
## 5. Minimal pipeline with human gates
---------------------------------------------------------------------

| # | Stage | Who/what | Cursor mechanism | Gate |
|---|---|---|---|---|
| 1 | Spec | Human + agent | `/factory-spec`, Plan Mode questions | HUMAN approves spec (G1) |
| 2 | Plan | Planner agent | `/factory-plan` writes a saved plan to `docs/factory/plans/` and stops; small tasks can skip a plan | Human approves the plan for scope/protected paths (G2) |
| 3 | Implement | Agent(s), isolated | Worktree or Cloud Agent per spec; optionally `/feature-flag` (defaults off) when the repo has a flag system | Hooks + permissions enforce boundaries, including the `stop` hook that requires `make test` (automatic) |
| 4 | Verify | `verifier` + black-box `user-tester`; holdout hook | `/factory-verify`: verifier (tests and code vs criteria) and user-tester (uses a project `verify-*` skill when present), both against the approved validation contract; `guard-holdout` keeps `evals/holdout/` hidden | A criterion passes only if every named validator passes it |
| 5 | Correct (on fail) | Builder, corrections loop | `/correct` if pstack is installed, otherwise `/factory-correct`; write the check to `docs/factory/enforcement-table.md`, then re-implement | Do not edit the contract to make it pass |
| 6 | Pull request | Builder agent | PR template: Summary, Owner, Before/After Mermaid, Evidence (`/pr-before-after` for the diagrams) | Template sections filled in |
| 7 | CI | GitHub Actions | `pr-diagram-check`, `agent-pr-evidence` (Owner and Evidence on `agent-written` PRs), `outer-loop` (`make test-deep` when defined) | Required checks green (automatic) |
| 8 | Review | Bugbot + security subagent/Security Review + human | Bugbot check, `.cursor/BUGBOT.md`, CODEOWNERS | HUMAN approval for protected paths and anything above low risk (G3) |
| 9 | Merge | Human | Squash merge; branch protection (required checks + CODEOWNERS) | Merge by human (G4). Optionally a human also flips a feature flag after merge (G5). |
| 10 | Maintenance | Scheduled agent; human reviews diffs | Separate recurring loop, not a step on every PR: `/factory-flag-cleanup` (weekly), `/factory-prune` (for example monthly), `/factory-skill-improver`, `/guardrail-review` (hit log), the outcome scorecard, and `/maintain-verification-skill` when a `verify-*` skill exists | Human reviews each maintenance PR; cap the number of diffs per run (G6) |

Suggested rollout (my recommendation, not from the talk): run approvals/automations in observe-only mode first, on one repo, with a spend limit (cloud agents prompt you to set one).

---------------------------------------------------------------------
## 6. Guardrails (controls view)
---------------------------------------------------------------------

Separation of duties
- The agent that writes code must not control: its own hooks, its tests/evals, CI config, review config, permissions.
  Enforce with BOTH (a) hooks/CLI deny rules (best effort, client side) and (b) server-side branch protection + CODEOWNERS (the real boundary).
- Bugbot reads `.cursor/config/bugbot.yaml` from the PR base branch, so a PR cannot loosen its own review (docs). Use CODEOWNERS to control who can change that file.
- Changes to `.cursor/environment.json` can add repos to every agent's git credentials; review like CI config (docs).

Least privilege
- CLI permissions (`Shell`, `Read`, `Write`, `WebFetch`, `Mcp`) with deny > allow; print mode without `--force` rejects actions needing approval; `--sandbox enabled` for command execution.
- Cloud agents: restrict outbound domains, use Runtime Secrets (redacted from tool output/transcripts/commits) rather than plain env vars, prefer HTTP MCP (credentials proxied, not in the VM), OIDC short-lived tokens instead of long-lived keys.
- Service-account automations: dedicated account, minimal repo scope; automation audit log is Enterprise-only.

Approval gates and fail-closed
- Hooks fail open on crash/timeout unless `failClosed: true`. Set it on every security hook. Exit code 2 = deny.
- Cursor's own docs call run modes/auto-review "best-effort guardrails rather than a hard security boundary". Treat them as seatbelts, not as the vault.
- "Disable CLI headless mode" is a usage policy, not a security boundary (docs).

Audit and evidence (the part you'll like)
- Cloud agents sign commits (HSM-backed Ed25519; Verified on GitHub) and author as Cursor Agent with Co-authored-by; use that to make agent output attributable.
- Cloud agent artifacts (video/screenshots/logs) and transcripts give evidence of verification. `CURSOR_TRANSCRIPT_PATH` is available to hooks, so an `afterAgentResponse`/`stop` hook can append to an audit log.
- Make the audit log append-only and outside the agent's write scope (ship it to a remote log or a root-owned path). UNVERIFIED as a Cursor feature; this is a design recommendation.
- Cloud agents: hooks don't run during read-only exploratory turns and user-level hooks (`~/.cursor/hooks.json`) aren't available there; keep policy in the repo's `.cursor/hooks.json` and in server-side controls.

Mapping to Google "Harnesses That Improve Themselves" lessons you read earlier: gate each factory change (one rule/skill at a time), keep graders read-only, treat memory/rules as untrusted input from agents, and don't let the factory raise its own permissions.

---------------------------------------------------------------------
## 7. Caveats / open questions
---------------------------------------------------------------------
- Talk is a vendor perspective with few measured numbers; Cursor itself says it isn't a full factory yet.
- Cost: cloud agents, computer use and always-on automations consume plan usage; cloud agents need Premium+/Teams/Enterprise. Check your plan.
- Cursor UI names shift fast (Cursor 3, Agents Window; docs mention Cursor 3.5). Re-verify before relying on a UI path.
- Architecture quality over time is unsolved (asked in Q&A, no real answer). Needs human architectural review and refactor agents.
- Team consistency is a culture problem, not a tooling one.
- Hooks are client-side; a malicious/compromised workspace or a user with edit rights can change them. Back them with server-side controls.
- Bugbot findings default to `neutral` checks (don't block merges by default).
- UNVERIFIED items: `.cursor/commands/`, marketplace "continual learning" plugin name/behavior, Write tool `tool_input` shape for hooks, skill slash-invocation inside `agent -p`, Cursor Computer Use on self-hosted at GA, exact cost per run.

Sources (docs, fetched 2026-11-28): /docs/context/rules, /docs/hooks, /docs/skills, /docs/subagents, /docs/cli/headless, /docs/cli/reference/parameters, /docs/cli/reference/permissions, /docs/configuration/worktrees, /docs/cloud-agent (+ /setup, /capabilities, /security-network, /automations, /self-hosted), /docs/bugbot, /docs/integrations/linear, /docs/mcp, /docs/agent/security, /docs/agent/planning.
