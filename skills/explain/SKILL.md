---
name: explain
description: >-
  Read BEFORE explaining how a system, architecture, bug root cause, deploy
  pipeline, or unfamiliar component works—or whenever the user asks "bottoms
  up", "how does this work under the hood?", "what's this?", "why does this
  exist?", or expresses confusion about a concept you introduced.
---

# Explain (Bottoms-Up First-Principles Explanations)

Use this skill whenever teaching, unpacking a system, or answering *"what's this?"* / *"bottoms up"* questions. Never drop internal filenames, infra terms, or newly coined labels without grounding them in plain first principles.

## Core Rules

### 1. Start From the Concrete Problem, Walk Upward
- **Begin with a real user action or concrete failure**, not an abstract diagram of classes or services.
- Walk step-by-step in execution order from ground level up to the abstraction:
  1. *What triggers it* (e.g., user sends a message, CI merges to `main`, timer fires every 5 min).
  2. *What moves where* (exact data, files, or network hops in order).
  3. *Why the mechanism exists* (what breaks without it).
- Keep paragraphs short and scannable; use a small numbered flow or table when comparing options or layers.

### 2. Always Tag Provenance & Mechanics for Every Term You Introduce
Whenever you mention a non-obvious term, file, or concept (e.g. a manifest format, a tarball, a channel file, a background script, a database flag), answer three things in one brief clause so the user never has to ask *"what's this?"*:
1. **Standard vs. Ours:** Is this a standard Linux/AWS/platform concept, or a custom convention/file we invented in this repo?
2. **Where it lives / runs:** Exact host, container, bucket, or process (e.g. *"runs as root on each user's VM via systemd timer"*, not just *"the updater"*).
3. **When it runs:** Trigger and cadence (e.g. *"only on `main` push"*, *"every 5 minutes when idle"*, *"once on first boot"*).

### 3. Avoid Unexplained Jargon & Coined Shorthand
- If a term is plain Linux/infra jargon (`tarball`, `flock`, `control plane`, `MALLOC_ARENA_MAX`), give a 1-sentence plain-English analogy before using it.
- Never assume the reader remembers internal helper names or prior PR shorthand—anchor every reference to what it *does* and link the exact file/line.

### 4. Pair With `visualize` When Topology Matters
- If the explanation involves **≥3 interacting components, trust/network boundaries, or async/retry loops**, pair the bottoms-up walkthrough with a 2D block diagram using the **`visualize`** skill (keeping prose outside the diagram).
