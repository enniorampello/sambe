# Worker Plan: <Feature / Initiative Title>

> Temporary coordination file for parallel workers on `<base-integration-branch>`.
> **Delete this file before opening the final PR.**

## 1. Big Picture & Goal
<2-4 sentences describing the problem we are solving and the target end state.>

## 2. Explicit Non-Goals (Out of Scope)
- <Thing we are intentionally NOT building in this pass>
- <Edge case or follow-up explicitly deferred to Next Steps>

## 3. Foundation Already Landed on This Branch
- <Key files, migrations, shared types/interfaces, or architecture already committed here>

## 4. Worker Roster & Ownership (Strictly Non-Overlapping)

| Worker | Model / Effort | Owned Paths (Writable) | Dependencies (Read-Only) | Deliverable | Live Verification Required |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `<worker-1>` | Gemini 4 Neon / `high` | `<paths>` | `<shared contracts>` | `<concise deliverable>` | `<how to run server & prove it works>` |
| `<worker-2>` | Opus 5.5 / `high` *(UI / iOS only)* | `<paths>` | `<shared contracts>` | `<concise deliverable>` | `<how to run app & capture screenshots>` |

## 5. Non-Negotiable Rules for All Workers
1. **Zero overlap:** Only edit files within your owned paths above. If a shared contract needs a change, stop and report it rather than editing another worker's area.
2. **Strict scope & minimalism:** Implement only what is required. Favor **deleting and restructuring** over adding code to patch around edge cases.
3. **NO tests:** Do **not** run existing unit, integration, or end-to-end tests, and do **not** create any new unit, integration, or end-to-end tests.
4. **Live local verification required:** Typecheck, spin up the real server/system locally, exercise your change directly, and report concrete observed evidence in your final summary:
   - Bug fix → live before/after reproduction on the running system
   - Performance → real before/after timings / query plans on realistic data
   - UI change → saved PNG screenshots from the running app in a browser (mandatory for both the PR description and the final summary to the user)
   - Prompt / agent / harness change → live agent steps/outputs + affected evals (if evals exist)
5. **Completion:** Commit your changes on your worker branch (and push + end with `CLOUD_TASK_DONE` when running on `cloud-worker`), and return your branch/commit SHA plus your observed verification proof.
