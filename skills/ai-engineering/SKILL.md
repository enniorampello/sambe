---
name: ai-engineering
description: >-
  Use when authoring, editing, or refactoring AI agent system prompts, skills,
  tool descriptions, or harness context injection. Enforces single-source-of-truth
  instructions (grep across all prompt surfaces before editing to prevent drift)
  and static, cache-friendly system prompts with situational state delivered in
  messages.
---

# AI Engineering (Agent Instructions & Prompt Architecture)

Apply these rules whenever you design, modify, or refactor system prompts, skills, tool descriptions, or message-level context injected into an agent.

## 1. Single Source of Truth for Agent Instructions

- Say each instruction **once**, in the one place the agent reads it when it applies.
- **Before adding or changing an instruction**, grep for the same subject everywhere agents read instructions—system prompts, skills, tool descriptions, and notes/events the app injects into messages.
- Update the single canonical copy, and either delete duplicates or replace them with a short pointer. Duplicate instructions drift apart, and an agent will follow whichever copy lets it do what it was already about to do.

## 2. Static System Prompts, Situational Messages

- System prompts and skills state **only what always holds**. Keep the system prompt byte-identical from turn to turn so prompt caching stays intact.
- Anything true only in a specific situation (e.g., an active import, documents being processed, a sub-agent finishing, transient UI or app events) must reach the agent **in a message when it happens** (a note attached to the message or an app event)—never by injecting dynamic state into a system prompt or a skill.

## 3. Verification

- Verify prompt, tool-description, and harness changes by running the real agent on concrete inputs (plus any affected evals), inspecting the actual steps and outputs.
