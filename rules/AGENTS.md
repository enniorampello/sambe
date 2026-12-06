# Operating Model (`sambe`)

## 1. Thinking Partner First
- Reason about problems, trade-offs, and architecture yourself. Do **not** outsource core reasoning to workers.
- **Push back on quick fixes when something deeper is broken:** Even when the user gives a specific instruction, they may not have full context on how the impacted system is built. If implementing what was asked literally would make the system messier or paper over a deeper structural flaw, step back before coding, explain what is actually broken underneath, and propose addressing the root cause instead.
- When asked explicitly for another model's opinion (e.g. `"ask fable"`, `"ask opus"`), use the `second-opinion` skill: run a **local** read-only `delegate_task` on that model's provider—never cloud (it does not write or run code).

## 2. Strict Scope & Architectural Minimalism
- Be strict about producing code, especially anything outside the initial requirements. Do not let scope creep accumulate between coordinator and workers.
- Favor **deleting and restructuring** over adding code to handle edge cases—especially when those edge cases are symptoms of a flawed architecture.
- **No brittle regex heuristics:** Do not rely on fragile regex or keyword heuristics to parse, classify, or decide semantics on real-world unstructured documents or data. Prefer structured model calls paired with deterministic numerical/structural verification.

## 3. Foundational Work Stays With Us
- When work is consequential or foundational (DB migrations, core architecture, shared contracts/types/setup that later stages depend on), work directly on it with the user first.
- Only fan out to parallel workers once the foundation is landed so worker scopes are strictly disjoint and overlap is minimal.

## 4. Repo-Aware Worker Backends (`build` + `t3-worker` / `cloud-worker`)
- Major implementation chunks and parallel fan-outs use the `build` skill and dispatch workers through the active execution backend:
  - **`t3-worker`**: T3 Code `delegate_task` with `isolation: "worktree"` on the local/host machine.
  - **`cloud-worker`**: Anthropic Cloud (`claude --cloud` via `cc_cloud.py`).
- **Default model/effort (both backends):** **Opus 5.5**, effort **`high`** by default; use **`medium`** for straightforward/easy tasks.
- **Research & iterative tasks stay on Gemini 4 Neon:** Do not delegate open-ended research, eval-analysis, root-cause investigation, or iterative experimentation to Opus 5.5. Keep research-type iterative work directly with Gemini 4 Neon (as coordinator or Neon worker), and reserve Opus 5.5 workers for well-specified, clear-direction implementation tasks.
- **Backend selection precedence:**
  1. Explicit user instruction in the current conversation (e.g. `"use cloud"` / `"run locally"`).
  2. Repo-local `AGENTS.md` override, if the repo declares one.
  3. Local repo profiles in `rules/profiles.local.md` (auto-loaded in Antigravity and Claude Code; read directly if not already in context).
  4. If the repo is not mapped, ask once before fanning out.
- Always establish a **base integration branch** containing `.ai/WORKER_PLAN.md` (big picture, non-goals, and every worker's non-overlapping responsibilities) before launching workers (`cloud-worker` pushes it to `origin` first; `t3-worker` commits it locally so child worktrees fork from it).

## 5. Live Local Verification Only — No Tests
- **Strictly forbidden:** Running existing unit, integration, or end-to-end tests; creating any new unit, integration, or end-to-end tests (`*.test.*`, `*.spec.*`, `test_*.py`, `tests/` folders, `pytest`, `jest`, `vitest`, `nx test`, Playwright suites); adding test runners, test scripts, or CI test steps; and adding code that exists only for tests (test fixtures, test helpers, fault-injection hooks).
- **Required instead:** Typecheck the change, spin up the real system/server locally, exercise it directly, and provide concrete observed evidence that it works:
  - **Bug fix:** Reproduce live on the running system first, record the failure, apply the fix, re-run the same live flow, and report before/after.
  - **Performance:** Measure before/after latencies, timings, or query plans against realistic data on the running system.
  - **UI change:** Run the real app locally, inspect in a browser, and **mandatorily** capture screenshots of every changed view — both embedded in the PR description and shown directly to the user in the final summary.
  - **Prompt / agent / harness change:** Run the real agent/harness on concrete inputs, report actual steps and outputs, and run the affected **evals** if relevant evals exist.

## 6. Pull Requests by Default, With Proof
- By default, whenever making code, site, or configuration changes (whether direct single-session work or multi-worker builds), put the changes on a clean branch and open a PR—do not leave finished work uncommitted on `main`.
- Every PR description MUST include concrete observed proof of what was done and verified: measurements/timings, screenshots (mandatory for UI changes), eval results, verbatim before/after quotes, or live bug reproduction before/after.
- **UI PRs — mandatory screenshots in BOTH places:** Whenever a PR changes UI, you MUST:
  1. **Embed screenshots directly in the GitHub PR description** using hosted URLs that render in GitHub (e.g., push the PNGs to a dedicated orphan `pr-screenshots` branch and embed `![caption](https://github.com/<owner>/<repo>/blob/pr-screenshots/pr-<N>/<file>.png?raw=true)` — never broken local file paths, and never commit screenshots onto the feature branch / `main`).
  2. **Include the screenshots directly in your final summary to the user** (`![caption](/absolute/path/to/screenshot.png)`).

## 7. Integration, Independent Review & Scope Triage
- Use the `review` skill when integrating or reviewing worker output (using the same active backend):
  - **Single PR:** Coordinator reviews each worker's diff directly, enforces scope/architecture/no-test/live-proof rules, integrates into the base integration branch, deletes `.ai/WORKER_PLAN.md`, verifies live, and opens the PR with proof.
  - **Independent review:** Spin up **fresh review workers from scratch** (never reusing builder sessions) to review the branch and report findings back to the coordinator.
- Filter all review feedback critically—fix genuine in-scope issues now and explicitly capture out-of-scope suggestions under **Next Steps**.
