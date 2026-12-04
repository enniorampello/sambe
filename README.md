# sambe

*Agent **S**kills **M**ade **B**y **E**nnio* (reshuffled to sound nice) — a portable personal agent operating model and composable skills pack (modeled on [t3dotgg/tstack](https://github.com/t3dotgg/tstack)). Works across **Antigravity**, **Claude Code**, **Codex**, and **T3 Code**.

## What's Inside

### Always-On Rule (`rules/AGENTS.md`)
Defines the core collaboration contract:
- Reason directly as a thinking partner; never outsource core design.
- Keep scope tight; favor deleting and restructuring over edge-case patches.
- Land consequential foundations (migrations, core architecture) together before fanning out.
- Route major buildouts to Anthropic Cloud workers (**Opus 5.5**, `high` by default, `medium` for easy tasks).
- **Live verification only:** spin up the real server/system and show observed evidence (never run or write unit, integration, or e2e tests; affected evals are allowed for prompt/agent/harness changes).

### Composable Skills (`skills/`)

| Skill | Invoke / Trigger | What It Does |
| :--- | :--- | :--- |
| **`second-opinion`** | `"ask fable"`, `"ask opus"`, `"get <model>'s take"` | Runs a **local** read-only `delegate_task` on the requested model's provider (never cloud) and synthesizes its view alongside yours. |
| **`cloud-worker`** | Direct cloud run or invoked by `cloud-build` / `cloud-review` | Wraps `cc_cloud.py` (`create`, `steer`, `inspect`, `wait`, `diff`, `list`) + `claude ultrareview` with Opus 5.5 `high`/`medium` defaults and non-destructive inspection. |
| **`cloud-build`** | Major buildouts / parallel cloud workers | Enforces the foundational-work gate, cuts & pushes a base integration branch with `.ai/WORKER_PLAN.md`, fans out strictly non-overlapping cloud workers with live-verification requirements, and monitors/steers them. |
| **`cloud-review`** | Integrating worker branches or independent review | Integrates single-PR worker branches (stripping `.ai/WORKER_PLAN.md`, rejecting tests & scope creep) OR spawns fresh review workers from scratch and triages feedback into **Fix Now** vs. **Next Steps**. |
| **`ai-engineering`** | Designing AI pipelines or editing prompts, skills, tools, or harness context | Enforces single-source-of-truth instructions, static cached system prompts, cheap parallel model calls over brittle code/keyword heuristics, bottom-up design proposals, and paradigm-shift thinking. |
| **`evals`** | Building eval datasets or baselining, running, and iterating on evals | Enforces production-driven dataset curation (blind-reviewed golden labels, planted defects, refrain twins, verified code+LLM grading, app-agnostic adapters), production-faithful baselines, selective single-pass runs, one-issue-at-a-time iteration, holdouts, and multi-approach POC comparisons. |
| **`visualize`** | `"visualize"`, `"show me"`, `"give me a diagram"`, `"draw how X works"` | Produces crisp 2D SVG block diagrams with minimal component blocks, concise typed I/O schemas on connecting edges, explicit trust/infra boundaries, a self-contained legend + complete acronym glossary, and prose kept outside the diagram. |

Skill dependencies:
- `cloud-build` uses `cloud-worker`.
- `cloud-review` uses `cloud-worker`.

## Install

```bash
git clone <your-repo-url> ~/code/sambe
~/code/sambe/install.sh
```

`install.sh` is idempotent and creates symlinks (so `git pull` updates every harness immediately; re-run `install.sh` when adding new skills):
- **Antigravity & T3 Code:** symlinks `rules/AGENTS.md` to `~/.gemini/AGENTS.md` and each skill into `~/.gemini/config/skills/` (the exact user-config paths T3 Code automatically mirrors into every existing and newly created Antigravity profile), and cleans up any legacy plugin symlinks or standalone `~/.gemini/config/skills/claude-cloud`.
- **Claude Code:** symlinks each skill into `~/.claude/skills/` and adds an `@~/code/sambe/rules/AGENTS.md` include to `~/.claude/CLAUDE.md` (automatically when `~/.claude` exists).
- **Codex:** symlinks `rules/AGENTS.md` to `~/.codex/AGENTS.md` and each skill into `~/.codex/skills/` (when `~/.codex` exists).

Pass `--antigravity-only` to wire up only Antigravity.

## Requirements
- Python 3.8+ (stdlib only—no pip packages required for `cc_cloud.py`).
- Authenticated local `claude` CLI (`claude auth status` → `claude.ai`) for Anthropic Cloud skills.
- T3 Code `delegate_task` / `orchestrator_capabilities` for `second-opinion`.
