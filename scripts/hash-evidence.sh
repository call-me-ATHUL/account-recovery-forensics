#!/usr/bin/env bash
# hash-evidence.sh <slug> <file>... — append SHA-256 entries to
# cases/<slug>/evidence/manifest.sha256 (append-only forensic manifest).
# Runs BEFORE analysis of the originals. Hashes are not secrets; file
# contents are never printed. Manifest lines:
#   <iso-utc>  <sha256>  <path as given>
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SLUG="${1:?usage: hash-evidence.sh <slug> <file>...}"
shift
case "$SLUG" in
  *[!a-z0-9-]*|'') echo "hash-evidence: bad slug: $SLUG" >&2; exit 2 ;;
esac
if [[ $# -eq 0 ]]; then
  echo "usage: hash-evidence.sh <slug> <file>..." >&2
  exit 2
fi

CASE_DIR="$PROJECT_ROOT/cases/$SLUG"
if [[ ! -d "$CASE_DIR" ]]; then
  echo "hash-evidence: no such case: $CASE_DIR (create it with scripts/new-case.sh $SLUG)" >&2
  exit 1
fi
mkdir -p "$CASE_DIR/evidence"
MANIFEST="$CASE_DIR/evidence/manifest.sha256"
touch "$MANIFEST"

for f in "$@"; do
  if [[ ! -f "$f" ]]; then
    echo "hash-evidence: not a file: $f" >&2
    exit 1
  fi
  hash="$(sha256sum -- "$f" | awk '{print $1}')"
  ts="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  printf '%s  %s  %s\n' "$ts" "$hash" "$f" >> "$MANIFEST"
  echo "$ts  $hash  $f"
done
echo "manifest: cases/$SLUG/evidence/manifest.sha256"
