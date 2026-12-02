---
name: evals
description: >-
  Use when designing, organizing, running, or iterating on LLM/agent eval suites
  and task benchmarks. Enforces standalone, order-independent eval tasks and
  selective single-pass runs (never rerunning unaffected passing tasks).
---

# Evals (Task Design & Execution Discipline)

Apply these rules whenever you create, modify, or run eval tasks and benchmark rounds.

## 1. Every Eval Task Is Independent

- **A task's eval must never depend on another task's results.**
- Each task runs against its own clean, freshly initialized environment. Everything it needs (inputs, documents, records, prior workflow outputs, user decisions) lives in its own environment—never produced by another task, another matrix cell, or an earlier batch step.
- When a task tests a downstream step (e.g., a step that reads outputs from prior steps), include those upstream outputs as golden fixture data in the task's environment so the task can be run, rerun, and judged standalone in any order.

## 2. Run Once; Don't Rerun Unaffected Passing Tasks

- **One run per task is the default**—generally one run is enough to reveal clear failures. Never run the same task multiple times in a round just to average scores unless the user explicitly asks.
- **Carry forward unaffected passing results.** In a new round, run only:
  1. Tasks that could be affected by what changed (prompts, tools, model, code on their execution path, config/settings, or the task definition itself), and
  2. Tasks that previously failed or fell short.
- Keep existing results for unaffected tasks that already went well, and record in the round's summary which results were carried over and from which run/date.
- **Infrastructure failures don't count as a run.** If a run never actually measured the system (e.g., environment failed to load, relay/proxy/DB was down), it has no result—retrying it is not a second run.
