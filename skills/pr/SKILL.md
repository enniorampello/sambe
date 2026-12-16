---
name: pr
description: Integrate worker commits, review a branch, or open or update a pull request.
---

# Pull requests

## Integration and safety

- Inspect each worker's committed diff against its base before merging or cherry-picking. Check assigned paths, overlap, scope and live evidence. Remove the temporary `.ai/WORKER_PLAN.md` before opening the PR.
- Read `AGENTS.md` and `CLAUDE.md` in touched directories and their parents. Treat violations of documented repo invariants as blocking.
- Check for regressions, duplicate paths, forbidden tests, manual release steps and missing proof. Check that untrusted input cannot expose secrets or trigger unintended SQL or shell commands.
- Check downstream callers, deployment order, migration compatibility and feature flags. Verify the integrated result under the live verification rules in `AGENTS.md`.

## Reviewer selection

Apply the opt-in rule in `AGENTS.md` first. Outside that rule, delegate review automatically for non-trivial PRs, excluding tiny typos, one-line config or version bumps and docs-only changes.

For delegated reviews, use Sol (`gpt-6.2-sol`, high) by default. For anything prompt- or agent-related (prompts, instructions, `AGENTS.md`/`CLAUDE.md`, skills, tool descriptions/schemas, harness, or agent pipelines), review with Neon (`gemini-4-neon`, high). Honor named reviewers and include Fable (`claude-fable-5-2`, high) only on explicit request. Give each reviewer the branch, base commit, requirements, exclusions and checks above. Require read-only review with no edits, tests or subagents and findings tagged P0, P1, P2 or nit.

## Triage and delivery

- Wait for any reviews you launch. Fix in-scope defects, unnecessary complexity and proof gaps. Handle small fixes yourself and verify again. Put unrelated follow-ups under **Next steps**.
- Write **Summary** (2–5 bullets on what changed and why), **Verified locally** (observed evidence) and, only if reviewed, **Review & triage** (who reviewed, fixes and deferrals).
- Include **verbatim user-facing and agent-facing surfaces** in the PR description (the same way screenshots are required for UI changes)—never only paraphrase them. Quote the exact added, changed, or removed text or schema (before/after where relevant, with removals labeled; wrap long excerpts in `<details>`) for anything directly facing the user (copy, messages, notifications, emails, link previews, error text) or directly facing the agent (instructions, prompts, `AGENTS.md`/`CLAUDE.md`, skills, tool descriptions and schemas, injected notices/events).
- When a change alters how the agent behaves with respect to the user (e.g. onboarding, recovery, channel replies, or multi-step interactions)—including when routing or selection changes without editing template text—also include a **User flow** showing concretely what the user receives and how the flow plays out (happy path and key fallbacks/platforms). Use synthetic inputs and clearly marked redactions so secrets, signed links, or private data are never published.
- For required screenshots, capture web views at 2× and follow repo hosting conventions. If the repo has no convention, publish PNGs on an orphan `pr-screenshots` branch and embed `![caption](https://github.com/<owner>/<repo>/blob/pr-screenshots/pr-<N>/<file>.png?raw=true)`. Use absolute local image paths in the final reply.
- Push, open or update the PR and link it. Report the URL, head SHA, verification and any next steps.
