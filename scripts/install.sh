#!/usr/bin/env bash
set -euo pipefail

# Install coding-agent-kit into a target repository without clobbering
# existing customized files unless --force is passed.

FORCE=0
GLOBAL=0
TARGET=""

for arg in "$@"; do
  case "$arg" in
    --force) FORCE=1 ;;
    --global) GLOBAL=1 ;;
    -h|--help)
      echo "Usage: $0 [--force] <target-repo-path>"
      echo "       $0 --global [--force]"
      exit 0
      ;;
    *) TARGET="$arg" ;;
  esac
done

KIT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [[ "$GLOBAL" -eq 1 ]]; then
  if [[ "$FORCE" -eq 1 ]]; then
    exec "$KIT_ROOT/scripts/install-global.sh" --force
  else
    exec "$KIT_ROOT/scripts/install-global.sh"
  fi
fi

if [[ -z "$TARGET" ]]; then
  echo "Error: target repository path is required (or pass --global)." >&2
  echo "Usage: $0 [--force] <target-repo-path>" >&2
  exit 1
fi
mkdir -p "$TARGET"
TARGET_ABS="$(cd "$TARGET" && pwd)"

copy_if_needed() {
  local src="$1"
  local rel="$2"
  local dst="$TARGET_ABS/$rel"
  mkdir -p "$(dirname "$dst")"
  if [[ -e "$dst" && "$FORCE" -ne 1 ]]; then
    echo "SKIP (exists): $rel"
  else
    cp "$src" "$dst"
    echo "INSTALLED: $rel"
  fi
}

copy_if_needed "$KIT_ROOT/AGENTS.md" "AGENTS.md"
copy_if_needed "$KIT_ROOT/.github/pull_request_template.md" ".github/pull_request_template.md"
copy_if_needed "$KIT_ROOT/docs/architecture-map.md" "docs/architecture-map.md"
copy_if_needed "$KIT_ROOT/docs/session-memory.md" "docs/session-memory.md"
copy_if_needed "$KIT_ROOT/scripts/check-context-budget.py" "scripts/check-context-budget.py"
copy_if_needed "$KIT_ROOT/templates/scoped-AGENTS.md.template" "templates/scoped-AGENTS.md.template"

while IFS= read -r -d '' file; do
  rel="${file#$KIT_ROOT/}"
  copy_if_needed "$file" "$rel"
done < <(find "$KIT_ROOT/.agents" -type f -not -path '*/__pycache__/*' -not -name '*.pyc' -print0)

chmod +x "$TARGET_ABS/.agents/hooks/"*.py "$TARGET_ABS/scripts/check-context-budget.py" 2>/dev/null || true

echo ""
echo "Done! Next steps in $TARGET_ABS:"
echo "  1. Fill in build/test/lint commands in AGENTS.md"
echo "  2. Fill in entry points in docs/architecture-map.md"
echo "  3. Run: python3 scripts/check-context-budget.py"
