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

chmod +x "$REPO_DIR/skills/build/scripts/cc_cloud.py"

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

remove_legacy_skill_links() {
  local skills_root="$1"
  local old_evals="$skills_root/evals"
  if [[ -L "$old_evals" && "$(readlink "$old_evals")" == "$REPO_DIR/skills/evals" ]]; then
    rm -f "$old_evals"
  fi
  for legacy in cloud-build cloud-review review t3-worker cloud-worker; do
    local p="$skills_root/$legacy"
    if [[ -L "$p" ]]; then
      rm -f "$p"
      echo "Removed legacy skill symlink $p"
    fi
  done
}

link_skills() {
  local dst_dir="$1"
  mkdir -p "$dst_dir"
  remove_legacy_skill_links "$dst_dir"
  for skill_dir in "$REPO_DIR"/skills/*; do
    [[ -d "$skill_dir" ]] || continue
    skill_name="$(basename "$skill_dir")"
    link_path "$skill_dir" "$dst_dir/$skill_name"
  done
}

link_agents_md() {
  local src="$1"
  local dst="$2"
  if [[ ! -e "$dst" || ( -f "$dst" && ! -s "$dst" ) ]]; then
    rm -f "$dst"
    link_path "$src" "$dst"
  elif [[ -L "$dst" ]]; then
    link_path "$src" "$dst"
  else
    echo "Note: $dst already has content; include $src manually if desired."
  fi
}

# 1. Antigravity (native CLI + T3 Code)
# T3 Code automatically mirrors ~/.gemini/AGENTS.md and ~/.gemini/config/skills
# into every Antigravity provider profile (existing and newly created), whereas
# ~/.gemini/config/plugins is not mirrored.
link_agents_md "$REPO_DIR/rules/AGENTS.md" "$HOME/.gemini/AGENTS.md"
link_skills "$HOME/.gemini/config/skills"

# Remove legacy standalone claude-cloud skill if present
if [[ -d "$HOME/.gemini/config/skills/claude-cloud" && ! -L "$HOME/.gemini/config/skills/claude-cloud" ]]; then
  rm -rf "$HOME/.gemini/config/skills/claude-cloud"
  echo "Removed legacy standalone ~/.gemini/config/skills/claude-cloud"
fi

# Remove legacy sambe plugin symlinks so skills/rules are not double-loaded
if [[ -L "$HOME/.gemini/config/plugins/sambe" ]]; then
  rm -f "$HOME/.gemini/config/plugins/sambe"
  echo "Removed legacy plugin symlink ~/.gemini/config/plugins/sambe"
fi
if [[ -d "$HOME/.t3/userdata/providers/antigravity" ]]; then
  for profile_dir in "$HOME/.t3/userdata/providers/antigravity"/*; do
    [[ -d "$profile_dir/config" ]] || continue
    # Link AGENTS.md into existing T3 profiles immediately (new profiles mirror ~/.gemini/AGENTS.md on launch)
    link_agents_md "$HOME/.gemini/AGENTS.md" "$profile_dir/AGENTS.md"
    if [[ -L "$profile_dir/config/plugins/sambe" ]]; then
      rm -f "$profile_dir/config/plugins/sambe"
      echo "Removed legacy T3 plugin symlink $profile_dir/config/plugins/sambe"
    fi
    if [[ -d "$profile_dir/config/skills" ]]; then
      remove_legacy_skill_links "$profile_dir/config/skills"
    fi
  done
fi

if [[ "$ANTIGRAVITY_ONLY" == "true" ]]; then
  echo "Done (Antigravity only)."
  exit 0
fi

# 2. Claude Code (if installed)
if [[ -d "$HOME/.claude" ]]; then
  link_skills "$HOME/.claude/skills"

  claude_md="$HOME/.claude/CLAUDE.md"
  include_line="@$REPO_DIR/rules/AGENTS.md"
  # Remove retired profiles.local.md include if present
  if [[ -f "$claude_md" ]] && grep -Fq "rules/profiles.local.md" "$claude_md"; then
    tmp_file="$(mktemp)"
    grep -Fv "rules/profiles.local.md" "$claude_md" > "$tmp_file" || true
    mv "$tmp_file" "$claude_md"
    echo "Removed retired profiles.local.md include from $claude_md"
  fi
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

# 3. Codex (if installed)
if [[ -d "$HOME/.codex" ]]; then
  link_skills "$HOME/.codex/skills"
  link_agents_md "$REPO_DIR/rules/AGENTS.md" "$HOME/.codex/AGENTS.md"
fi

echo "Done! sambe is installed."
