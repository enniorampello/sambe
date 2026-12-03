# Local Repo Profiles (Example)

Copy this file to `rules/profiles.local.md` (gitignored) to bind specific repositories to their execution backend without modifying target repos.

Antigravity auto-loads every `.md` file in `rules/`. For Claude Code, re-run `./install.sh` after creating `rules/profiles.local.md`.

## Repo Backend Map

| Repo (name or remote match) | Worker Backend | Notes |
| :--- | :--- | :--- |
| `my-local-repo` | `t3-worker` | Runs directly on this machine via T3 Code `delegate_task` (`isolation: "worktree"`). |
| `my-work-repo` | `cloud-worker` | Runs via Anthropic Cloud (`cc_cloud.py`). |
