---
name: simplify
description: >-
  On Astra, read only when the user asks for simplification or a complexity audit.
  Other models also read BEFORE finalizing a design with >2 new abstractions/services/tables,
  BEFORE opening a PR with >250 net added lines, RIGHT AFTER applying a round
  of code-review fixes (to catch reviewer-induced bloat), or whenever the user
  asks "is this messy?", "can we simplify?", "are we over-engineering?", or
  requests a tech-debt/architecture audit.
---

# Simplify (Architectural Simplification & Complexity Audit)

Use this skill to catch unnecessary machinery early—before it hardens into permanent maintenance drag. Code additions and review-fix rounds naturally accumulate defensive branches, dual schemas, and wrapper layers; this audit forces a clean structural step-back.

## When to Use
Astra uses only the explicit user cue in item 4. Other models use all four triggers.

1. **Design stage:** Your proposal introduces >2 new services, tables, proxies, or custom abstractions.
2. **Pre-PR diff check:** Your branch adds >250 net LOC or spans multiple layers with glue/translation code.
3. **Post-review bloat check:** You just finished applying review findings that added edge-case handlers, fallbacks, or validation scaffolding.
4. **Explicit user cue:** The user asks *"is this overly complicated?"*, *"did we make the architecture messier?"*, *"can we simplify?"*, or *"audit for tech debt"*.

## The 6 Simplification Lenses

Run every candidate design or diff through all 6 lenses in order:

### 1. Challenge the Premise & Constraints
- Ask which requirement is driving the bulk of the complexity—and whether we actually need it.
- Examples: Do we really need dual schemas / backward compatibility? Encryption at rest for ephemeral data? A custom local test harness when we can test straight in an isolated cloud env? A waiting/throttling layer in v1?
- If dropping or relaxing one constraint cuts 50%+ of the code, surface that trade-off explicitly to the user before building around it.

### 2. Unify Instead of Supporting Dual Paths
- Whenever you see two parallel schemas, endpoints, code paths, or storage formats (e.g., legacy `fileIds` alongside new `localPaths`, or two prompt templates for related agents), ask: **can everything unify onto the single simpler contract?**
- Prefer deleting the old path and migrating callers over maintaining translation glue between both.

### 3. Use Native Platform / Harness Capabilities First
- Before building custom infrastructure (custom memory DB, custom MCP proxy, local PTY wrapper, custom web search), check what the underlying harness, runtime, or vendor cloud API already provides natively.
- Ask: *Does our custom layer fight how the harness natively works? Will it silently break or go stale on long-lived sessions or future upgrades?*

### 4. Check Operational Cost, Blast Radius & Roadmap Alignment
- **Cost & ops:** Does this add extra always-on containers, services, or manual release steps? Can it share existing infrastructure cleanly instead?
- **Roadmap fit:** Are we building careful compatibility glue for a legacy subsystem we are actively migrating away from?
- **Future drag:** Will the next engineer (or agent) editing this module in 2 months understand why this layer exists in 30 seconds?

### 5. Catch Review-Induced Bloat
- Code reviewers often recommend defensive guards, fallback ladders, and edge-case handlers that are locally reasonable but globally turn a clean module into spaghetti.
- After applying review fixes, re-read the whole touched module with fresh eyes. If a cluster of review fixes is papering over an awkward boundary, **move or simplify the boundary** instead of keeping 5 defensive patches.

### 6. Surface Pre-Existing Architecture That Fights the New Requirement
- Ask: **is a structural decision made *before* this request forcing the change to work around it?** Signs: adapters, special cases, or state threaded through layers that exist only to bend the old design to the new need, or a change that would be small in a cleaner architecture but is large here.
- If so, name the prior decision, explain why the new requirements make it worth reconsidering, and sketch the alternative (what changes, rough size, migration risk).
- **Surface it as an option, never take it by default.** Keep implementing the tactical path within the existing architecture unless the user explicitly chooses to reconsider it.

## Output Format (When Reporting an Audit)

Keep the report blunt, concrete, and structured in three parts (plus a fourth when lens 6 applies):
1. **Genuinely clean (keep):** The parts with clear boundaries and low maintenance cost.
2. **Complexity / drag (cut or restructure):** Exact files/lines where dual paths, defensive glue, or premature abstractions crept in—and *why* they hurt.
3. **Recommended structural simplification:** The concrete deletion/unification move (with rough LOC/component reduction) plus the one-line trade-off, so the user can immediately say "yes, do it."
4. **Pre-existing architecture worth reconsidering (only if lens 6 fires):** The prior decision, how much complexity it adds to this change, and the alternative architecture. Put the two routes side by side—**stay tactical** (cost now, accumulated drag) vs. **reconsider the architecture** (scope, risk, what gets simpler)—and state that you are proceeding tactically unless the user chooses otherwise.
