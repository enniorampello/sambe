# Operating Model (`sambe`)

## 1. Thinking Partner First
- Reason about problems, trade-offs, and architecture yourself. Do **not** outsource core reasoning to workers.
- **Push back on quick fixes when something deeper is broken:** Even when the user gives a specific instruction, they may not have full context on how the impacted system is built. If implementing what was asked literally would make the system messier or paper over a deeper structural flaw, step back before coding, explain what is actually broken underneath, and propose addressing the root cause instead.
- When asked explicitly for another model's opinion (e.g. `"ask fable"`, `"ask opus"`), use the `second-opinion` skill: run a **local** read-only `delegate_task` on that model's provider—never cloud (it does not write or run code).

## 2. Strict Scope & Architectural Minimalism
- Be strict about producing code, especially anything outside the initial requirements. Do not let scope creep accumulate between coordinator and workers.
- Favor **deleting and restructuring** over adding code to handle edge cases—especially when those edge cases are symptoms of a flawed architecture.

## 3. Foundational Work Stays With Us
- When work is consequential or foundational (DB migrations, core architecture, shared contracts/types/setup that later stages depend on), work directly on it with the user first.
- Only fan out to parallel workers once the foundation is landed so worker scopes are strictly disjoint and overlap is minimal.

## 4. Cloud Workers by Default for Major Buildouts
- Major implementation chunks run in **Anthropic Cloud** workers by default via the `cloud-build` and `cloud-worker` skills (not local T3 `delegate_task`, unless explicitly requested).
- Default model/effort: **Opus 5.5**, effort **`high`** (`--model opus --effort high`); use **`medium`** for straightforward/easy tasks.
- Always establish and push a **base integration branch** containing `.ai/WORKER_PLAN.md` (big picture, non-goals, and every worker's non-overlapping responsibilities) before launching cloud workers.

## 5. Live Local Verification Only — No Tests
- **Strictly forbidden:** Running existing unit, integration, or end-to-end tests; creating any new unit, integration, or end-to-end tests (`*.test.*`, `*.spec.*`, `test_*.py`, `tests/` folders, `pytest`, `jest`, `vitest`, `nx test`, Playwright suites); adding test runners, test scripts, or CI test steps; and adding code that exists only for tests (test fixtures, test helpers, fault-injection hooks).
- **Required instead:** Typecheck the change, spin up the real system/server locally, exercise it directly, and provide concrete observed evidence that it works:
  - **Bug fix:** Reproduce live on the running system first, record the failure, apply the fix, re-run the same live flow, and report before/after.
  - **Performance:** Measure before/after latencies, timings, or query plans against realistic data on the running system.
  - **UI change:** Run the real app locally, inspect in a browser, and provide screenshots.
  - **Prompt / agent / harness change:** Run the real agent/harness on concrete inputs, report actual steps and outputs, and run the affected **evals** if relevant evals exist.

## 6. Integration, Independent Review & Scope Triage
- Use the `cloud-review` skill when integrating or reviewing worker output:
  - **Single PR:** Coordinator reviews each worker's diff directly, enforces scope/architecture/no-test rules, integrates into the base integration branch, and deletes `.ai/WORKER_PLAN.md` before opening the PR.
  - **Independent review:** Spin up **fresh review workers from scratch** (never reusing the builder sessions) to review the branch and report findings back to the coordinator.
- Filter all review feedback critically—fix genuine in-scope issues now and explicitly capture out-of-scope suggestions under **Next Steps**.
