#!/usr/bin/env bash
set -euo pipefail

# Install coding-agent-kit globally as an Antigravity plugin under
# ~/.gemini/config/plugins/coding-agent-kit (or a custom --target directory).

FORCE=0
UNINSTALL=0
CONFIG_DIR="${ANTIGRAVITY_CONFIG_DIR:-$HOME/.gemini/config}"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --force)
      FORCE=1
      shift
      ;;
    --uninstall)
      UNINSTALL=1
      shift
      ;;
    --target)
      if [[ $# -lt 2 ]]; then
        echo "Error: --target requires a directory path." >&2
        exit 1
      fi
      CONFIG_DIR="$2"
      shift 2
      ;;
    -h|--help)
      cat <<'EOF'
Usage: install-global.sh [--force] [--uninstall] [--target <config-dir>]

Installs coding-agent-kit as a global plugin under:
  <config-dir>/plugins/coding-agent-kit/
Defaults to $ANTIGRAVITY_CONFIG_DIR or ~/.gemini/config.
EOF
      exit 0
      ;;
    *)
      echo "Error: unknown argument '$1'" >&2
      exit 1
      ;;
  esac
done

PLUGIN_DIR="$CONFIG_DIR/plugins/coding-agent-kit"

if [[ "$UNINSTALL" -eq 1 ]]; then
  if [[ -d "$PLUGIN_DIR" ]]; then
    rm -rf "$PLUGIN_DIR"
    echo "REMOVED: $PLUGIN_DIR"
  else
    echo "NOT FOUND (already removed): $PLUGIN_DIR"
  fi
  exit 0
fi

KIT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
mkdir -p "$PLUGIN_DIR"

copy_if_needed() {
  local src="$1"
  local rel="$2"
  local dst="$PLUGIN_DIR/$rel"
  mkdir -p "$(dirname "$dst")"
  if [[ -e "$dst" && "$FORCE" -ne 1 ]]; then
    echo "SKIP (exists): $rel"
  else
    cp "$src" "$dst"
    echo "INSTALLED: $rel"
  fi
}

copy_if_needed "$KIT_ROOT/templates/plugin.json" "plugin.json"
copy_if_needed "$KIT_ROOT/templates/global-AGENTS.md" "rules/AGENTS.md"
copy_if_needed "$KIT_ROOT/.agents/hooks.json" "hooks.json"

while IFS= read -r -d '' file; do
  rel="${file#$KIT_ROOT/.agents/}"
  copy_if_needed "$file" "$rel"
done < <(find "$KIT_ROOT/.agents/hooks" "$KIT_ROOT/.agents/skills" -type f -not -path '*/__pycache__/*' -not -name '*.pyc' -print0)

chmod +x "$PLUGIN_DIR/hooks/"*.py 2>/dev/null || true

echo ""
echo "Global plugin installed at: $PLUGIN_DIR"
echo "Skills, hooks, and universal rules now apply across all workspaces."
echo "Tip: In individual repos, still add a small AGENTS.md (commands) and docs/architecture-map.md."
