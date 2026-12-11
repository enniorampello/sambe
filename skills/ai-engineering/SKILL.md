---
name: ai-engineering
description: >-
  Read BEFORE designing, authoring, or refactoring AI features, agent
  pipelines, system prompts, skills, tool descriptions, or harness context
  injection. Enforces single-source-of-truth instructions, static cached system
  prompts, cheap parallel model calls over brittle code heuristics, bottom-up
  design reviews, and paradigm-shift thinking.
---

# AI Engineering (Architecture, Prompts & Agent Systems)

Apply these rules whenever you design, build, or refactor AI pipelines, prompts, skills, tool descriptions, or harness context injection.

## 1. Single Source of Truth for Agent Instructions

- Say each instruction **once**, in the one place the agent reads it when it applies.
- **Before adding or changing an instruction**, grep for the same subject everywhere agents read instructions—system prompts, skills, tool descriptions, and notes/events the app injects into messages.
- Update the single canonical copy, and either delete duplicates or replace them with a short pointer. Duplicate instructions drift apart, and an agent will follow whichever copy lets it do what it was already about to do.

## 2. Static System Prompts, Situational Messages

- System prompts and skills state **only what always holds**. Keep the system prompt byte-identical from turn to turn so prompt caching stays intact.
- Anything true only in a specific situation (e.g., an active import, documents being processed, a sub-agent finishing, transient UI or app events) must reach the agent **in a message when it happens** (a note attached to the message or an app event)—never by injecting dynamic state into a system prompt or a skill.
- **Keep base prompts universal across audiences; gate capability-specific instructions.** A base system prompt shipped to every user states only what holds for all of them. Domain- or feature-specific instructions (e.g., coding or PR rules) belong behind the capability itself—in its skill, tool description, or a message loaded only when that capability is enabled or invoked—never leaked into every user's prompt.

## 3. Cheap Parallel Model Calls Over Brittle Code

- **Prefer cheap model calls in volume over growing rule piles.** Many tasks are fragile in code alone because code has to guess at meaning (keyword lists, thresholds, layout rules, fuzzy name matching). Ask whether fast, cheap model calls solve it more simply and reliably—a small model to read, describe, classify, or decide, or a lightweight typed call answered with a probability.
- **Keep exact work in code.** Arithmetic, deterministic comparisons, and acceptance/validation checks belong in code so model outputs are verified and never taken on trust.
- **Minimize word matching so unseen cases work.** Match literal words or formats only where the input structure is guaranteed. Anywhere else, a keyword list is a tax paid on every new input—when tempted to add a keyword, ask a model instead and make its answer checkable in code. Never special-case a client, filename, or task.
- **Run cheap models massively in parallel on small independent pieces.** Split work inside a task into independent units (per document, page, line, or pair to compare) and dispatch them all at once. Small pieces are faster, easier to check, and cheap to retry. Measure task latency alongside accuracy.

## 4. From Issues to Structural Changes

- **Recommend a change for each issue—and don't shy away from a paradigm shift.** When several issues share a cause in how a component is built, propose rebuilding that part instead of patching each symptom. Present both the smallest fix and the structural change, and state which you recommend.
- **Explain bottom-up before building.** Start from what exists today and where responsibility sits, then walk through the proposal part by part: how it will be built, why, and what it replaces. This catches wrong designs before code is written and lets the owner redirect while it is still cheap.

## 5. Verification & Iteration

- Verify prompt, pipeline, and harness changes live on concrete inputs and real eval tasks—follow the **`evals`** skill for production-faithful baselines, one-issue-at-a-time iteration, holdout checks, and comparing at least two approaches on the critical part.
