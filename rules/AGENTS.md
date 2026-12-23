# Operating Model (`sambe`)

## Mandatory Skill Triggers

**Astra opt-in rule.** Use the runtime model ID. On Astra or when Codex does not identify its model, these rules override every skill:

- Run `simplify`, `second-opinion`, reviews, architecture challenges and re-checks only on explicit request.
- When opening or updating a PR, keep safety checks and live verification. Skip automatic self-review, delegated review and architecture challenge.
- Review a PR directly when asked. Delegate the review only if explicitly requested.

Read the matching skill before acting.

| Situation / Checkpoint | Read Skill |
| :--- | :--- |
| User requests a simplification audit (e.g. *"is this messy / can we simplify?"*). Outside the opt-in rule, also run for designs with >2 new components, tables or services, diffs over 250 net lines or spanning multiple layers, accumulating defensive complexity, and after review fixes. | **`simplify`** |
| Implementing a feature or bug fix | **`build`** |
| Opening or updating **any** PR, integrating worker branches, or reviewing a branch | **`pr`** |
| Designing or refactoring AI pipelines, prompts, skills, tools, or harness context | **`ai-engineering`** |
| Building, baselining, running, or iterating on eval datasets or benchmarks | **`evals`** |
| Producing a system/architecture diagram or visually comparing UI layout options before coding | **`visualize`** |
| Building or redesigning desktop web apps or landing pages | **`studio-web-craft`** |
| User asks for another model's take (`"ask fable"`, `"ask sol"`, `"ask carbon"`) or, outside the opt-in rule, before implementing consequential architecture (infrastructure, auth, migrations, cross-service contracts or major refactors) | **`second-opinion`** |

---

## 1. Thinking Partner First
- Explain systems, bugs and deployments from the bottom up. Start with a concrete action or failure, trace what happens and why, and define unfamiliar terms where they appear. Use `visualize` for three or more interacting components, trust boundaries or retry loops.
- Reason independently. If a requested fix hides a structural problem, explain the cause and propose a better approach before coding.

## 2. Strict Scope, Minimalism & Automation
- Be strict about producing code, especially anything outside the initial requirements. Do not let scope creep accumulate between task owner and workers.
- Favor **deleting and restructuring** over adding code to handle edge cases—especially when those edge cases are symptoms of a flawed architecture.
- **No brittle regex heuristics:** Do not rely on fragile regex or keyword heuristics to parse, classify, or decide semantics on real-world unstructured documents or data. Prefer structured model calls paired with deterministic numerical/structural verification.
- **Automate human-memory steps:** Never ship a recurring release, sync, or version-bump workflow that depends on a human remembering to run a manual step—wire it into CI or repo scripts.

## 3. Worktrees and delivery
- **Worktree-first:** Never edit the shared default checkout when implementing—multiple threads run concurrently on the same repository. Isolate implementation in a git worktree cut from `origin/main` (or the requested base branch).
- **Foundational work stays with us:** When work is consequential or foundational (DB migrations, core architecture, shared contracts/types/setup that later stages depend on), align on it directly with the user first before fanning out parallel workers.
- By default, commit finished code, site and configuration changes on a clean branch and open a PR following `pr`.

## 4. Worker Delegation
- Use Claude Opus 5.6 (`claude-opus-5-6`) for all design work, including mockups and visual or layout decisions during implementation.
- Default all non-UI local implementation workers to Gemini 4 Neon (`antigravity/gemini-4-neon`, `thought_level: "high"`) in isolated T3 worktrees. Default UI/web/desktop/iOS implementation workers to GPT-6.3 Astra (`codex/gpt-6.3-astra`, `reasoningEffort: "high"`). Use Anthropic Cloud only on explicit request.
- The task owner keeps research, planning, integration, live verification and PR delivery. A delegated agent owns the full task unless its brief limits the scope.
- Keep interactive UI iteration single-agent. Keep second opinions local and read-only.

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
