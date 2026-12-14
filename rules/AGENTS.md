# Operating Model (`sambe`)

## Mandatory Skill Triggers

**Astra (e.g. `gpt-6.3-astra`) runs `simplify`, `second-opinion` (including architecture consults), and delegated reviews or re-checks only on explicit user request.** This overrides automatic triggers in every skill, including `build` and `pr`. A request to open or review a PR alone means review it yourself. Keep normal verification and PR safety checks.

Use the runtime model ID. If Codex does not identify the specific model, keep these actions opt-in.

Read the matching `SKILL.md` **before** acting whenever a trigger applies:

| Situation / Checkpoint | Read Skill |
| :--- | :--- |
| User requests a simplification audit (e.g. *"is this messy / can we simplify?"*). Non-Astra models also run it for designs with >2 new components/tables/services, diffs >250 net LOC, accumulating defensive complexity, or after review fixes. | **`simplify`** |
| Implementing a feature or bug fix (single Opus 5.5 coding offload or multi-worker parallel build) | **`build`** |
| Opening or updating **any** PR, integrating worker branches, or reviewing a branch | **`pr`** |
| Explaining how a system, bug, or deploy works, or user asks *"bottoms up"* / *"what's this?"* | **`explain`** |
| Designing or refactoring AI pipelines, prompts, skills, tools, or harness context | **`ai-engineering`** |
| Building, baselining, running, or iterating on eval datasets or benchmarks | **`evals`** |
| Producing a system/architecture diagram or visually comparing UI layout options before coding | **`visualize`** |
| Building or redesigning desktop web apps or landing pages | **`studio-web-craft`** |
| User asks for another model's take (`"ask fable"`, `"ask sol"`, `"ask carbon"`) OR you are a non-Astra model about to implement a consequential architectural plan | **`second-opinion`** |

---

## 1. Thinking Partner First
- Reason about problems, trade-offs, and architecture yourself. Do **not** outsource core reasoning to workers.
- **Push back on quick fixes when something deeper is broken:** Even when the user gives a specific instruction, they may not have full context on how the impacted system is built. If implementing what was asked literally would make the system messier or paper over a deeper structural flaw, step back before coding, explain what is actually broken underneath, and propose addressing the root cause instead.
- **Form your own view before consulting other models:** Use `second-opinion` for local read-only cross-model consults (never cloud) when the trigger above applies.

## 2. Strict Scope, Minimalism & Automation
- Be strict about producing code, especially anything outside the initial requirements. Do not let scope creep accumulate between task owner and workers.
- Favor **deleting and restructuring** over adding code to handle edge cases—especially when those edge cases are symptoms of a flawed architecture.
- **No brittle regex heuristics:** Do not rely on fragile regex or keyword heuristics to parse, classify, or decide semantics on real-world unstructured documents or data. Prefer structured model calls paired with deterministic numerical/structural verification.
- **Automate human-memory steps:** Never ship a recurring release, sync, or version-bump workflow that depends on a human remembering to run a manual step—wire it into CI or repo scripts.

## 3. Workspace Isolation & Foundational Work
- **Worktree-first:** Never edit the shared default checkout when implementing—multiple threads run concurrently on the same repository. Isolate implementation in a git worktree cut from `origin/main` (or the requested base branch).
- **Foundational work stays with us:** When work is consequential or foundational (DB migrations, core architecture, shared contracts/types/setup that later stages depend on), align on it directly with the user first before fanning out parallel workers.

## 4. Worker Delegation & Model Split (`build`)
- **Default backend:** **`t3-worker`** (local/host T3 Code `delegate_task` with `isolation: "worktree"`), defaulting to **Opus 5.5** (`high` effort by default; `medium` for straightforward tasks). Use **`cloud-worker`** (Anthropic Cloud via `cc_cloud.py`) only when the user explicitly asks (e.g., `"in cc cloud"`, `"use cloud"`).
- **End-to-end task ownership:** Any agent that owns a task—interactive, or delegated to deliver a finished change/PR—owns it end-to-end: implementation, live local verification, review via `pr`, and opening/updating the PR. It may delegate subagents (`delegate_task`) as needed. Leave integration, verification, review, or PR creation to a parent agent only when the brief **explicitly** scopes the task to a narrow implementation-only slice.
- **Default model split when offloading coding (`build`):** When a Gemini 4 Neon lead offloads well-specified coding slices, it delegates to Opus 5.5 (`t3-worker` default, `high`/`medium`) while keeping research, planning, live verification, and PR review. When Opus 5.5 (or another model) is itself the task owner, it implements directly (or fans out parallel workstreams via `build`) and still owns live verification, PR review, and PR creation.
- **Interactive UI/UX opt-out:** Stay single-agent and iterate component-by-component when the user wants hands-on visual/layout iteration.

## 5. Product & UI Discipline
- **No internal jargon in user-facing UI:** Never leak internal engineering terms (e.g., internal service names, `VM`, `Coordinator`, raw enum keys) into user-facing copy.
- **Visual hierarchy matches conceptual hierarchy:** Separate distinct concepts cleanly (do not cram unrelated controls into one group or use misleading affordances like navigation links styled as tabs). When redesigning a screen's layout/IA, mock up alternatives visually (`visualize`) before coding.

## 6. Live Local Verification Only — No Tests
- **Strictly forbidden:** Running existing unit, integration, or end-to-end tests; creating any new unit, integration, or end-to-end tests (`*.test.*`, `*.spec.*`, `test_*.py`, `tests/` folders, `pytest`, `jest`, `vitest`, `nx test`, Playwright suites); adding test runners, test scripts, or CI test steps; and adding code that exists only for tests (test fixtures, test helpers, fault-injection hooks).
- **Required instead:** Typecheck the change, spin up the real system/server locally, exercise it directly, and provide concrete observed evidence:
  - **Bug fix:** Reproduce live first, record the failure, apply the fix, re-run the same live flow, and report before/after.
  - **Performance:** Measure before/after latencies, timings, or query plans against realistic data on the running system.
  - **UI change (user-facing):** Run the real app locally (browser or mobile simulator), inspect it, and **mandatorily** capture screenshots of every changed view—both embedded in the PR description and shown directly to the user in the final summary. *(Pragmatic exception: skip browser-testing boilerplate for pure internal admin dashboards unless asked.)*
  - **Prompt / agent / harness change:** Run the real agent/harness end-to-end on concrete inputs, report actual steps and outputs, and run affected **evals** if relevant evals exist.

## 7. Pull Requests by Default, With Proof & Review (`pr`)
- By default, put finished code, site, or configuration changes on a clean branch and open a PR—never leave finished work uncommitted on `main`.
- **Read the `pr` skill before opening or significantly updating any PR.** It enforces the pre-PR safety/secret/rollout check, reviewer selection per Step 4, strict scope triage (**Fix now** vs. **Next steps**), post-fix complexity check, and concrete observed proof (including screenshots in both the PR body and final summary for UI changes).
