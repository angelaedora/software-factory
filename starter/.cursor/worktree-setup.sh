#!/bin/bash
# Prepares a fresh Cursor worktree so a parallel agent starts from a ready checkout.
# Cursor sets $ROOT_WORKTREE_PATH to the main checkout.
set -euo pipefail

# 1. Env: start from the committed example. Never copy the real .env from
#    $ROOT_WORKTREE_PATH; the read guard still blocks agents from reading .env.
if [ -f .env.example ] && [ ! -f .env ]; then
  cp .env.example .env
fi

# 2. Dependencies + build, using the project's own command.
make build

# 3. Database migrations or seed data (uncomment for your stack):
# make migrate
# make seed
