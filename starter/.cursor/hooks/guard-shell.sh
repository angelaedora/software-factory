#!/bin/bash
input=$(cat)
cmd=$(printf '%s' "$input" | jq -r '.command // ""')
if printf '%s' "$cmd" | grep -Eq '(^|[;&| ])(rm -rf|git push --force|git push -f|curl .*\| *(sh|bash)|chmod -R 777)'; then
  "$(dirname "$0")/lib/log-hit.sh" guard-shell
  echo '{"permission":"deny","user_message":"Blocked risky command","agent_message":"This command is blocked by factory policy. Propose it to a human instead."}'
  exit 0
fi
echo '{"permission":"allow"}'
