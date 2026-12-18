# sambe

*Agent **S**kills **M**ade **B**y **E**nnio* (reshuffled to sound nice) — a portable personal agent operating model and composable skills pack (modeled on [t3dotgg/tstack](https://github.com/t3dotgg/tstack)). Works across **Antigravity**, **Claude Code**, **Codex**, and **T3 Code**.

## What's Inside

[AGENTS.md](rules/AGENTS.md) defines when to load each skill, how to explain systems from the bottom up, and how to verify and ship changes. Local coding workers default to Gemini 4 Neon at high effort for non-UI work and GPT-6.3 Astra at high effort for UI/web/desktop/iOS. See the rules for Astra's opt-in checks and exceptions.

| Skill | Purpose |
| :--- | :--- |
| [build](skills/build/SKILL.md) | Assign coding work and coordinate parallel worktrees. |
| [pr](skills/pr/SKILL.md) | Integrate commits, run pre-PR reviews and architecture challenges, check safety and publish live evidence. |
| [simplify](skills/simplify/SKILL.md) | Identify unnecessary complexity and weigh structural changes. |
| [second-opinion](skills/second-opinion/SKILL.md) | Get an independent, read-only opinion locally. |
| [ai-engineering](skills/ai-engineering/SKILL.md) | Design AI pipelines, prompts, tools and skills. |
| [evals](skills/evals/SKILL.md) | Build datasets, establish baselines and evaluate changes. |
| [visualize](skills/visualize/SKILL.md) | Diagram systems and compare UI layouts. |
| [studio-web-craft](skills/studio-web-craft/SKILL.md) | Design desktop web apps and landing pages. |

## Install

```bash
git clone <your-repo-url> ~/code/sambe
~/code/sambe/install.sh
```

`install.sh` is idempotent and creates symlinks (so `git pull` updates every harness immediately):
- **Antigravity & T3 Code:** links `rules/AGENTS.md` → `~/.gemini/AGENTS.md` and each skill into `~/.gemini/config/skills/` (automatically mirrored by T3 Code into existing and newly created Antigravity profiles), and cleans up legacy plugin/skill symlinks.
- **Claude Code:** links each skill into `~/.claude/skills/`, removes legacy skill symlinks, and includes `rules/AGENTS.md` in `~/.claude/CLAUDE.md`.
- **Codex:** links each skill into `~/.codex/skills/`, removes legacy skill symlinks, and links `~/.codex/AGENTS.md`.

Pass `--antigravity-only` to wire up only Antigravity.

## Requirements
- **For local delegation:** T3 Code with the requested models enabled.
- **For opt-in `cloud-worker`:** Python 3.8+ (stdlib only—no pip packages required for `skills/build/scripts/cc_cloud.py`) and an authenticated local `claude` CLI (`claude auth status` → `claude.ai`).
