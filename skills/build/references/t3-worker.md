# T3 Worker (`delegate_task`) — Default Backend Reference

Runs isolated child workers directly on the current host machine (laptop or remote dev box) using T3 Code's `delegate_task` tool. This is the **global default** backend for `build`, `pr`, and `second-opinion`.

## Defaults
- **Model:** **Gemini 4 Neon** (`gemini-4-neon`) by default; **Opus 5.5** (`claude-opus-5-5`) **only for UI / iOS app work**.
- **Effort / Thought Level:** **`high`** by default (`{ thought_level: "high" }` for Neon; `{ effort: "high" }` for Opus 5.5); use **`medium`** for straightforward/easy tasks.
- **Isolation:**
  - `isolation: "worktree"` for implementation workers (forks a fresh git worktree from the parent's current HEAD commit; uncommitted edits stay out).
  - `isolation: "shared"` for read-only review or research workers.

## 1. Resolve Provider & Model (`orchestrator_capabilities`)

Call `orchestrator_capabilities` once per thread before the first `delegate_task` (and again only after an error or provider change):
- **Default (`gemini-4-neon`):** Use the enabled `antigravity` provider instance offering `gemini-4-neon` with `{ thought_level: "high" }` (or `"medium"` for straightforward tasks).
- **UI / iOS app work (`claude-opus-5-5`):** Prefer an enabled `driverKind: "claudeAgent"` provider instance offering `claude-opus-5-5`, setting `target.options` to its advertised effort option (e.g. `{ effort: "high" }` or `{ effort: "medium" }`). If `claudeAgent` is unavailable and another enabled provider offers `claude-opus-5-5`, use its advertised `providerInstanceId` and option key (e.g. `thought_level`).
- If the requested model or provider is unavailable, stop and report it—**never** silently substitute a different model or fall back to another tool.

## 2. Launch an Implementation Worker

Before launching with `isolation: "worktree"`, ensure the base integration branch (and `.ai/WORKER_PLAN.md` for multi-worker builds) is **committed** on HEAD—uncommitted files are not copied into child worktrees.

Call `delegate_task`:
- `role: "implementation"`
- `isolation: "worktree"`
- `mode: "async"` (default; only use `"wait"` if the current turn strictly needs the result immediately)
- `title: "<short-title>"`
- `target: { providerInstanceId, model: "gemini-4-neon", options: { thought_level: "high" } }` (or `model: "claude-opus-5-5"` with `{ effort: "high" }` for UI / iOS app work)
- **Mandatory coding-worker rules in `task`:**
  1. Never include secrets or API keys in `task`.
  2. Read `.ai/WORKER_PLAN.md` (when present) and stay strictly within your assigned paths/scope; favor deleting and restructuring over edge-case patches.
  3. **NEVER** run existing unit, integration, or end-to-end tests, and **NEVER** write new unit, integration, or end-to-end tests.
  4. **MUST** typecheck, spin up the real system/server locally, exercise the change directly, and report concrete observed proof (live before/after bug repro, real perf measurements/query plans, saved browser screenshots for any UI change — required for both the PR description and final user summary — or live agent runs + affected evals when evals exist).
  5. Commit your changes on your worktree branch and return: branch name, HEAD commit SHA, files changed, observed verification proof, and any open questions. Do not open or watch PRs unless explicitly asked (delegated children never watch PRs).

Keep each returned `taskId` (and child thread link) for reference.

## 3. Reactive Wakeup & Cancellation

- **Never poll** running delegates (`task_status`, `sleep`, watchers, or timers). End your turn or do other work and wait for the completion wakeup.
- Once notified that a delegate finished, read its final summary via `task_status` (or `t3_thread_read` if you need full details).
- To stop a delegate you are replacing or no longer need, call `task_cancel` (never `t3_thread_interrupt` on a child thread).

## 4. Inspecting & Integrating Worktree Output

- Inspect the worker's committed diff against your base branch directly with `git log` / `git diff <base-branch>..<worker-branch>`.
- Merge or cherry-pick approved commits into `<base-integration-branch>`, verify the integrated system live, delete `.ai/WORKER_PLAN.md`, and open the PR with proof from the coordinator thread.

## 5. Fresh Review Workers

- Every independent review or re-check MUST be a **new** `delegate_task` (`role: "review"`, `isolation: "shared"`, per `pr` / `second-opinion`)—**never** reuse the builder's child thread via `t3_thread_send`.
- Explicitly instruct review workers: read-only, do not edit files, do not run tests, and return concise severity-tagged findings.
- Fix small review findings yourself; only launch a new implementation delegate for substantial changes.
