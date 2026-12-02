#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ANTIGRAVITY_ONLY=false

for arg in "$@"; do
  case "$arg" in
    --antigravity-only) ANTIGRAVITY_ONLY=true ;;
    -h|--help)
      echo "Usage: $0 [--antigravity-only]"
      exit 0
      ;;
    *)
      echo "Unknown option: $arg" >&2
      exit 1
      ;;
  esac
done

chmod +x "$REPO_DIR/skills/cloud-worker/scripts/cc_cloud.py"

link_path() {
  local src="$1"
  local dst="$2"
  mkdir -p "$(dirname "$dst")"
  if [[ -L "$dst" ]]; then
    rm -f "$dst"
  elif [[ -e "$dst" ]]; then
    echo "Skipping $dst (exists and is not a symlink)" >&2
    return 0
  fi
  ln -s "$src" "$dst"
  echo "Linked $dst -> $src"
}

# 1. Antigravity (native global config)
link_path "$REPO_DIR" "$HOME/.gemini/config/plugins/sambe"

# Remove legacy standalone claude-cloud skill if present (now bundled in sambe)
if [[ -d "$HOME/.gemini/config/skills/claude-cloud" && ! -L "$HOME/.gemini/config/skills/claude-cloud" ]]; then
  rm -rf "$HOME/.gemini/config/skills/claude-cloud"
  echo "Removed legacy standalone ~/.gemini/config/skills/claude-cloud"
fi

# 2. T3 Code Antigravity provider configs (if present)
if [[ -d "$HOME/.t3/userdata/providers/antigravity" ]]; then
  for cfg_dir in "$HOME/.t3/userdata/providers/antigravity"/*/config; do
    if [[ -d "$cfg_dir" ]]; then
      link_path "$REPO_DIR" "$cfg_dir/plugins/sambe"
    fi
  done
fi

if [[ "$ANTIGRAVITY_ONLY" == "true" ]]; then
  echo "Done (Antigravity only)."
  exit 0
fi

# 3. Claude Code (if installed)
if [[ -d "$HOME/.claude" ]]; then
  for skill_dir in "$REPO_DIR"/skills/*; do
    [[ -d "$skill_dir" ]] || continue
    skill_name="$(basename "$skill_dir")"
    link_path "$skill_dir" "$HOME/.claude/skills/$skill_name"
  done

  claude_md="$HOME/.claude/CLAUDE.md"
  include_line="@$REPO_DIR/rules/AGENTS.md"
  if [[ ! -f "$claude_md" ]]; then
    printf "%s\n" "$include_line" > "$claude_md"
    echo "Created $claude_md with $include_line"
  elif ! grep -Fqx "$include_line" "$claude_md"; then
    printf "\n%s\n" "$include_line" >> "$claude_md"
    echo "Appended $include_line to $claude_md"
  else
    echo "$claude_md already includes $include_line"
  fi
fi

# 4. Codex (if installed)
if [[ -d "$HOME/.codex" ]]; then
  for skill_dir in "$REPO_DIR"/skills/*; do
    [[ -d "$skill_dir" ]] || continue
    skill_name="$(basename "$skill_dir")"
    link_path "$skill_dir" "$HOME/.codex/skills/$skill_name"
  done

  codex_agents="$HOME/.codex/AGENTS.md"
  if [[ ! -e "$codex_agents" || ( -f "$codex_agents" && ! -s "$codex_agents" ) ]]; then
    rm -f "$codex_agents"
    link_path "$REPO_DIR/rules/AGENTS.md" "$codex_agents"
  elif [[ -L "$codex_agents" ]]; then
    link_path "$REPO_DIR/rules/AGENTS.md" "$codex_agents"
  else
    echo "Note: $codex_agents already has content; include $REPO_DIR/rules/AGENTS.md manually if desired."
  fi
fi

echo "Done! sambe is installed."
