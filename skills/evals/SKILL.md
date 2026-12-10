---
name: evals
description: >-
  Read BEFORE building eval datasets or designing, baselining, running, and
  iterating on LLM/agent eval suites and benchmarks. Enforces production-driven
  dataset curation, blind-reviewed golden labels, realistic planted defects,
  refrain twins, verified code+LLM grading, production-faithful baselines,
  selective single-pass runs, one-issue-at-a-time iteration, and multi-approach
  POC comparisons.
---

# Evals (Dataset Construction, Baselining & Iteration Discipline)

Apply these rules whenever you build an eval dataset, measure an AI system, or iterate on fixes and architectural changes. (For prompt architecture and designing cheap parallel model pipelines, pair with the `ai-engineering` skill.)

## 1. Building the Eval Dataset

Build eval datasets in this order:

1. **Start from where the system does poorly.** Read production—traces, error reports, user corrections, and the state the app left on real accounts. Group failures by the step or agent that caused them into failure modes, and let the owner pick which ones matter. Also include core workflows the product always needs, even where nothing has been seen to fail yet. Turn each failure mode and core workflow into targeted hypothetical tasks where today's system is likely to get it wrong.
2. **Design each task as a standalone situation, not a trace replay.** One thing asked, one decision, in a realistic state that could actually occur. A task gets everything it needs from its own clean, freshly initialized environment—never from another task, another matrix cell, or an earlier step of the same run (otherwise an upstream error corrupts downstream tasks and measures two things at once). Supply upstream outputs as known-good golden fixture data, and give the upstream step its own task. When a multi-step task fails and the failure cannot be isolated to one step, build standalone tasks for each step on its own.
3. **Ground environments in real data.** Build bases from real historical/corpus folders or records, with every artifact dated by its content so a task has a realistic "today" and sees only what existed then. Withhold human answer artifacts and any label or filename that would give the answer away. Spread tasks across diverse cases (different sizes, kinds, domains, and lifecycle stages—e.g. first-time vs. returning).
4. **Hand-curate every golden set from the raw sources.** Curate labels manually (or via a dedicated builder subagent) directly from the source documents/data—**never copy the app's output into a label**. Every figure or label must cite its exact source (document + page, sheet, or cell) and tie to an independent check (control total, summary figure, official record). Where expert human work establishes the answer, that is the label. Write down every uncertainty explicitly as a doubt—never hide it.
5. **Blind-review every golden set independently.** A second independent subagent/reviewer derives the labels again from the raw sources *without seeing the first builder's reasoning*. The builder fixes every finding and the blind review repeats until a review finds nothing. The coordinator reads all doubts first, settles every difference, and reviews every task personally before it counts.
6. **Plant real-world input complications.** Starting from a clean situation, inject realistic defects seen in real inputs: blank or missing pages, missing values, totals that do not add up, wrong calculations, two versions of one file, a wrong-period file in the current folder, noisy OCR scans, misleading filenames, or duplicates. Describe and date planted files just like native base files so only their content tells them apart.
7. **Pair every "refrain" task with an action twin.** Whenever the right answer is to abstain or refrain, place a twin task beside it where acting *is* right—differing by a single file, value, or fact—so a system that always acts or always refrains fails one of the two.
8. **Prove the task's checks can tell right from wrong before using it.** Every task carries at least one known-good outcome and one known-bad outcome (matching the production failure); its verification checks must pass the good outcome and fail the bad one. Then try to break your own checks adversarially and write down what could still slip through.
9. **Code judges structure; an LLM judge reads meaning.** Check deterministic facts—values, amounts, statuses, counts, cited files—in code. Leave semantic meaning of text to an LLM judge that is given the verified facts (never asked to decide what is true) and grades against a rubric with anchored examples. Calibrate the judge against human grading on reference outcomes before trusting its scores.
10. **Keep the dataset format app-agnostic.** Express each task's inputs and expected outcomes in the dataset's own domain terms, with one thin adapter per system, so today's app, prototypes, and future architectures are all scored identically on the same tasks.

## 2. Establish Where Things Stand

- **Start from a baseline.** Before changing anything, run the full task set once on the system as it runs today and record it: what ran, on which version/commit, what passed, and what did not run and why. Every later claim of improvement is measured against this baseline—without it you cannot tell a fix from noise, or a regression from something that never worked.
- **Measure production, not a stand-in.** Run what production runs: the same code paths, keys, switches, and models. A shortcut (a step triggered manually, a call switched off, a missing key that quietly falls back) measures a system nobody uses while producing plausible-looking numbers. Verify the environment matches production before the first run; if production's path cannot be run, say so and stop instead of measuring something else in its place.
- **Do not lean on earlier results.** Ask what must be run on today's system to be confident in the answer, and whether tasks for it exist. If they do not, say which are missing and build them—or explicitly report the answer as unmeasured.

## 3. Run Discipline & Holdouts

- **One run is enough; carry forward unaffected passing results.** A single run shows what is clearly wrong—do not run a task twice in a round to average unless explicitly asked. In a new round, run only:
  1. Tasks a change could move (prompts, tools, models, code on their path, keys/settings, or the task definition itself), and
  2. Tasks that did not go well.
  Keep existing results for the rest, and record in the round's summary which results are carried over and from when. An infrastructure failure that never measured the app (environment failed to load, relay/DB down) has no result; retrying it is not a second run.
- **Keep unseen holdouts.** Never special-case an account, filename, or task. Develop changes on a working subset and hold some real tasks—and real accounts/entities—completely unseen to run once at the end as a clean check against overfitting.

## 4. Iterate, Compare & Prove on Real Tasks

- **Solve one issue at a time, as soon as it is met.** Iterate on one task (or a couple), not on the whole set. Run it, stop at the first failure, diagnose the root cause, fix it in general terms, and rerun that task. Do not run unrelated tasks in parallel while iterating. Once those tasks are satisfying, expand to adjacent tasks to check for regressions, then run the full set once at the end as the record.
- **Build a proof of concept and prove it on real tasks.** A design is just a claim until it runs on the same tasks, graded the same way, as the system it would replace. Report concrete results—including task **latency/time** alongside accuracy.
- **Compare approaches and report what failed too.** Try different architectures and prompts until performance is acceptable. Compare at least two approaches for the part that matters most, state which wins and why, and report what did not work as well as what did.
