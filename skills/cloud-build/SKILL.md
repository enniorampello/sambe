---
name: cloud-build
description: >-
  Use for major feature buildouts, bug fixes, or multi-worker parallel work in
  Anthropic Cloud. Enforces foundational work first, cuts a shared base
  integration branch with `.ai/WORKER_PLAN.md`, launches non-overlapping Opus
  5.5 cloud workers with live-server verification (and zero unit/integration/e2e
  tests), and monitors them to completion.
---

# Cloud Build (Coordinated Multi-Worker Execution)

This skill orchestrates major implementation work in Anthropic Cloud using `cloud-worker` ([cc_cloud.py](../cloud-worker/scripts/cc_cloud.py)).

## Step 1: Foundational Work Gate (Stay With the User First)

Before spinning up any cloud workers, check whether the task has **consequential foundational work** that multiple downstream pieces depend on:
- Database schema changes or migrations
- Core architecture, folder/module structure, or shared interfaces/types
- Auth, routing, or environment/infra setup

**If yes:** Design and build that foundation **directly with the user first** (keeping scope minimal; deleting/restructuring rather than layering workarounds). Do not fan out parallel workers onto an unstable or undecided foundation.

## Step 2: Partition Into Strictly Non-Overlapping Workstreams

Design the worker split so **no two workers edit the same files or own overlapping responsibilities**:
- Assign each worker an explicit list of owned paths/modules.
- Specify shared read-only contracts (types, API signatures, DB schema) already landed on the base branch.
- Choose effort per worker:
  - **`high`** (default, Opus 5.5) for substantive features, refactors, or tricky bug fixes.
  - **`medium`** (Opus 5.5) for straightforward, well-bounded tasks.

## Step 3: Create & Push the Base Integration Branch With `.ai/WORKER_PLAN.md`

1. Cut a base integration branch from the landed foundation (for example, `feat/<slug>-base`) and check it out locally.
2. Create `.ai/WORKER_PLAN.md` using [worker-plan-template.md](./resources/worker-plan-template.md). It MUST include:
   - **Big Picture & Goal** (what we are building and why)
   - **Explicit Non-Goals / Out of Scope** (strict anti-scope-creep boundary)
   - **Shared Architecture & Contracts** (what is already landed on this base branch)
   - **Worker Roster & Non-Overlapping Ownership** (every worker's name, owned paths, read-only dependencies, and exact deliverables—so every worker knows what the others are doing)
   - **Hard Engineering Rules** (no scope creep; favor deletion/restructuring over edge-case patches; **NO running or creating unit/integration/e2e tests**; **MUST spin up the real system locally and provide live verification evidence**)
3. Commit `.ai/WORKER_PLAN.md` and **push the base integration branch to `origin`** before launching any workers.
   - Because `claude --cloud` clones the repo at the current remote branch, every cloud worker automatically starts from this exact commit and can read `.ai/WORKER_PLAN.md` immediately.

## Step 4: Spin Up Cloud Workers (`cloud-worker`)

Verify `claude auth status` is logged in, then launch one cloud worker per workstream with `cc_cloud.py create`:

- Default flags: `--model opus --effort high` (or `--effort medium` for easy tasks) and `--name "<slug>-<worker-name>"`.
- Every worker prompt MUST include:
  1. **Read `.ai/WORKER_PLAN.md` first** to understand the full architecture, non-goals, and what other workers own.
  2. **Your exact assignment & strict file/module boundaries** (do not touch files owned by other workers or add unrequested features).
  3. **Architecture discipline:** Favor deleting and restructuring over adding edge-case code.
  4. **Verification rule (non-negotiable):**
     - **FORBIDDEN:** Do NOT run existing unit tests, integration tests, or end-to-end tests, and do NOT write any new unit, integration, or e2e tests.
     - **REQUIRED:** Spin up the real application/server locally, exercise your change directly, and include concrete observed evidence in your final summary (live before/after bug repro, real perf measurements/query plans, UI screenshots, or live agent runs + affected evals if evals exist for the changed area).
  5. **Handoff:** Commit and push your changes to your cloud branch, include your observed verification evidence and any open questions, and end your final response with `CLOUD_TASK_DONE`.

Report the launched worker names, session IDs, and `https://claude.ai/code/...` URLs to the user.

## Step 5: Monitor, Steer & Hand Off to `cloud-review`

1. Run a background `cc_cloud.py wait <id1> <id2> ... --until-regex 'CLOUD_TASK_DONE' --interval 20 --timeout 900` so you wake up automatically when workers finish.
2. If you inspect a worker mid-flight and see scope creep, overlapping edits, or written tests, steer it immediately with `cc_cloud.py steer <session_id> "..."`.
3. Once workers finish, switch to the **`cloud-review`** skill to review diffs, verify live evidence, integrate (or run fresh independent review workers), and triage feedback.
