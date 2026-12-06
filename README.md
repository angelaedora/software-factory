# Software Factory

A summary and Cursor setup guide for building a software factory: a repo agents can work in, with guardrails, self-verification, and human approval gates.

Based on Eric Zakariasson's AI Engineer talk [Building your own software factory](https://www.youtube.com/watch?v=rnDm57Py54A).

The guide is published at [https://angelaedora.github.io/software-factory/](https://angelaedora.github.io/software-factory/). The page is served from `index.html`.

## What's in this repo

- `index.html` — a single, self-contained page with a BPMN-style swimlane diagram. This is the site home page.
- `guide.md` — the markdown version of the guide.
- `starter/` — example factory files (`AGENTS.md`, hooks, rules, skills, subagents, Bugbot and CLI config). Copy them into a project and adapt them.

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

> ● **[Building your own software factory](https://www.youtube.com/watch?v=rnDm57Py54A)**<br>Eric Zakariasson, Cursor<br>April 2026
>
> ● **[Replacing 12K LoC with a 200 LoC Skill](https://www.youtube.com/watch?v=WE_Gnowy3uw)**<br>David Gomes, Cursor<br>April 2026 · [PR #16](https://github.com/angelaedora/software-factory/pull/16)
>
> ● **[Why Software Factories Fail](https://www.youtube.com/watch?v=Ib5GBkD555M)**<br>Dex Horthy, Human Layer<br>July 2026 · [PR #14](https://github.com/angelaedora/software-factory/pull/14)
>
> ● **[The Software Factory: From Bug Report to Production Code](https://www.youtube.com/watch?v=exiwa9QbQXI)**<br>Davis Palmie, Factory<br>October 2026 · [PR #8](https://github.com/angelaedora/software-factory/pull/8)
>
> ● **[All Code Is Slop (Except Mine)](https://www.youtube.com/watch?v=O_zcc6Xl12g)**<br>Lauren Tan, xAI<br>November 2026 · [PR #5](https://github.com/angelaedora/software-factory/pull/5)
>
> ● **[12 Rules for a Software Factory That Doesn't Ship Slop](https://www.youtube.com/watch?v=-NFMsM2y0Vk)**<br>Dex Horthy, Factory<br>November 2026 · [PR #3](https://github.com/angelaedora/software-factory/pull/3)
>
> ● **[Software Factories: Escape from Trash Mountain](https://www.youtube.com/watch?v=SRhXgeNluIk)**<br>Steve Yegge<br>November 2026 · [PR #2](https://github.com/angelaedora/software-factory/pull/2)
>
> ● **[Stop Building Software Factories](https://www.youtube.com/watch?v=1S4hx3wgvBE)**<br>Justin McCarthy, Diffusion<br>November 2026 · [PR #1](https://github.com/angelaedora/software-factory/pull/1)

Add a source by adding a file under `docs/timeline/`; see [TIMELINE.md](TIMELINE.md).
<!-- timeline:end -->
