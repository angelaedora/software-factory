#!/bin/bash
input=$(cat)
p=$(printf '%s' "$input" | jq -r '.file_path // ""')
case "$p" in
  *.env|*.env.*|*.pem|*id_rsa*|*credentials*) "$(dirname "$0")/lib/log-hit.sh" guard-read; echo '{"permission":"deny","user_message":"Secret file blocked"}' ;;
  *) echo '{"permission":"allow"}' ;;
esac
