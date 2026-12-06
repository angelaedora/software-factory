# Software Factory

A summary and Cursor setup guide for building a software factory: a repo agents can work in, with guardrails, self-verification, and human approval gates.

Based on Eric Zakariasson's AI Engineer talk [Building your own software factory](https://www.youtube.com/watch?v=rnDm57Py54A).

The guide is published at [https://angelaedora.github.io/software-factory/](https://angelaedora.github.io/software-factory/). The page is served from `index.html`.

## What's in this repo

- `index.html` — a single, self-contained page with a BPMN-style swimlane diagram of the current factory pipeline (spec, saved plan, implement, verify, correct-on-fail, PR, CI, review, squash merge, plus a separate scheduled maintenance pool). This is the site home page.
- `guide.md` — the markdown version of the guide.
- `starter/` — example factory files to copy into a project and adapt. The pack includes:
  - **Skills:** `/factory-spec`, `/factory-plan`, `/factory-implement`, `/factory-verify`, `/factory-promises`, `/factory-readiness`, `/factory-correct` (fallback if pstack is not installed; use `/correct` when it is), `/factory-prune`, `/factory-skill-improver`, `/feature-flag`, `/factory-flag-cleanup`, `/guardrail-review`, and `/pr-before-after`.
  - **Rules:** core workflow, crypto boundary, corrections-become-checks, and PR description/provenance.
  - **Hooks:** shell, read, write, and holdout guards (deny paths log hits), plus a stop hook that requires `make test`.
  - **Checks and loops:** PR template with Before/After diagrams, Owner, and Evidence; `pr-diagram-check` and `agent-pr-evidence` workflows; an optional `outer-loop` workflow for slow checks; weekly flag cleanup; a skill-improver loop; and an outcome scorecard.
  - **Also:** worktree setup, a product promises register, an agent-readiness checklist, held-out evals, a guardrail registry, and an anti-slop lint pointer.

Copy what you need; the starter is an example, not a drop-in factory.

## Recommended companion: pstack

[pstack](https://github.com/cursor/plugins/tree/main/pstack) (Lauren Tan, MIT) is the recommended companion plugin. Factory skills stay the repo workflow; pstack supplies the engineering method. Mapping: [`starter/docs/factory/pstack.md`](starter/docs/factory/pstack.md).

In a Cursor chat, the install command from pstack's README and setup guide is:

```text
/add-plugin pstack
```

Sources: [pstack README](https://github.com/cursor/plugins/blob/main/pstack/README.md), [setup guide](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/01-setup.md). This repo did not run that command. Then `/setup-pstack` once, and `/poteto-mode` when the work needs rigor. In a real project, accept the `/create-verification-skill` offer (`/factory-verify` is the default gate, not a `verify-*` harness, so the offer is expected). Use `/maintain-verification-skill` to keep the feature map current; it can sit in the weekly maintenance loop.

If `/add-plugin` is not available, use the factory skills only. `/factory-correct` is the fallback for the corrections loop. When pstack is installed, use `/correct` and keep the rule table in `docs/factory/enforcement-table.md`; do not also run `/factory-correct`.

## Untested and unverified

The starter files are untested. They are examples, not a drop-in factory.

These items are marked unverified in the guide:

- the `.cursor/commands/` path
- the continual-learning plugin
- the Write tool's `tool_input` shape
- whether a slash skill expands inside `agent -p`
- computer use on self-hosted workers
- cost per run

<!-- timeline:start -->
## Timeline

Latest 5 of 17 sources. The full list is in [TIMELINE.md](TIMELINE.md).

> ● **[All Code Is Slop (Except Mine)](https://www.youtube.com/watch?v=O_zcc6Xl12g)**<br>Lauren Tan, xAI<br>November 2026 · [PR #5](https://github.com/angelaedora/software-factory/pull/5)
>
> ● **[Build the Workshop Before the Software Factory](https://www.youtube.com/watch?v=JNexz3Tbiu8)**<br>Armin Ronacher, Earendil<br>November 2026 · [PR #4](https://github.com/angelaedora/software-factory/pull/4)
>
> ● **[12 Rules for a Software Factory That Doesn't Ship Slop](https://www.youtube.com/watch?v=-NFMsM2y0Vk)**<br>Dex Horthy, Factory<br>November 2026 · [PR #3](https://github.com/angelaedora/software-factory/pull/3)
>
> ● **[Software Factories: Escape from Trash Mountain](https://www.youtube.com/watch?v=SRhXgeNluIk)**<br>Steve Yegge<br>November 2026 · [PR #2](https://github.com/angelaedora/software-factory/pull/2)
>
> ● **[Stop Building Software Factories](https://www.youtube.com/watch?v=1S4hx3wgvBE)**<br>Justin McCarthy, Diffusion<br>November 2026 · [PR #1](https://github.com/angelaedora/software-factory/pull/1)

Add a source by adding a file under `docs/timeline/`; see [TIMELINE.md](TIMELINE.md).
<!-- timeline:end -->
