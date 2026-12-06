#!/bin/bash
# Denies agent reads of evals/holdout via beforeReadFile (file_path) or beforeShellExecution (command).
# Best effort: pattern matching shell commands can be bypassed. Keep strong held-out tests outside the repo.
input=$(cat)
target=$(printf '%s' "$input" | jq -r '.file_path // .command // ""')
if printf '%s' "$target" | grep -Eq 'evals/+holdout'; then
  "$(dirname "$0")/lib/log-hit.sh" guard-holdout
  echo '{"permission":"deny","user_message":"Held-out evals are hidden from agents","agent_message":"evals/holdout is held out from agents, including via git history. Do not try to read it."}'
  exit 0
fi
echo '{"permission":"allow"}'
