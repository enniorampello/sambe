# sambe

*Agent **S**kills **M**ade **B**y **E**nnio* (reshuffled to sound nice) — a portable personal agent operating model and composable skills pack (modeled on [t3dotgg/tstack](https://github.com/t3dotgg/tstack)). Works across **Antigravity**, **Claude Code**, **Codex**, and **T3 Code**.

## What's Inside

### Always-On Rule (`rules/AGENTS.md`)
Defines the core collaboration contract:
- Reason directly as a thinking partner; never outsource core design; push back on quick fixes when something deeper is broken.
- Keep scope tight; favor deleting and restructuring over edge-case patches.
- Land consequential foundations (migrations, core architecture) together before fanning out.
- Route major buildouts through **`build`** and **`review`** using whichever worker backend is active for the repo (**`t3-worker`** for local/host T3 Code worktrees or **`cloud-worker`** for Anthropic Cloud), defaulting to **Opus 5.5** (`high` by default, `medium` for easy tasks).
- **Live verification only:** spin up the real server/system and show observed evidence (never run or write unit, integration, or e2e tests; affected evals are allowed for prompt/agent/harness changes).
- **Pull requests by default, with proof:** open a PR for finished changes with concrete observed proof (measurements, before/after screenshots, eval results, verbatim quotes, or live bug repros).

### Composable Skills (`skills/`)

| Skill | Invoke / Trigger | What It Does |
| :--- | :--- | :--- |
| **`second-opinion`** | `"ask fable"`, `"ask opus"`, `"get <model>'s take"` | Runs a **local** read-only `delegate_task` on the requested model's provider (never cloud) and synthesizes its view alongside yours. |
| **`build`** | Major buildouts / parallel workers | Backend-agnostic orchestrator: enforces the foundational-work gate, cuts a base integration branch with `.ai/WORKER_PLAN.md`, fans out strictly non-overlapping Opus 5.5 workers via `t3-worker` or `cloud-worker` with live-verification requirements, and monitors/steers them. |
| **`review`** | Integrating worker branches or independent review | Backend-agnostic reviewer/integrator: integrates single-PR worker branches (stripping `.ai/WORKER_PLAN.md`, rejecting tests & scope creep, opening the PR with proof) OR spawns fresh review workers from scratch and triages feedback into **Fix Now** vs. **Next Steps**. |
| **`t3-worker`** | Local/host T3 Code worktree workers | Thin transport primitive for T3 Code `delegate_task` (`isolation: "worktree"` for builders, `"shared"` for read-only reviews) with Opus 5.5 `high`/`medium` defaults and reactive wakeup. |
| **`cloud-worker`** | Direct cloud run or invoked by `build` / `review` | Thin transport primitive wrapping `cc_cloud.py` (`create`, `steer`, `inspect`, `wait`, `diff`, `list`) + `claude ultrareview` in Anthropic Cloud with Opus 5.5 `high`/`medium` defaults and non-destructive inspection. |
| **`ai-engineering`** | Designing AI pipelines or editing prompts, skills, tools, or harness context | Enforces single-source-of-truth instructions, static cached system prompts, cheap parallel model calls over brittle code/keyword heuristics, bottom-up design proposals, and paradigm-shift thinking. |
| **`evals`** | Building eval datasets or baselining, running, and iterating on evals | Enforces production-driven dataset curation (blind-reviewed golden labels, planted defects, refrain twins, verified code+LLM grading, app-agnostic adapters), production-faithful baselines, selective single-pass runs, one-issue-at-a-time iteration, holdouts, and multi-approach POC comparisons. |
| **`visualize`** | `"visualize"`, `"show me"`, `"give me a diagram"`, `"draw how X works"` | Produces crisp 2D SVG block diagrams with minimal component blocks, concise typed I/O schemas on connecting edges, explicit trust/infra boundaries, a self-contained legend + complete acronym glossary, and prose kept outside the diagram. |
| **`studio-web-craft`** | Designing or building marketing websites and desktop web apps | Studio-grade visual direction, anti-AI-slop craft (no floating bordered cards, sharp architectural geometry, crossing `+` hairlines, equal corner insets, 1-CTA above-the-fold discipline, authentic product previews, open ground layouts), and live visual verification. |

Skill dependencies:
- `build` dispatches through `t3-worker` or `cloud-worker` depending on the active repo profile.
- `review` dispatches through `t3-worker` or `cloud-worker` depending on the active repo profile.

## Per-Repo Worker Backends (`rules/profiles.local.md`)

Because `sambe` is public and target repos shouldn't have personal workflow config committed to them, repo → backend mappings live in a **gitignored** file: `rules/profiles.local.md`.

```bash
cp ~/code/sambe/rules/profiles.example.md ~/code/sambe/rules/profiles.local.md
# Edit rules/profiles.local.md with your repos, then re-run install.sh
~/code/sambe/install.sh
```

Backend resolution precedence:
1. Explicit instruction in the current chat (`"use cloud"`, `"run locally"`).
2. Repo-local `AGENTS.md` override, if present.
3. `rules/profiles.local.md` (auto-loaded in Antigravity and Claude Code; read on demand in other harnesses).
4. Otherwise, ask once before fanning out.

## Install

```bash
git clone <your-repo-url> ~/code/sambe
~/code/sambe/install.sh
```

`install.sh` is idempotent and creates symlinks (so `git pull` updates every harness immediately):
- **Antigravity:** symlinks the repo as a global plugin at `~/.gemini/config/plugins/sambe` (and T3 Code Antigravity provider configs), auto-loading `rules/*.md` and `skills/*`.
- **Claude Code:** symlinks each skill into `~/.claude/skills/`, removes legacy `cloud-build`/`cloud-review` symlinks, and includes `rules/AGENTS.md` (and `rules/profiles.local.md` when present) in `~/.claude/CLAUDE.md`.
- **Codex:** symlinks each skill into `~/.codex/skills/`, removes legacy symlinks, and links `~/.codex/AGENTS.md`.

Pass `--antigravity-only` to wire up only Antigravity.

## Requirements
- **For `t3-worker` / `second-opinion`:** T3 Code `delegate_task` and `orchestrator_capabilities`.
- **For `cloud-worker`:** Python 3.8+ (stdlib only—no pip packages required for `cc_cloud.py`) and an authenticated local `claude` CLI (`claude auth status` → `claude.ai`).
