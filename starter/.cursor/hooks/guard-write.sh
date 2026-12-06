#!/bin/bash
input=$(cat)
if printf '%s' "$input" | grep -Eq '(/|"|^)(evals/|\.cursor/|\.github/|crypto/|auth/|CODEOWNERS)'; then
  "$(dirname "$0")/lib/log-hit.sh" guard-write
  echo '{"permission":"deny","user_message":"Protected path","agent_message":"Edits to protected paths are human-only. Describe the change you need in the PR instead."}'
  exit 0
fi
echo '{"permission":"allow"}'
