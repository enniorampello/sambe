---
name: second-opinion
description: >-
  Use when the user explicitly asks for another model's opinion (e.g. "ask
  fable", "ask opus", "ask sonnet", "get <model>'s take"). Spins up a local
  read-only `delegate_task` on the requested model's provider—never Anthropic
  Cloud—and synthesizes its view alongside your own reasoning.
---

# Second Opinion (Local Cross-Model Consult)

Use this skill **only** when the user explicitly asks for another model's opinion. Never use it to outsource your own core reasoning unasked, and never run it in Anthropic Cloud (it does not write or execute code).

## Steps

1. **Resolve the target provider & model:**
   - Call `orchestrator_capabilities` (if not already called in this thread) to find an enabled provider instance offering the requested model (for example, `fable` → `claude-fable-5-2`, `opus` → `claude-opus-5-5`, `sonnet` → `claude-sonnet-5-5` under an enabled `claudeAgent` provider instance, or the matching provider for another requested model).
   - If the requested model or its provider is disabled or unavailable, report that directly—**never** silently substitute a different model or provider.

2. **Delegate locally (`delegate_task`):**
   - Call `delegate_task` with:
     - `isolation: "shared"` (read-only consult—no worktree needed)
     - `role: "research"` (or `"review"` when critiquing a plan/diff)
     - `target: { providerInstanceId, model, options }` matching the user's request
   - Frame the `task` prompt cleanly:
     - Explicitly state: **Read-only consult only. Do not edit files, do not run tests, and do not spawn subagents.**
     - Provide the concrete problem, constraints, and exact file paths/snippets to inspect.
     - Frame the question **neutrally** so the model does not sycophantically agree with a leading thesis.
     - Ask for: (a) flaws or blind spots, (b) simpler architectural alternatives (especially deleting/restructuring vs. adding edge-case code), and (c) a concise recommendation.

3. **Synthesize with your own judgment:**
   - Read the delegate's response critically—do not treat it as ground truth.
   - Present a concise summary of:
     - What the other model argued,
     - Where you agree vs. disagree (and why),
     - Your concrete recommendation to move forward.
