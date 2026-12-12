#!/usr/bin/env bash
# check_sync_hashes.sh - recheck the 31 synced evidence files pinned in T862_SHA_MANIFEST.md (updated by T870).
# Usage: check_sync_hashes.sh [REPO_DIR]
# Hashes each file in docs/evidence/records and the same filename in
# docs/evidence/records-full against the manifest pins. Exits 1 on any mismatch.
set -u
REPO="${1:-$(cd "$(dirname "$0")/../.." && pwd)}"
MANIFEST="$REPO/docs/evidence/T862_SHA_MANIFEST.md"
fail=0; count=0
while IFS='|' read -r _ n path sha size fam _rest; do
  path=$(echo "$path" | tr -d ' `'); sha=$(echo "$sha" | tr -d ' `')
  case "$path" in docs/evidence/records/*.json) ;; *) continue;; esac
  count=$((count+1))
  for tree in records records-full; do
    f="$REPO/docs/evidence/$tree/$(basename "$path")"
    got="missing"; [ -f "$f" ] && got=$(sha256sum -- "$f" | awk '{print $1}')
    if [ "$got" = "$sha" ]; then echo "OK docs/evidence/$tree/$(basename "$path") sha256=$sha";
    else echo "DIFF docs/evidence/$tree/$(basename "$path") got=$got want=$sha" >&2; fail=1; fi
  done
done < "$MANIFEST"
echo "checked=$count files=$((count*2)) failures=$fail"
[ "$count" -eq 31 ] || { echo "ERROR expected 31 manifest rows, checked $count" >&2; exit 1; }
[ "$fail" -eq 0 ] && echo "RESULT PASS all 31 files match their pinned sha256 in both trees" || exit 1
