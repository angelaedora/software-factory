---
name: feature-flag
description: Put new behavior behind a feature flag that defaults off, with tests for both states, so a human decides when it turns on.
---
# Ship behind a feature flag

Expands the `factory-core` rule "Put new behavior behind a feature flag when the repo has a flag system".

1. Find the repo's flag system (a flags module, a config file, or a provider SDK such as LaunchDarkly, Unleash or GrowthBook). If there isn't one, stop and ask a human; do not invent one.
2. Name the flag `ff_<yyyymm>_<slug>`, for example `ff_202612_new_checkout`.
3. Default it OFF in every environment.
4. Guard only the new behavior. The old path stays the default and keeps working.
5. Write tests for both states: flag off (old behavior unchanged) and flag on (new behavior meets the spec).
6. In the PR description add: flag name, default (off), how to turn it on, owner (`@human`), and a removal date (default: 30 days after full rollout).
7. Never enable the flag in production yourself, and never change another flag's state.
