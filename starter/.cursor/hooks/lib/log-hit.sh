#!/bin/bash
# Usage: log-hit.sh <guard-name>
# Appends one JSON line per guard hit to .cursor/logs/guard-hits.jsonl. Never fails the calling hook.
dir="$(cd "$(dirname "$0")/../.." && pwd)/logs"
mkdir -p "$dir" 2>/dev/null || exit 0
printf '{"guard":"%s","ts":"%s"}\n' "${1:-unknown}" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$dir/guard-hits.jsonl" 2>/dev/null || true
exit 0
