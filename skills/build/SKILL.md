---
name: build
description: >-
  Read BEFORE implementing any feature or bug fix—whether offloading a single
  well-specified task to a worker in a worktree (Gemini 4 Neon high by default;
  Opus 5.5 only for UI / iOS app work) OR fanning out a multi-worker parallel
  build with `.ai/WORKER_PLAN.md`. Enforces worktree-first isolation,
  coordinator-owned verification/review, zero unit/integration/e2e tests, and
  handoff to `pr`.
---

# Build (Worktree-First Implementation & Worker Offloading)

This skill orchestrates implementation work using **`t3-worker` (local T3 Code `delegate_task` with `isolation: "worktree"`) as the global default**, with **`cloud-worker` (Anthropic Cloud via `cc_cloud.py`) strictly opt-in** when the user explicitly asks (e.g., *"in cc cloud"*, *"use cloud"*).

Read the matching backend reference before launching workers:
- **Default:** [references/t3-worker.md](./references/t3-worker.md)
- **Opt-in cloud:** [references/cloud-worker.md](./references/cloud-worker.md)

---

## First: Should This Be Delegated?

- **Stay single-agent on Gemini 4 Neon (do NOT delegate) when:**
  - The task is open-ended research, root-cause investigation, eval analysis, or iterative experimentation.
  - The user wants hands-on, component-by-component interactive UI/UX iteration.
  - The change is a tiny quick edit (<~30 lines) where spawning a worker adds pure overhead.
- **Otherwise, delegate coding to a worktree worker—defaulting to Gemini 4 Neon (`high` `thought_level`; `medium` for straightforward tasks), and reserving Opus 5.5 (`high` / `medium` effort) strictly for UI / iOS app work**—while **you (the coordinator) keep**:
  1. Exploration, architecture, and planning (use `second-opinion` for a quick Fable/Carbon/Sol critique before coding on consequential designs).
  2. Live end-to-end verification (running the real server, browser, mobile simulator, or real agent loop).
  3. Final diff audit, complexity check (`simplify`), dual-model review, and PR creation (`pr`).

---

## Mode A: Single-Feature Offload (Default — Zero Ceremony)

Use this for standard features and bug fixes that fit cleanly in one worker without needing `.ai/WORKER_PLAN.md`:

1. **Worktree-first isolation:** Never edit the shared default checkout. Ensure the worktree/branch is cut cleanly from `origin/main` (or the user's requested base). If you are already in a clean feature worktree with any foundational plumbing committed on `HEAD`, `delegate_task(..., isolation: "worktree")` forks directly from `HEAD`.
2. **Brief the worker strictly** (Gemini 4 Neon `high` by default; Opus 5.5 only for UI / iOS app work):
   - Exact goal, files/surfaces in scope, explicit non-goals, and any locked contracts/decisions.
   - Architecture discipline: favor deleting/restructuring over defensive edge-case patches; no brittle regex heuristics; no internal jargon in user-facing UI.
   - **Hard verification rule:** **NEVER** run or create unit/integration/e2e tests; typecheck and verify live locally (note whether coordinator will handle Simulator/Playwright screenshots after integration).
   - Commit cleanly on the worktree branch and report: branch name, HEAD commit SHA, files changed, observed verification results, and open questions.
3. **Wait reactively** (never poll `task_status` or sleep).
4. **Integrate, verify live, and hand off to `pr`** (cherry-pick/merge the worker commit into your feature branch, run live verification + capture any required screenshots yourself, run `simplify` if diff is large, then follow `pr`).

---

## Mode B: Multi-Worker Parallel Build

Use this when a larger feature splits cleanly into 2+ independent workstreams or parallel PRs:

### Step 1: Foundational Work Gate (Stay With the User First)
Before fanning out, land any consequential foundation directly with the user first (DB migrations, core architecture, shared types/contracts, auth/routing/infra setup). Never fan out onto an undecided foundation.

### Step 2: Partition Into Strictly Non-Overlapping Workstreams
- Assign each worker an explicit list of owned paths/modules so **no two workers edit the same files**.
- Specify shared read-only contracts already landed on the base branch.
- Pick model & effort per worker (**Gemini 4 Neon `high`** default; `medium` for straightforward tasks; **Opus 5.5 `high`/`medium`** only for UI / iOS app workstreams).

### Step 3: Base Integration Branch With `.ai/WORKER_PLAN.md`
1. Cut a base integration branch from the landed foundation (e.g., `feat/<slug>-base`).
2. Create `.ai/WORKER_PLAN.md` using [resources/worker-plan-template.md](./resources/worker-plan-template.md) containing: Big Picture, Explicit Non-Goals, Shared Architecture & Contracts, Worker Roster & Non-Overlapping Ownership, and Hard Engineering Rules (no tests, live verification only, zero scope creep).
3. **Commit `.ai/WORKER_PLAN.md` on HEAD** before launching workers (`t3-worker` forks from local HEAD; `cloud-worker` requires pushing the base branch to `origin` first).

### Step 4: Launch, Monitor & Hand Off to `pr`
- Launch one worker per workstream via the active backend (`t3-worker` default, `cloud-worker` only if requested), instructing every worker to read `.ai/WORKER_PLAN.md` first, obey file ownership, write zero tests, verify live, and commit cleanly.
- Report launched worker handles (child thread links / task IDs, or cloud session URLs) to the user.
- Wait reactively (`t3-worker`) or via background `cc_cloud.py wait` (`cloud-worker`); cancel/steer off-track workers promptly.
- Once workers finish, switch to **`pr`** to inspect diffs, strip `.ai/WORKER_PLAN.md`, verify live, run Sol + Fable review, and open the PR with proof.
