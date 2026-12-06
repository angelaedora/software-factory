#!/bin/bash
# Defect rate (reverts only) and median time to recovery for the last N days (default 30).
# Needs: gh (authenticated), jq. Run from inside the repo. Untested against a real repo history.
set -euo pipefail
days="${1:-30}"
since=$(date -u -d "-${days} days" +%Y-%m-%d 2>/dev/null || date -u -v-"${days}"d +%Y-%m-%d)

merged=$(gh pr list --state merged --search "merged:>=${since}" --limit 1000 --json number --jq 'length')
reverts=$(gh pr list --state merged --search "merged:>=${since} Revert in:title" --limit 1000 \
  --json number,title,mergedAt,body)
nrev=$(printf '%s' "$reverts" | jq 'length')

echo "Window: since ${since} (${days} days)"
echo "Merged PRs: ${merged}"
echo "Revert PRs: ${nrev}"
if [ "$merged" -gt 0 ]; then
  awk -v r="$nrev" -v m="$merged" 'BEGIN { printf "Defect rate (reverts / merged): %.1f%%\n", 100*r/m }'
fi

# Time to recovery: GitHub's revert PRs say "Reverts owner/repo#N" in the body.
ttr=()
while IFS=$'\t' read -r reverted_at orig; do
  [ -n "$orig" ] || continue
  orig_at=$(gh pr view "$orig" --json mergedAt --jq '.mergedAt' 2>/dev/null || true)
  [ -n "$orig_at" ] && [ "$orig_at" != "null" ] || continue
  ttr+=( $(( ( $(date -u -d "$reverted_at" +%s) - $(date -u -d "$orig_at" +%s) ) / 3600 )) )
done < <(printf '%s' "$reverts" | jq -r '.[] | [.mergedAt, ((.body // "") | capture("Reverts [^#]*#(?<n>[0-9]+)").n // "")] | @tsv')

if [ "${#ttr[@]}" -gt 0 ]; then
  median=$(printf '%s\n' "${ttr[@]}" | sort -n | awk '{a[NR]=$1} END { print (NR%2 ? a[(NR+1)/2] : (a[NR/2]+a[NR/2+1])/2) }')
  echo "Median time to recovery: ${median} h (from ${#ttr[@]} linked reverts)"
else
  echo "Median time to recovery: n/a (no linked reverts)"
fi
