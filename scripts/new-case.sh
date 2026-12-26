#!/usr/bin/env bash
# new-case.sh <slug> — scaffold cases/<slug>/ from cases/_template/.
# Slug: lowercase letters/digits/hyphens. Prints next steps; the caller then
# fills provider/account (non-secret) in intake.md and adds an INDEX.md row.
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SLUG="${1:?usage: new-case.sh <slug>}"

case "$SLUG" in
  _template) echo "new-case: slug '_template' is reserved" >&2; exit 2 ;;
  *[!a-z0-9-]*|''|-|--*) echo "new-case: slug must match [a-z0-9-], not start/end with '-', got: $SLUG" >&2; exit 2 ;;
esac
case "$SLUG" in
  -*|*-) echo "new-case: slug must not start or end with '-': $SLUG" >&2; exit 2 ;;
esac

CASE_DIR="$PROJECT_ROOT/cases/$SLUG"
if [[ -e "$CASE_DIR" ]]; then
  echo "new-case: case already exists: $CASE_DIR" >&2
  exit 1
fi

mkdir -p "$CASE_DIR/evidence/files" "$CASE_DIR/work"
cp "$PROJECT_ROOT/cases/_template/intake.md" "$CASE_DIR/intake.md"
touch "$CASE_DIR/work/.gitkeep"
# Stamp the intake header with the slug and today's UTC date (non-secret).
python3 - "$CASE_DIR/intake.md" "$SLUG" <<'PY'
import re, sys
from datetime import datetime, timezone
path, slug = sys.argv[1], sys.argv[2]
text = open(path, encoding="utf-8").read()
text = text.replace("# Case: <slug>", f"# Case: {slug}", 1)
text = text.replace("<YYYY-MM-DD>", datetime.now(timezone.utc).strftime("%Y-%m-%d"), 1)
open(path, "w", encoding="utf-8").write(text)
PY

echo "created: cases/$SLUG"
echo "next:"
echo "  1. fill provider + account identifier (non-secret) in cases/$SLUG/intake.md"
echo "  2. tick the channels inventory; add a row to cases/INDEX.md"
echo "  3. drop evidence originals in cases/$SLUG/evidence/files/ then run:"
echo "     scripts/hash-evidence.sh $SLUG cases/$SLUG/evidence/files/<file>"
