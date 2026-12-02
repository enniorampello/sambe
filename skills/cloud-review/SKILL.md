---
name: cloud-review
description: >-
  Use when integrating completed cloud worker branches into a base integration
  branch for a single PR, OR when spinning up fresh independent review workers
  from scratch for separate PRs / branch review. Enforces strict scope triage,
  no-test compliance, architectural cleanliness, and live verification evidence.
---

# Cloud Review & Integration

This skill handles reviewing, integrating, and triaging feedback for work produced by cloud workers, using `cloud-worker` ([cc_cloud.py](../cloud-worker/scripts/cc_cloud.py)).

## Choose the Right Path

- **Path A — Single PR (integrating worker branches into the base integration branch):** You (the coordinator) review and integrate each worker's work directly into the base branch.
- **Path B — Separate PR / Independent Branch Review:** Spin up **fresh cloud review worker(s) from scratch**—**never** reuse the worker sessions that built the feature—to review the branch and send their feedback back to you.

---

## Path A: Coordinator Integration (Single PR)

For each worker session:

1. **Inspect transcript & diff without polluting your working tree:**
   ```bash
   "$CC_CLOUD" inspect <session_id>
   "$CC_CLOUD" diff <session_id> --base <base-integration-branch> --patch
   ```

2. **Enforce every hard gate before merging a worker's branch:**
   - **No forbidden tests:** Reject or delete any new unit, integration, or e2e test files/cases added by the worker.
   - **Live verification evidence present:** Confirm the worker actually ran the system/server locally and reported concrete observed results (live repro before/after, perf timings, screenshots, or live agent outputs + affected evals). If missing, steer the worker (`cc_cloud.py steer`) to verify live first—or verify locally yourself.
   - **Zero scope creep:** Cut any unrequested features, abstractions, or speculative edge-case handlers.
   - **Architecture quality:** Prefer deleting/restructuring messy code over carrying band-aids into the base branch.
   - **No overlap violations:** Confirm the worker stayed within its owned files from `.ai/WORKER_PLAN.md`.

3. **Integrate cleanly into `<base-integration-branch>`:**
   - Fetch and merge/cherry-pick each approved worker branch onto `<base-integration-branch>`.
   - Resolve any glue cleanly yourself.
   - **Delete `.ai/WORKER_PLAN.md`** (and `.ai/` if empty) before opening the PR so temporary coordination docs don't land on `main`.
   - Run the integrated system locally yourself and verify the end-to-end behavior live (again: no unit/integration/e2e test suites).

---

## Path B: Fresh Independent Review Workers (Separate PR or Post-Integration)

When the branch should be reviewed independently (e.g. separate PRs per worker, or a final review on the integrated branch):

1. **Never reuse builder sessions.** Launch brand-new cloud review worker(s) via `cc_cloud.py create` (`--model opus --effort high`, `--name "review-<branch-or-slug>"`) after ensuring the branch under review is pushed to `origin`.
2. **Brief the review worker strictly:**
   - Give the exact branch name, base branch, original requirements, and explicit non-goals.
   - Instruct it to review the diff for:
     1. Real bugs, regressions, or broken requirements
     2. Scope creep or unrequested code
     3. Bad-architecture edge-case band-aids that should be deleted/restructured instead
     4. Any forbidden unit/integration/e2e tests that snuck in
     5. Whether the live local verification evidence actually proves the behavior
   - Instruct it **not** to edit code, **not** to run tests, and to return concise, severity-tagged findings ending with `CLOUD_REVIEW_DONE`.
3. Wait for findings via `cc_cloud.py wait <review_session_id> --until-regex 'CLOUD_REVIEW_DONE'`.

---

## Mandatory Scope-Triage Gate (Both Paths)

Reviewers frequently suggest improvements that cause scope creep. Before acting on **any** feedback:

1. **Sort every item into two buckets:**
   - **Fix now (in scope):** Concrete correctness bugs, broken requirements, architectural defects that should be simplified/deleted now, forbidden test files, or missing live verification.
   - **Next steps (out of scope):** Nice-to-have refactors, broader generalizations, speculative edge cases, or follow-up work outside the original requirements.
2. **Apply only "Fix now" items** (fix small items directly yourself; only steer/launch a worker for substantial fixes).
3. **Surface "Next steps" explicitly** to the user in your summary/PR notes instead of expanding the current PR.
