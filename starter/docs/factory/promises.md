# Product promises

A promise is something the existing product already guarantees and must not regress: a feature, a price, a security property, a performance budget. Each promise should have a check that fails when the promise breaks. Agents keep promises; humans decide what is promised.

Source idea: Justin McCarthy, "Stop Building Software Factories" (AI Engineer, 2026). He points factories at existing products ("brownfield") and calls each guarantee a "promise" that loops should keep continuously.

| Promise | Owner | Enforced by (command or test) | Runs where | Last verified |
|---|---|---|---|---|
| Users can sign in with email + password | @owner | `make test` -> `tests/auth/test_login.py` | CI on every PR | YYYY-MM-DD |
| Pro plan price shown as configured in `pricing.yaml` | @owner | `tests/pricing/test_price_display.py` | CI on every PR | YYYY-MM-DD |
| No secrets in the repo | @owner | NO CHECK YET | - | - |

## Rules
- A row without a check says `NO CHECK YET`. Never write "enforced" without a command that fails when the promise breaks.
- Adding, removing or weakening a promise is a human decision. Agents may propose rows in a PR.
- Use `/factory-promises` to propose checks for rows that have none.
