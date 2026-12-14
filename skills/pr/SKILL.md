---
name: pr
description: >-
  Read BEFORE opening or significantly updating ANY pull request (single-agent
  or multi-worker), when integrating completed worker branches, or whenever
  reviewing a branch/PR. Enforces pre-PR security/rollout/bloat gates,
  reviewer selection, scope triage, live proof, and
  mandatory UI screenshots in both the PR description and final summary.
---

# PR (Opening, Proving, Reviewing & Integrating Pull Requests)

This is the single canonical workflow for shipping code, integrating worker branches, and reviewing PRs.

Whoever owns the PR runs this workflow end-to-end, whether an interactive agent or an autonomous worker.

## Step 1: Integrate Worker Branches (Multi-Worker Builds Only)
If this PR integrates work from delegated workers:
1. Inspect each worker's committed diff without polluting your tree (`git log` / `git diff <base>..<worker-branch>`, or `cc_cloud.py inspect` / `diff` for cloud workers).
2. Enforce every hard gate before merging/cherry-picking onto `<base-integration-branch>`:
   - **Zero forbidden tests:** Delete/reject any new unit, integration, or e2e test files/cases.
   - **Zero scope creep & no overlap violations:** Stay strictly within requirements and assigned paths.
   - **Live verification evidence present:** Verify the integrated system locally yourself.
3. **Delete `.ai/WORKER_PLAN.md`** (and `.ai/` if empty) so temporary coordination docs never land on `main`.

## Step 2: Pre-PR Safety, Security & Complexity Gate (All PRs)
Before opening the PR, audit the full diff against these 5 checks:
1. **Complexity check:** Look for duplicate paths and unnecessary glue. For diffs over 250 net LOC or spanning multiple layers, non-Astra models also run `simplify`.
2. **Secret & trust-boundary isolation:** If the PR touches credentials, tokens, OAuth grants, SQL/shell execution, or untrusted external inputs, verify untrusted agents/prompts cannot read raw secrets or execute destructive/unintended actions.
3. **Rollout, migration & flag safety:**
   - Can code deploy before its DB migration applies? (Keep migrations in a separate PR if repo conventions require it.)
   - Are new user-facing UI/behaviors gated so unrolled users never see broken/unreleased surfaces?
   - Check downstream callers for unintended side effects.
4. **No manual human steps:** If the change introduces a recurring bump/publish/sync requirement, automate it in CI/scripts rather than documenting a reminder.
5. **No forbidden tests:** Confirm zero new/modified unit, integration, or e2e tests snuck into the diff.

## Step 3: Live Verification & Mandatory Proof
Verify the real system locally (never unit/integration/e2e test suites) and prepare concrete proof for the PR body:
- **Bug fix:** Before/after live reproduction on the running system (exact error/wrong output before, observed fix after).
- **Performance:** Before/after latency, timing, or `EXPLAIN (ANALYZE, BUFFERS)` table with realistic data size.
- **UI change (Web or Mobile):**
  - Run the real app locally (Playwright at `deviceScaleFactor: 2` for Web, or Simulator/Emulator via `device_open` + `agent-device` for Mobile) and capture clean screenshots of every changed view.
  - **Host & embed screenshots in the PR description** using the repo's convention (e.g., if repo `AGENTS.md` specifies `.github/pr-screenshots/<branch>/`, follow that; otherwise push PNGs to an orphan `pr-screenshots` branch and embed `![caption](https://github.com/<owner>/<repo>/blob/pr-screenshots/pr-<N>/<file>.png?raw=true)`—never broken local file paths).
  - **Also embed the screenshots directly in your final summary to the user** (`![caption](/absolute/path/to/file.png)`).
  - *Pragmatic exception:* Skip browser-testing screenshots for pure internal admin dashboards unless explicitly requested.
- **Prompt / agent / harness / tool change:** Run a **real end-to-end agent execution** (not just mocked unit calls) on concrete inputs, report observed tool calls/outputs, and run affected **evals** if they exist.

## Step 4: Adversarial Review (Non-Trivial PRs)
1. **Select reviewers before delegating.**
   - **Astra:** Review the diff yourself. Unless the user explicitly requests an external review or re-check, go directly to scope triage in item 3. If they name reviewers, launch only those reviewers.
   - **Other models:** Request review automatically for non-trivial PRs (skip tiny typos, one-line config/version bumps, and docs-only edits).
   - For delegated reviews, default to Sol (`gpt-6.2-sol`, `high` reasoning effort). Include Fable (`claude-fable-5-2`, `high` effort) only on explicit request.
   - Call `orchestrator_capabilities` before the first delegation in a thread. Report any unavailable reviewer without substituting another model.
   - Launch a fresh, independent `delegate_task` for each review or re-check (`role: "review"`, `isolation: "shared"`, `mode: "async"`). Never reuse a builder thread via `t3_thread_send`.
2. **Brief each reviewer:**
   - Provide exact branch, base branch/commit, original requirements, and explicit non-goals.
   - Instruct: **Read-only review only—do not edit files, do not run tests, do not spawn subagents.**
   - Instruct them to **read every `AGENTS.md` / `CLAUDE.md` in the touched directories and their parent subsystem folders**, and to flag any violation of a documented repo invariant as a blocking (`[P0]`/`[P1]`) finding.
   - Ask for severity-tagged findings (`[P0]`/`[P1]`/`[P2]`/`[nit]`) covering:
     1. Real bugs, regressions, security/secret leaks, or rollout/migration hazards
     2. Scope creep or unrequested code
     3. Over-engineered abstractions or edge-case band-aids that should be deleted/simplified
     4. Any forbidden unit/integration/e2e tests
     5. Gaps in live verification proof
3. **Wait for all launched reviews to complete**, then apply the **Mandatory Scope-Triage Gate**:
   - **Fix now (in scope):** Real bugs, security/rollout defects, broken requirements, architectural bloat that should be simplified now, forbidden tests, or missing live proof.
   - **Next steps (out of scope):** Nice-to-have refactors, speculative edge cases, or broader follow-ups outside the original ask—capture these in the PR/summary under **Next steps** instead of expanding scope.
4. **Apply fixes + Post-Fix Bloat Check:**
   - Fix small findings directly yourself; only delegate a sub-worker for substantial rewrites.
   - **Re-read the touched files** to confirm the review fixes didn't make the architecture messier—if they did, simplify the boundary before pushing.
   - Re-verify live after applying fixes.

## Step 5: Write a Crisp, High-Signal PR Description & Open PR
Every PR description MUST follow this clean structure (scannable in 30 seconds, zero fluff):
- **Summary:** 2–5 tight bullets of *what* changed and *why* (including key architectural decisions).
- **Verified locally:** Concrete observed proof (before/after repro, perf table, real agent trace/evals, and embedded screenshots for UI changes).
- **Review & triage (when reviewed):** 1–3 bullets covering who reviewed, what was fixed, and any deferred items under **Next steps**.

Push the branch, open/update the PR, link it (`link_pull_request` / `pull_request_create`), and report the PR URL, head SHA, verification summary (with UI screenshots inline when applicable), and any **Next steps**.
