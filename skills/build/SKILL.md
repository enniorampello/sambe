---
name: build
description: Plan implementation work, divide ownership across worktrees and integrate the result.
---

# Build

Follow the worktree and worker defaults in `AGENTS.md`. Handle tiny edits directly. Delegate well-defined coding work. Only read the [cloud instructions](references/cloud-worker.md) if the user explicitly requests Anthropic Cloud.

## One worker

Give the worker the goal, owned paths, exclusions, agreed contracts and required live evidence. For implementation-only work, explicitly ask for a commit, branch, SHA and verification results, leaving integration and the PR to you. Skip the worker plan.

## Parallel workers

1. Commit the agreed foundation before splitting work.
2. Use the [worker plan](resources/worker-plan-template.md) to assign disjoint writable paths and shared read-only dependencies. Commit it as `.ai/WORKER_PLAN.md` on the integration branch before launching workers.
3. Have each worker read the plan first. Share the worker links with the user. Resolve any shared contract change centrally before work continues.

Follow `pr` to integrate commits and verify the combined result.
