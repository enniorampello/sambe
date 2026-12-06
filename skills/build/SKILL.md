---
name: build
description: >-
  Use for major feature buildouts, bug fixes, or multi-worker parallel work
  across either worker backend (`t3-worker` for local/host T3 Code worktrees or
  `cloud-worker` for Anthropic Cloud). Enforces foundational work first, cuts a
  shared base integration branch with `.ai/WORKER_PLAN.md`, launches
  non-overlapping Opus 5.5 workers with live-server verification (and zero
  unit/integration/e2e tests), and monitors them to completion.
---

# Build (Coordinated Multi-Worker Execution)

This skill orchestrates major implementation work using whichever worker backend is active for the current repository (per `rules/AGENTS.md` §4 and `rules/profiles.local.md`):
- **`t3-worker`**: Local/host T3 Code `delegate_task` (`isolation: "worktree"`).
- **`cloud-worker`**: Anthropic Cloud (`cc_cloud.py`).

Read the active backend skill (`t3-worker` or `cloud-worker`) before launching workers.

## Step 1: Foundational Work Gate (Stay With the User First)

Before spinning up any workers, check whether the task has **consequential foundational work** that multiple downstream pieces depend on:
- Database schema changes or migrations
- Core architecture, folder/module structure, or shared interfaces/types
- Auth, routing, or environment/infra setup

**If yes:** Design and build that foundation **directly with the user first** (keeping scope minimal; deleting/restructuring rather than layering workarounds). Do not fan out parallel workers onto an unstable or undecided foundation.

## Step 2: Partition Into Strictly Non-Overlapping Workstreams

Design the worker split so **no two workers edit the same files or own overlapping responsibilities**:
- Assign each worker an explicit list of owned paths/modules.
- Specify shared read-only contracts (types, API signatures, DB schema) already landed on the base branch.
- Choose effort per worker (Opus 5.5 on both backends):
  - **`high`** (default) for substantive features, refactors, or tricky bug fixes.
  - **`medium`** for straightforward, well-bounded tasks.

## Step 3: Create the Base Integration Branch With `.ai/WORKER_PLAN.md`

1. Cut a base integration branch from the landed foundation (for example, `feat/<slug>-base`) and check it out locally.
2. Create `.ai/WORKER_PLAN.md` using [worker-plan-template.md](./resources/worker-plan-template.md). It MUST include:
   - **Big Picture & Goal** (what we are building and why)
   - **Explicit Non-Goals / Out of Scope** (strict anti-scope-creep boundary)
   - **Shared Architecture & Contracts** (what is already landed on this base branch)
   - **Worker Roster & Non-Overlapping Ownership** (every worker's name, owned paths, read-only dependencies, and exact deliverables—so every worker knows what the others are doing)
   - **Hard Engineering Rules** (no scope creep; favor deletion/restructuring over edge-case patches; **NO running or creating unit/integration/e2e tests**; **MUST spin up the real system locally and provide live verification evidence**)
3. **Commit `.ai/WORKER_PLAN.md`** on the base integration branch before launching any workers:
   - **`t3-worker`:** Local commit is required because `delegate_task(..., isolation: "worktree")` forks from the parent's current HEAD commit (uncommitted edits stay out). Pushing is optional until PR time.
   - **`cloud-worker`:** Commit **and push the base integration branch to `origin`** before launching, because `claude --cloud` clones from the remote branch.

## Step 4: Spin Up Workers via the Active Backend

Launch one worker per workstream using the active backend (`t3-worker` or `cloud-worker`), defaulting to **Opus 5.5** (`high` effort, or `medium` for easy tasks).

Every worker prompt MUST include:
1. **Read `.ai/WORKER_PLAN.md` first** to understand the full architecture, non-goals, and what other workers own.
2. **Your exact assignment & strict file/module boundaries** (do not touch files owned by other workers or add unrequested features).
3. **Architecture discipline:** Favor deleting and restructuring over adding edge-case code.
4. **Verification rule (non-negotiable):**
   - **FORBIDDEN:** Do NOT run existing unit tests, integration tests, or end-to-end tests, and do NOT write any new unit, integration, or e2e tests.
   - **REQUIRED:** Typecheck and spin up the real application/server locally, exercise your change directly, and include concrete observed proof in your final summary (live before/after bug repro, real perf measurements/query plans, real browser screenshots saved as PNGs for any UI change — required for both the PR description and final user summary — or live agent runs + affected evals if evals exist for the changed area).
5. **Handoff:** Commit your changes on your worker branch (and push if using `cloud-worker`), report the branch/commit SHA + observed verification evidence + any open questions, and follow the backend's completion handoff (`CLOUD_TASK_DONE` for `cloud-worker`; concise final summary for `t3-worker`).

Report the launched worker names and handles (child thread / task IDs for `t3-worker`; session IDs and `https://claude.ai/code/...` URLs for `cloud-worker`) to the user.

## Step 5: Monitor, Steer & Hand Off to `review`

- **`t3-worker`:** Let async delegates wake you up reactively (never poll `task_status` or sleep). Cancel/replace an off-track worker with `task_cancel`.
- **`cloud-worker`:** Run a background `cc_cloud.py wait <id1> <id2> ... --until-regex 'CLOUD_TASK_DONE' --interval 20 --timeout 900`; steer off-track workers mid-flight with `cc_cloud.py steer`.
- Once workers finish, switch to the **`review`** skill to review diffs, verify live evidence, integrate (or run fresh independent review workers), triage feedback, and open the PR with proof.
