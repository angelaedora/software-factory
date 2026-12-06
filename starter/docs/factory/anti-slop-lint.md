# Ready-made anti-slop lint rules

Source idea: Dex Horthy, "12 Rules for a Software Factory That Doesn't Ship Slop" (AI Engineer, 2026): put the taste you keep repeating in review into deterministic checks. Start from rulesets others already wrote instead of writing your own.

## TypeScript / JavaScript
- Adopt `cloudflare/oxlint-config`: https://github.com/cloudflare/oxlint-config
- The author of `dmmulroy/anti-slop` (https://github.com/dmmulroy/anti-slop) now points people to Cloudflare's config, and recommends vendoring the rules and owning them rather than depending on someone else's package.
- Example config: `oxlint.config.example.ts` in this folder's starter root. Copy it to `oxlint.config.ts` and adjust.

## Python
- SlopCodeBench: https://github.com/SprocketLab/slop-code-bench, with its checker `gabeorlanski/scb-check`.
- Unverified: `scb-check` is described on GitHub as a "slop checker CLI". It has not been run here; check its README before wiring it in.

## Wire it in
1. Add the linter to `make lint` (the starter's agents already must pass `make lint` before a PR).
2. Turn on one rule group at a time; fix or baseline existing violations in a separate PR.
3. When you vendor rules, keep the upstream licence and a link to the source commit.

This doc only points at third-party packs. For turning your own repeated review corrections into checks, use `/correct` if pstack is installed, or `/factory-correct` if it is not.
