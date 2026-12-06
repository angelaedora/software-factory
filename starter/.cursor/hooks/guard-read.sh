#!/bin/bash
input=$(cat)
p=$(printf '%s' "$input" | jq -r '.file_path // ""')
case "$p" in
  *.env|*.env.*|*.pem|*id_rsa*|*credentials*) echo '{"permission":"deny","user_message":"Secret file blocked"}' ;;
  *) echo '{"permission":"allow"}' ;;
esac
