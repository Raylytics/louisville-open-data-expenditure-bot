#!/usr/bin/env bash
# Prints the user-facing commits on HEAD that no release covers yet: feat,
# fix and perf subjects, and any breaking change, since the latest vX.Y.Z tag.
# Prints nothing when there is nothing to release. infra/cdk/deploy.sh runs it
# after a deploy, so production never quietly runs ahead of the version
# number; scripts/release.sh cuts the release.
set -euo pipefail
last="$(git describe --tags --abbrev=0 --match 'v[0-9]*' 2>/dev/null)" || {
  echo "no vX.Y.Z tag yet: scripts/release.sh X.Y.Z cuts the first release"; exit 0; }
# A breaking change is marked in the subject (type!:) or by a footer line
# starting BREAKING CHANGE: or BREAKING-CHANGE:; git-cliff counts all three.
# The type must open the subject, right after the sha: "chore: tidy the fix:
# notes" is a chore, and the phrase in body prose is not a footer.
changes="$( { git log --format='%H %s' "$last..HEAD" | grep -E '^[0-9a-f]+ ((feat|fix|perf)(\([^)]*\))?!?|[a-z]+(\([^)]*\))?!): ' || true
              git log -E --format='%H %s' --grep='^BREAKING[ -]CHANGE: ' "$last..HEAD"; } | awk '!seen[$1]++ {sub(/^[0-9a-f]+ /, ""); print}')"
[ -n "$changes" ] || exit 0
echo "$(printf '%s\n' "$changes" | wc -l | tr -d ' ') change(s) since $last are not in a release yet:"
printf '%s\n' "$changes" | sed 's/^/  - /'
