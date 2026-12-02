---
name: evals
description: >-
  Use when designing, baselining, running, or iterating on LLM/agent eval suites
  and benchmarks. Enforces production-faithful baselines, standalone tasks,
  selective single-pass runs, one-issue-at-a-time iteration, holdout checks, and
  multi-approach POC comparisons.
---

# Evals (Baseline, Task Design & Iteration Discipline)

Apply these rules whenever you design evals, measure an AI system, or iterate on fixes and architectural changes. (For prompt architecture and designing cheap parallel model pipelines, pair with the `ai-engineering` skill.)

## 1. Establish Where Things Stand

- **Start from a baseline.** Before changing anything, run the full task set once on the system as it runs today and record it: what ran, on which version/commit, what passed, and what did not run and why. Every later claim of improvement is measured against this baseline—without it you cannot tell a fix from noise, or a regression from something that never worked.
- **Measure production, not a stand-in.** Run what production runs: the same code paths, keys, switches, and models. A shortcut (a step triggered manually, a call switched off, a missing key that quietly falls back) measures a system nobody uses while producing plausible-looking numbers. Verify the environment matches production before the first run; if production's path cannot be run, say so and stop instead of measuring something else in its place.
- **Do not lean on earlier results.** Ask what must be run on today's system to be confident in the answer, and whether tasks for it exist. If they do not, say which are missing and build them—or explicitly report the answer as unmeasured.

## 2. Task Design & Run Discipline

- **Each task stands alone.** A task gets everything it needs from its own clean, freshly initialized environment. It never depends on what another task, another matrix cell, or an earlier step of the same run produced—otherwise an upstream error causes downstream failures and measures two things at once. Supply upstream outputs as known-good golden fixture data, and give the upstream step a task of its own so every task can run, rerun, and be judged standalone in any order.
- **One run is enough; carry forward unaffected passing results.** A single run shows what is clearly wrong—do not run a task twice in a round to average unless explicitly asked. In a new round, run only:
  1. Tasks a change could move (prompts, tools, models, code on their path, keys/settings, or the task definition itself), and
  2. Tasks that did not go well.
  Keep existing results for the rest, and record in the round's summary which results are carried over and from when. An infrastructure failure that never measured the app (client failed to load, relay/DB down) has no result; retrying it is not a second run.
- **Prevent overfitting with holdouts.** Never special-case a client, filename, or task. Hold some real cases back to run once at the end as a clean check on unseen inputs.

## 3. Iterate, Compare & Prove on Real Tasks

- **Solve one issue at a time, as soon as it is met.** Iterate on one task (or a couple), not on the whole set. Run it, stop at the first failure, diagnose the root cause, fix it in general terms, and rerun that task. Do not run unrelated tasks in parallel while iterating. Once those tasks are satisfying, expand to adjacent tasks to check for regressions, then run the full set once at the end as the record.
- **Build a proof of concept and prove it on real tasks.** A design is just a claim until it runs on the same tasks, graded the same way, as the system it would replace. Report concrete results—including task **latency/time** alongside accuracy.
- **Compare approaches and report what failed too.** Try different architectures and prompts until performance is acceptable. Compare at least two approaches for the part that matters most, state which wins and why, and report what did not work as well as what did.
