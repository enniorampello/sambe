---
name: cloud-worker
description: >-
  Low-level primitive for creating, steering, inspecting, diffing, and awaiting
  Anthropic Cloud (`claude --cloud`) workers via `cc_cloud.py` (and running
  `claude ultrareview`). Default model is Opus 5.5 (`high` effort by default,
  `medium` for straightforward tasks). Used directly for single cloud jobs and
  composed by `build` and `review`.
---

# Cloud Worker (`cc_cloud.py`)

Wraps the local `claude` CLI/TUI in `--ax-screen-reader` mode to run isolated workers in **Anthropic Cloud** without touching your local git working tree.

Locate the bundled helper script relative to this skill directory (`./scripts/cc_cloud.py`):

```bash
CC_CLOUD="<path-to-this-skill>/scripts/cc_cloud.py"
```

## Defaults
- **Model:** `--model opus` (Opus 5.5) by default.
- **Effort:** `--effort high` by default; use `--effort medium` for easy/straightforward tasks.
- **Completion sentinel:** End worker prompts with an instruction to finish their final response with `CLOUD_TASK_DONE` (or `CLOUD_REVIEW_DONE` for review workers) so `wait --until-regex` detects true completion across multi-tool turns.

## 1. Pre-Flight Check

Before launching a batch of cloud workers, verify `claude.ai` authentication:

```bash
claude auth status
```

Confirm `"loggedIn": true` and `"authMethod": "claude.ai"`. If not logged in, stop and report the error—never silently fall back to a local run.

## 2. Create a Cloud Worker (Non-Blocking)

```bash
"$CC_CLOUD" create "<task prompt>" \
  --name "<short-title>" \
  --model opus \
  --effort high   # or: medium (for easy tasks)
```

- Returns JSON immediately with `session_id`, `url` (`https://claude.ai/code/session_...`), and `name`.
- Note: `claude --cloud` clones your repo's GitHub remote at the **currently checked-out branch**—ensure the base branch is committed and pushed to `origin` before calling `create`.
- **Mandatory coding-worker rules to include in every implementation prompt:**
  1. Stay strictly within scope; favor deleting and restructuring over adding edge-case code.
  2. **NEVER** run existing unit, integration, or e2e tests, and **NEVER** write new unit, integration, or e2e tests.
  3. **MUST** spin up the real system/server locally and provide concrete observed evidence that the change works (before/after bug repro, real perf measurements, saved PNG screenshots for any UI change — required for both the PR description and final user summary — or live agent runs + affected evals when evals exist).
  4. Push changes to the cloud session's branch and end the final message with `CLOUD_TASK_DONE`.

## 3. Async Wait / Auto-Wakeup

Run `wait` in a background shell task so you are notified automatically when one or more cloud workers finish:

```bash
# Single worker
"$CC_CLOUD" wait <session_id> --until-regex 'CLOUD_TASK_DONE' --interval 20 --timeout 900

# Multiple parallel workers at once
"$CC_CLOUD" wait <id1> <id2> <id3> --until-regex 'CLOUD_TASK_DONE' --interval 20 --timeout 900
```

- For simple follow-up turns after steering, you can also use `--min-claude-turns <N>` or `--settle-polls <N>`.

## 4. Inspect, Steer, List & Diff (Read-Only on Your Checkout)

```bash
# Read full transcript & cloud branch (isolated empty sparse-checkout cache; never touches your working tree)
"$CC_CLOUD" inspect <session_id> [--raw]

# Send a mid-flight correction or follow-up instruction
"$CC_CLOUD" steer <session_id> "<message>"

# List recent cloud sessions for this repo
"$CC_CLOUD" list [--limit 20]

# Fetch remote cloud branch in the isolated cache and inspect commits / diff
"$CC_CLOUD" diff <session_id> [--base <base-branch>] [--patch]
```

## 5. Cloud-Hosted Multi-Agent Review (`ultrareview`)

When a standalone Anthropic Cloud `ultrareview` is requested:

```bash
claude ultrareview [target] [--json] [--timeout <minutes>] [--trust-workspace]
```

- Default is `--no-post`. **Never** pass `--post` unless explicitly requested.
- Put `[target]` before `--trust-workspace`.

## Gotchas
- Live TUI attach (`claude --cloud <session_id>`) is disabled on some accounts; always use `cc_cloud.py inspect` / `wait` / `steer` instead.
- Always include the `https://claude.ai/code/<session_id>` URL and branch name when reporting worker status to the user.
- Never put secrets or API keys in prompts.
