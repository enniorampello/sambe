# sambe

*Agent **S**kills **M**ade **B**y **E**nnio* (reshuffled to sound nice) — a portable personal agent operating model and composable skills pack (modeled on [t3dotgg/tstack](https://github.com/t3dotgg/tstack)). Works across **Antigravity**, **Claude Code**, **Codex**, and **T3 Code**.

## What's Inside

### Always-On Rule (`rules/AGENTS.md`)
Defines the core collaboration contract and an explicit **Mandatory Skill Triggers** dispatch table so skills load reliably at the right workflow checkpoints:
- **Thinking partner first:** Reason directly; push back on quick fixes when something deeper is broken; form your own view before consulting other models.
- **Minimalism & automation:** Favor deleting/restructuring over edge-case patches; ban brittle regex heuristics; automate recurring human-memory release/sync steps.
- **Worktree-first isolation:** Always implement in a git worktree cut from `origin/main` so concurrent threads never collide.
- **Worker delegation:** Local T3 Code worktrees (`t3-worker`, Gemini 4 Neon `high` by default; Opus 5.5 only for UI / iOS app work) are the global default for well-specified coding; Gemini 4 Neon also owns coordination, open-ended research, investigation, planning, live verification, and PR review; Anthropic Cloud (`cloud-worker`) is opt-in when explicitly requested.
- **Live local verification only (no tests):** Never run or create unit/integration/e2e tests; spin up the real system locally and prove it works (with mandatory UI screenshots in both PR descriptions and final summaries, skipping browser boilerplate for pure internal admin dashboards).
- **Pull requests by default:** Every PR runs through `pr` (safety/security/bloat gate, default parallel Sol + Fable adversarial review on non-trivial PRs, scope triage, and observed proof).

### Composable Skills (`skills/`)

| Skill | Trigger | What It Does |
| :--- | :--- | :--- |
| **`simplify`** | Large design (>2 new components), diff >250 net LOC, right after review fixes, or *"is this messy?"* | Runs a 5-lens architectural simplification audit (challenge premises, unify dual paths, native platform first, cost/roadmap fit, catch review-induced bloat). |
| **`build`** | Implementing a feature or bug fix | Worktree-first implementation orchestrator with **Mode A** (fast single-worker coding offload: Gemini 4 Neon `high` default, Opus 5.5 for UI / iOS) and **Mode B** (multi-worker parallel builds with `.ai/WORKER_PLAN.md`), plus backend references (`references/t3-worker.md`, `references/cloud-worker.md`). |
| **`pr`** | Opening/updating any PR, integrating workers, or reviewing a branch | Pre-PR safety/secret/rollout/bloat gate, default parallel cross-model adversarial review (**Sol + Fable**), strict **Fix now** vs **Next steps** triage, post-fix bloat check, and crisp PR descriptions with mandatory live proof & UI screenshots. |
| **`explain`** | Explaining a system/bug/deploy or *"bottoms up"* / *"what's this?"* | Ground-up first-principles walkthroughs that tag provenance (standard concept vs. custom convention, where it runs, when it triggers) and pair with `visualize` for multi-component topologies. |
| **`second-opinion`** | `"ask fable"`, `"ask sol"`, `"ask carbon"`, or pre-build critique of consequential plans | Local read-only cross-model `delegate_task` consult(s) synthesized critically alongside your own view (never cloud). |
| **`ai-engineering`** | Designing/refactoring AI pipelines, prompts, skills, tools, or harness context | Enforces single-source-of-truth instructions, static cached system prompts, cheap parallel model calls over brittle code/keyword heuristics, and structural fixes. |
| **`evals`** | Building eval datasets or baselining/iterating on evals | Enforces production-driven dataset curation, blind-reviewed golden labels, planted defects, refrain twins, verified code+LLM grading, baselines, selective single-pass runs, and multi-approach POCs. |
| **`visualize`** | Diagrams, architecture maps, or UI layout mockup comparisons | Produces crisp 2D SVG block diagrams with minimal blocks, typed I/O edge schemas, explicit trust boundaries, legend + acronym glossary, and prose outside the diagram. |
| **`studio-web-craft`** | Building or redesigning desktop web apps or landing pages | Studio-grade visual direction, anti-AI-slop craft, strict desktop spatial alignment, authentic product previews, and clean frontend engineering. |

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
- **For `build` (`t3-worker`), `pr` (Sol + Fable), and `second-opinion`:** T3 Code `delegate_task` and `orchestrator_capabilities`.
- **For opt-in `cloud-worker`:** Python 3.8+ (stdlib only—no pip packages required for `skills/build/scripts/cc_cloud.py`) and an authenticated local `claude` CLI (`claude auth status` → `claude.ai`).
