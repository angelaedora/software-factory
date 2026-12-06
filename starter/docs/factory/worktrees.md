# Worktrees for parallel agents

Source idea: David Gomes, "Replacing 12K LoC with a 200 LoC Skill" (AI Engineer, 2026). Parallel agents each get their own git worktree; the thing that breaks is setup, and models sometimes wander out of their worktree.

## When to use
- Several agents on independent tasks at once, or best-of-N on one task.
- Cursor already has `/worktree` and best-of-N built in, so this starter adds no skills for them; it only makes setup automatic.

## Setup
`.cursor/worktrees.json` runs `.cursor/worktree-setup.sh` on macOS/Linux (`setup-worktree-unix`), or `make build` elsewhere (`setup-worktree`). Cursor sets `$ROOT_WORKTREE_PATH` to the main checkout if the script needs files from it. Docs: https://cursor.com/docs/configuration/worktrees

## Watch for
- Agents editing files in the main checkout instead of their worktree (Gomes's top problem). Check `git status` in the main checkout after a parallel run.
- The setup script copies `.env.example` to `.env`; it never copies the real `.env` from the main checkout. Put real secrets in the environment, not files.
