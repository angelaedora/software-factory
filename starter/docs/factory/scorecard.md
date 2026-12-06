# Factory scorecard: outcomes, not output

Source idea: Ryan Cooke, "No, That's Not a Software Factory" (AI Engineer, 2026): PR counts and token totals say how busy the factory is, not whether it works. "Human touches per PR" comes from Patrick Debois, "Coding Agents Don't Scale Themselves".

**Not success metrics:** PRs opened, PRs merged, lines changed, tokens spent.

| Metric | Definition | Source |
|---|---|---|
| Defect rate | (merged PRs later reverted or hotfixed) / merged PRs, last 30 days | `scripts/factory-scorecard.sh` (reverts only) |
| Time to recovery | median time from a merged PR to the merge of its revert | `scripts/factory-scorecard.sh` |
| Adoption | share of engineers who chose to route work through the factory this month | survey or `agent-written` label authors |
| Human touches per PR | review comments + follow-up commits by humans before merge | GitHub API, by hand for now |
| Cost per merged PR | model + CI spend / merged PRs | billing exports |

Review monthly. A falling PR count with a falling defect rate is a good month.
