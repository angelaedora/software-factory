# pstack (recommended companion)

pstack is Lauren Tan's (poteto's) skill pack for Cursor: https://github.com/cursor/plugins/tree/main/pstack (MIT, Copyright (c) 2026 Lauren Tan). This factory recommends it as a companion plugin: factory skills stay the repo workflow (spec → plan → implement → verify → PR, plus the starter's hooks and checks); pstack skills supply the engineering method.

Checked against pstack **0.15.51** (plugin.json), latest pstack change [aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb](https://github.com/cursor/plugins/commit/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb) (4 December 2026).

## Install

In a Cursor chat, the command shown in pstack's own README and setup guide is:

```text
/add-plugin pstack
```

Sources (quoted verbatim, not run from this repo):

- https://github.com/cursor/plugins/blob/main/pstack/README.md (section "install")
- https://github.com/cursor/plugins/blob/main/pstack/docs/guide/01-setup.md (section "Install the plugin")
- Listing: https://cursor.com/marketplace/cursor/pstack

Then run `/setup-pstack` once to pick models, and use `/poteto-mode` when the work needs rigor.

During `/setup-pstack` in a real project (one with an app), accept the `/create-verification-skill` offer. The starter has no app, and `/factory-verify` is a gate, not a `verify-*` skill, so setup will not treat it as a harness already present — that is expected, not duplication. Generate `verify-<app>` once after you adopt the starter in a real repo. Use `/maintain-verification-skill` to keep that skill's feature map current; it can run alongside the weekly maintenance loop (`docs/factory/maintenance-loops.md`, `/factory-flag-cleanup`) if you use that loop. The formal-verification offer (`/create-formal-verification-skill`) is optional.


### If `/add-plugin` is not available

On a setup without Cursor plugin support (an older build, a headless run that cannot install plugins, or another harness), do not invent pstack skill names. Use the factory skills only. `/factory-correct` is the fallback for the corrections loop. The rest of pstack is not vendored here.

Claude Code, from the same pstack README: `/plugin marketplace add cursor/plugins`, then `/plugin install pstack@cursor-plugins`.

## One path for corrections

When pstack is installed, use `/correct`. Keep the rule table in `docs/factory/enforcement-table.md` (always-apply rule `corrections-become-checks.mdc`). Do not also run `/factory-correct`.

`/factory-correct` is only the fallback when pstack is not installed. It is a vendored copy of pstack's `correct` skill, renamed so it cannot clash, with a leading deferral to `/correct` and the table path above.

## What this repo vendors

Only `correct`, as `.cursor/skills/factory-correct/`, so the corrections loop still works without the plugin. Hooks, CI checks and scripts do not depend on any other pstack skill, so they are not copied. Licence: `factory-correct/LICENSE-pstack.txt`.

The `correct` skill body was unchanged from e5136d82418d2db3165ea1050d17577cd618cc05 through 0.15.51 at aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb.

## Mapping: factory stage → pstack skill

Use these together. Factory skills write the repo artifacts and honor the gates; pstack skills do the rigorous method. If pstack is missing, skip the pstack column.

| Factory stage or skill | pstack skill(s) to use when installed | How they complement |
|---|---|---|
| Start of a non-trivial task | `/poteto-mode` (after `/setup-pstack` once) | poteto-mode routes the method; the factory pipeline is still spec → plan → implement → verify → PR |
| `/factory-spec` | `/sharpen`, `/reframe`, `/architect` | Shape the request; factory-spec writes the approved spec under `docs/factory/specs/` |
| `/factory-plan` | `/architect` | architect sketches types and structure; factory-plan writes the saved plan and stops for human approval. pstack does not treat planning as a default |
| `/factory-implement` | `/tdd`, `/poteto-mode` | factory-implement is the repo workflow (tests first, small commits, PR); tdd and poteto-mode are the method |
| `/factory-verify`, `verifier`, `user-tester` | `/create-verification-skill`, `/maintain-verification-skill`, `/principle-prove-it-works` | Complementary layers, not alternatives: `/factory-verify` is the default gate (spec contract, verifier + user-tester, Evidence table). `/create-verification-skill` writes a per-project `verify-<app>` harness that user-tester uses to drive the app when present. It is not a gate and not a backup for the gate. |
| Repeated corrections | `/correct` (not `/factory-correct`) | Same loop; the plugin skill is the one path. Table stays in `docs/factory/enforcement-table.md` |
| `/factory-prune` | `/no-prose` | prune deletes stale factory instructions; no-prose removes prose a check now enforces |
| PR review (Bugbot, evidence, diagrams) | `/interrogate`, `/blast-radius`, `/show-me-your-work`, `/unslop` | Factory checks are mechanical (diagrams, Owner, Evidence); pstack review skills go deeper |
| `/factory-promises` | `/correct`, `/principle-prove-it-works` | Promises need checks; these help design them |
| `/factory-readiness` | `/show-me-your-work` | Readiness is the eight-pillar audit; pstack helps present evidence, not replace the checklist |
| `/feature-flag`, `/factory-flag-cleanup` | `/poteto-mode` for the implementation or cleanup PR | No pstack flag skill; factory skills stay the flag workflow |
| `/factory-skill-improver` | `/reflect`, `/automate-me` | Improver edits one factory skill from PR feedback; reflect and automate-me mine how you actually work |
| `/guardrail-review` | `/reflect` | Factory-specific registry; pstack for judgment |
| Maintenance loops, scorecard | `/principle-outcome-oriented-execution`, `/principle-explain-the-number` | Factory loops and the scorecard are the cadence and metrics |
| Held-out evals | (none as a substitute) | Keep `evals/holdout/` hidden. `/create-verification-skill` is complementary and stays visible |
| `/pr-before-after` | `/show-me-your-work` | Diagrams in the PR body vs a review trail |
| Parallel worktrees | `/swarm`, `/arena` | Worktrees are the isolation setup; swarm and arena run parallel agents rigorously |

Unsure which pstack skill fits? `/poteto-help`.
