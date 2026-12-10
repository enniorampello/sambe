---
name: second-opinion
description: >-
  Read whenever the user asks for another model's opinion (e.g. "ask fable",
  "ask sol", "ask carbon", "get <model>'s take") OR before implementing a
  consequential architectural plan (multi-service changes, auth/secrets, new
  infra, migrations) where a fast local cross-model sanity check prevents
  costly rework. Never runs in Anthropic Cloud.
---

# Second Opinion (Local Cross-Model Consult)

Run fast, read-only local `delegate_task` consults on other model families to stress-test plans and catch blind spots—**never** run in Anthropic Cloud (no code edits or execution), and **never** outsource your own initial reasoning (always form and state your own view first).

## When to Use
1. **Explicit user request:** `"ask fable"`, `"ask sol"`, `"ask carbon"`, `"get fable and sol's take"`, etc.
2. **Proactive pre-build plan critique:** Before starting implementation on a consequential design (new infra, auth/secret boundaries, multi-service contracts, data migrations, or major refactors), run a quick consult (or two in parallel across model families, e.g., **Fable + Sol** or **Fable + Carbon**) to stress-test the plan while changes are still free.

## Steps

1. **Resolve target provider(s) & model(s):**
   - Call `orchestrator_capabilities` (once per thread, unless recovering from an error) to resolve enabled provider instances and effort keys (e.g., `fable` → `claude-fable-5-2`, `opus` → `claude-opus-5-5`, `sol` → `gpt-6.2-sol`, `carbon` → `gemini-4-carbon`).
   - If a user-named model or provider is unavailable, report that directly—**never** silently substitute another model.

2. **Delegate locally (`delegate_task`):**
   - Launch one or more parallel `delegate_task` calls with:
     - `isolation: "shared"` (read-only consult—no worktree needed)
     - `role: "research"` (or `"review"` when critiquing a plan/diff)
     - `mode: "async"` (default; let results wake you reactively)
     - `target: { providerInstanceId, model, options }`
   - Frame the `task` prompt cleanly:
     - Explicitly state: **Read-only consult only. Do not edit files, do not run tests, and do not spawn subagents.**
     - Provide the concrete problem, constraints, proposed plan, and exact file paths to inspect.
     - Frame the question **neutrally** so the model does not sycophantically agree with a leading thesis.
     - Ask for: (a) concrete flaws, security/rollout blind spots, or hidden coupling, (b) simpler architectural alternatives (challenging premises, unifying paths, or using native platform features), and (c) a concise recommendation.

3. **Synthesize with your own judgment:**
   - Read each delegate's response critically—never treat it as automatic ground truth.
   - Present a crisp synthesis:
     - Where the consulted model(s) converged or pushed back,
     - Where you agree vs. disagree (and why),
     - Your concrete recommendation to move forward.
