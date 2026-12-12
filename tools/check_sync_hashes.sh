#!/usr/bin/env bash
# check_sync_hashes.sh - recheck the 31 synced evidence files pinned in T862_SHA_MANIFEST.md (updated by T870).
# Usage: check_sync_hashes.sh [REPO_DIR] | --records-dir DIR
# Hashes each file in docs/evidence/records and the same filename in
# docs/evidence/records-full against the manifest pins. Exits 1 on any mismatch.
# With --records-dir DIR it hashes only that tree (DIR/<basename> per manifest row).
set -u
err() { printf 'check-sync-hashes: error: %s\n' "$1" >&2; }
REPO=""
RECORDS_DIR=""
case "${1:-}" in
  --records-dir)
    [ $# -eq 2 ] || { err "usage: check_sync_hashes.sh [REPO_DIR | --records-dir DIR]"; exit 2; }
    RECORDS_DIR="$2" ;;
  --records-dir=*)
    [ $# -eq 1 ] || { err "usage: check_sync_hashes.sh [REPO_DIR | --records-dir DIR]"; exit 2; }
    RECORDS_DIR="${1#--records-dir=}" ;;
  -h|--help)
    echo "usage: check_sync_hashes.sh [REPO_DIR | --records-dir DIR]"; exit 0 ;;
  -*)
    err "unknown option: $1 (usage: check_sync_hashes.sh [REPO_DIR | --records-dir DIR])"; exit 2 ;;
  *)
    [ $# -le 1 ] || { err "usage: check_sync_hashes.sh [REPO_DIR | --records-dir DIR]"; exit 2; }
    REPO="${1:-$(cd "$(dirname "$0")/.." 2>/dev/null && pwd)}" ;;
esac
if [ -n "$RECORDS_DIR" ]; then
  if [ -L "$RECORDS_DIR" ]; then err "records directory is a symlink, refusing to follow it: $RECORDS_DIR"; exit 2; fi
  if [ ! -e "$RECORDS_DIR" ]; then err "records directory does not exist: $RECORDS_DIR"; exit 2; fi
  if [ ! -d "$RECORDS_DIR" ]; then err "records directory is not a directory: $RECORDS_DIR"; exit 2; fi
  REPO="$(cd "$(dirname "$0")/.." 2>/dev/null && pwd)"
  if [ -z "$REPO" ]; then err "cannot resolve repository root"; exit 2; fi
  # A directory holding none of the manifested records is not a records tree.
  _found=0
  for _f in "$RECORDS_DIR"/*.json; do { [ -e "$_f" ] || [ -L "$_f" ]; } && { _found=1; break; }; done
  [ "$_found" -eq 1 ] || { err "no .json records found in records directory: $RECORDS_DIR"; exit 2; }
  for _f in "$RECORDS_DIR"/*.json; do
    if [ -L "$_f" ]; then err "refusing to follow symlink inside records directory: $_f"; exit 2; fi
  done
  TREES="$RECORDS_DIR"
else
  REPO="${REPO:-$(cd "$(dirname "$0")/.." 2>/dev/null && pwd)}"
  if [ -z "$REPO" ]; then err "cannot resolve repository root"; exit 2; fi
  if [ -L "$REPO" ]; then err "repository path is a symlink, refusing to follow it: $REPO"; exit 2; fi
  if [ ! -e "$REPO" ]; then err "repository directory does not exist: $REPO"; exit 2; fi
  if [ ! -d "$REPO" ]; then err "repository path is not a directory: $REPO"; exit 2; fi
  TREES="$REPO/docs/evidence/records $REPO/docs/evidence/records-full"
fi
MANIFEST="$REPO/docs/evidence/T862_SHA_MANIFEST.md"
if [ -L "$MANIFEST" ]; then err "manifest is a symlink, refusing to follow it: $MANIFEST"; exit 2; fi
if [ ! -f "$MANIFEST" ]; then err "manifest not found: $MANIFEST"; exit 2; fi
fail=0; count=0
while IFS='|' read -r _ n path sha size fam _rest; do
  path=$(printf '%s' "$path" | tr -d ' `'); sha=$(printf '%s' "$sha" | tr -d ' `')
  case "$path" in docs/evidence/records/*.json) ;; *) continue;; esac
  count=$((count+1))
  for tree in $TREES; do
    if [ -L "$tree" ]; then err "records tree is a symlink, refusing to follow it: $tree"; exit 2; fi
    tree_name=$(basename "$tree")
    f="$tree/$(basename "$path")"
    label="docs/evidence/$tree_name/$(basename "$path")"
    if [ -L "$f" ]; then err "refusing to follow symlink inside records directory: $f"; exit 2; fi
    got="missing"; [ -f "$f" ] && got=$(sha256sum -- "$f" 2>/dev/null | awk '{print $1}')
    if [ "$got" = "$sha" ]; then echo "OK $label sha256=$sha";
    else echo "DIFF $label got=$got want=$sha" >&2; fail=1; fi
  done
done < "$MANIFEST"
echo "checked=$count files=$((count * $(printf '%s' "$TREES" | wc -w))) failures=$fail"
[ "$count" -eq 31 ] || { err "expected 31 manifest rows, checked $count"; exit 1; }
[ "$fail" -eq 0 ] && echo "RESULT PASS all 31 files match their pinned sha256 in both trees" || exit 1
