---
name: visualize
description: >-
  Use whenever the user asks to visualize something or requests a diagram or
  visual explanation (e.g. "visualize", "show me", "give me a diagram", "draw
  how X works", "map out the architecture"). Enforces crisp 2D SVG block
  diagrams with minimal component blocks, concise typed I/O schemas on
  connecting edges, explicit trust/infra boundaries, a self-contained legend
  and complete acronym glossary, and explanatory prose kept outside the diagram.
---

# Visualize (Technical Block & Schema Diagrams)

Apply these rules whenever producing an architecture, data-flow, state-machine, or system diagram.

## 1. True 2D Spatial Block Topology (Never Stacked Cards)
- Build a real **2D SVG block diagram** where position encodes structure (e.g. left-to-right flow, trust/network zones placed side-by-side, explicit feedback/retry loops, zero line crossings).
- **Never** fake a diagram with stacked dashboard/UI cards or vertical lists of prose boxes.
- Draw explicit **infrastructure or trust boundaries** (e.g. AWS VPC vs. external cloud, client vs. server, process boundaries) as clearly labeled frames enclosing the blocks inside them.

## 2. Minimal Component Blocks
- Represent each architectural component as a compact, distinct **block**.
- Inside each block, state **only what the component is**: name, runtime/role subtitle, and at most 2–4 concise intrinsic config/policy parameters (e.g. `max_active = 6`, `HB timeout = 3m`, `7-day TTL`).
- **Never** write prose sentences inside blocks, and **never** put `IN:` / `OUT:` rows inside blocks.

## 3. Typed I/O Schemas Live on the Connections
- Put all inputs, outputs, payload schemas, and routing conditions **directly on the connecting arrows** as crisp pill labels (e.g. `pending_runs[]`, `ENC(Ref){run,org,user,park}`, `ENC(Outcome){status,task_id}`).
- Leave generous wire channels between blocks and boundary frames so edge pills sit cleanly on their arrows without clipping or touching box borders.
- Differentiate arrow styles/colors semantically (e.g. encrypted cross-boundary wire, internal flow, config/retry loop, legacy/fallback dashed path).

## 4. Self-Contained Legend + Complete Acronym Glossary
- Include a compact footer bar inside the diagram containing:
  1. A **visual legend** explaining every boundary frame and arrow style/color.
  2. An **acronym glossary** defining **every acronym** used anywhere in the diagram (`VPC`, `ECS`, `ALB`, `KMS`, `DEK`, `HB`, `TTL`, `PII`, etc.), separated cleanly with `·` and explicit SVG `dx` spacing so items never run together.
- Avoid invented or cryptic shorthand (`FBK`, `ALT`, `DED`, `Act`); use plain words when a term isn't a real domain acronym.

## 5. Additional Context Stays Outside the Diagram
- Put operational notes, rationale, trade-offs, and clickable file links in **concise bullets outside the diagram** rather than cramming them into blocks.
- When using `html_render`, do not narrate or restate what the diagram already communicates; only add the extra context and links outside it.

## 6. Rendering & Visual Verification
- When `html_preview` and `html_render` are available:
  - Produce self-contained inline HTML + SVG (`viewBox` scaled to `712px` width for the `728px` desktop reply frame with `8px` gutter), styled exclusively with theme CSS variables (`--card`, `--secondary`, `--foreground`, `--muted-foreground`, `--border`, `--code-background`, `--chart-1..6`, `--success`, `--warning`, `--destructive`, `--radius`, `--font-sans`, `--font-mono`) and transparent `html`/`body`.
  - Always run `html_preview` first, **visually inspect the rendered PNG** with `read_file` to catch clipping, overlaps, cramped text, or border collisions, iterate until spotless, then call `html_render` with the exact `contentHeight`.
- In environments without `html_render`, preserve the same block/edge-schema/glossary discipline in Mermaid or a standalone SVG.
