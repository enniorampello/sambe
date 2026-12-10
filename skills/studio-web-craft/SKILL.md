---
name: studio-web-craft
description: >-
  Read BEFORE building or redesigning any desktop web application or landing
  page. Enforces studio-grade visual direction, radical editorial simplicity,
  anti-AI-slop craft, desktop spatial alignment, authentic product previews,
  and clean frontend engineering.
---

# Studio Web Craft

Apply these principles to every web application or landing page you build. Aim for the quiet authority, strict architectural alignment, tactile materiality, and effortless readability of a world-class independent design studio—never a cluttered template or recognizably AI-generated UI.

---

## 1. Eliminate Recognizable AI UI Tells (Chrome, Numbers, Eyebrows & Clutter)

These habits immediately betray AI-generated interfaces—**avoid all of them completely**:

- **Ban Meaningless Decorative Numbers & Figure Captions:**
  - **Never** add decorative section index numbers (`01`, `02`, `03`, `04`), figure labels (`Fig. 01`, `Fig. 02`), or technical metadata captions beneath visuals (`5 toni`, `22 fps`, `Diagramma A`, `Interactive preview`).
  - Use numbers **only** when they represent real, meaningful data (figures, dates, metrics, counts) or genuine step-by-step instructions.
- **Ban Filler Eyebrows & Kickers Above Headings:**
  - **Never** put small uppercase, dot-prefixed, or muted eyebrow labels above titles (e.g., `• WHAT IT DOES`, `OUR PLATFORM`, `FOR AUDITORS`, `INVESTOR RELATIONS`). Let the **headline itself** open directly with quiet confidence.
- **Sharp Architectural Control Geometry (No Rounded-Square Borders, No Pills, No Button Shadows):**
  - **Never** style buttons, filters, or toolbar actions as `border-radius: 6px–10px` rectangles with a visible grey `1px solid` stroke border, pill buttons (`border-radius: 999px`), or buttons with drop shadows / halo borders.
  - Use **three crisp, sharp (`border-radius: 0–2px`) control registers**:
    1. **Primary Solid CTA:** Crisp sharp-cornered high-contrast fill (`#F4F1EA` on dark, `#11100F` on light), medium weight (`500`), zero shadow.
    2. **Quiet Tinted Surface (Header Login & In-App Preview Controls):** Flat, **borderless, shadowless** low-opacity fill (`background: rgba(244, 241, 234, 0.08)` on dark, `rgba(0, 0, 0, 0.055)` on light; `border: 0; box-shadow: none`), regular weight (`400`). Never add a stroke border or shadow behind a subtle dark-tinted button.
    3. **Bare Typography / Text Actions:** Plain text links with a quiet arrow or hairline underline on hover (`Come funziona`, `View all`)—no box around them.
- **Ban Numbers in Circular Backgrounds:** Never set a number (step index, count, badge) inside a filled or outlined circle. If a step order is real, use plain typographic numerals or none at all.
- **Ban Decorative Graphs & Looping Walkthrough Animations:** No decorative charts, sparklines, or auto-playing product walkthrough animations on marketing pages. Charts belong only where they show real data the visitor came for.
- **Ban Pale-Background Icon & Checkmark Bullet Badges:**
  - **Never** wrap list bullets, checkmarks, warnings, or insight icons inside pale/tinted circles or rounded squares (`24px–36px` tinted chips).
  - Use **bare unboxed monochrome geometric SVG icons** (`14px–18px`, `stroke="currentColor"`, zero background shape or border), tiny `5px` dots, or clean typographic spacing. Avoid generic checkmark (`✓`) icons in editorial pillars—pick specific, domain-authentic geometric marks (e.g., compass, document lines, pen nib).
- **Avoid Cards Wherever Possible (Anti-Box-Itis & Anti-Artificial-Borders):**
  - **Default to NO cards.** If content (features, principles, forms, pricing, testimonials) can live directly on the page ground with clean typography, whitespace, or edge-to-edge crossing structural hairlines, **never** wrap it in a card box.
  - **Ban artificial outlined card boxes:** A `1px solid` bordered rectangle sitting floating inside padded gutters is one of the strongest AI-generated UI tells. When a distinct surface is genuinely needed (such as a minimal diagram tile or focused preview stage), rely on a quiet **flat tonal step with `border: 0`** (`#161513` on `#11100F`) or let structural hairlines run **edge-to-edge** into the outer `.frame` rails—never float thin bordered cards in mid-air.
  - **Ban complex radial gradients inside small panels/graphics:** Keep diagram tiles and graphic panels flat and calm.
- **Ban Fake Browser Chrome & Cliché Clutter:**
  - Never wrap product previews in macOS traffic-light dots, fake URL bars, or floating sticky badges.
  - Never stamp repeated status pills (`New`, category tags, badges) onto every card/row, never use neon glows or scrolling marquees, and never cram 4–5 unrelated micro-widgets into a shapeless bento grid where the eye has no clear focal hierarchy.
- **Ban Square-Cornered Dot-Pills & Muddy Amber Status Tints:**
  - **Never** render statuses or warnings as boxed square-cornered pills containing a colored status dot and brownish-amber fills/borders (e.g., `#D99F59` / `#DDB077`). Stay in calm monochrome editorial typography (e.g., crisp primary ink with a subtle dashed hairline or a minimal monochrome inline SVG glyph).
- **Ban Left-Border Accent & Callout Bands (`border-left: 2px solid ...`):**
  - **Never** add a vertical colored or highlighted left-border stripe (`border-left: 1px–3px solid ...`) to list rows, active items, tool-step blocks, or callout cards—it is a textbook AI-generated UI tell. Only highlight a left edge when a literal geometric connector line attaches to that edge (e.g., a mapping diagram).

---

## 2. Visual Direction, Materiality & Color Discipline

- **Commit to the Product's Authentic World (Never One House Style):** Choose the register native to *this* product:
  1. **Immersive Warm Obsidian (`#11100F` ground, `#151412` surface, `#F4F1EA` warm ivory ink, `#949087` muted stone):** Architectural B2B software, institutional AI platforms, and focused product launches. Pair with whisper-subtle SVG fractal-noise film grain (`~8%` opacity on ground) and brushed-monochrome radial-gradient stage backdrops for tactile depth without loud color.
  2. **Crisp Pure White / Whisper Ivory (`#FFFFFF`, `#F7F7F2`):** Swiss software, institutional tools, and minimalist retail.
  3. **Warm Paper / Archival (`#F6F5F1`, `#FAF8F4`):** Editorial launches, print monographs, and high-trust advisory workspaces.
  4. **Atmospheric Full-Bleed Architectural Photography:** Dignified institutional portals and creative studios.
- **90/10 Color Discipline:** Keep 90%+ of surfaces calm neutral and reserve **at most ONE selective domain-native accent** (or pure warm monochrome when institutional dignity fits best).

---

## 3. Desktop Spatial Grammar, Lines, Alignment & CTA Hierarchy (`1440×900`)

- **Crossing Structural Lines (`+` Intersections):**
  - Give framed layouts continuous outer vertical rails (`border-left` / `border-right` at `1px solid rgba(ink, 0.10–0.12)`) crossed cleanly by full-bleed horizontal section rules (forming crisp `+` intersections).
  - **Never stop horizontal rules short** before meeting a vertical rail—floating/disconnected line stubs look broken and unfinished.
  - **Do not** draw a horizontal divider between the upper hero copy band and the preview stage beneath it; let the stage anchor directly below the copy.
  - **Do not** leave giant dead wireframe quadrants (e.g., empty 25% left rails or empty hero voids); balance negative space with a strong, purposeful focal stage.
- **Strict Equal Corner Insets (Universal Geometric Rule):**
  - Whenever a squared button sits in a corner bounded by horizontal and vertical lines (sticky header top-right, app bar top-right, etc.), its distance to **all adjacent lines must be mathematically identical** (e.g., `20px` top === `20px` bottom === `20px` right in a `76px` header with `36px` buttons; `12px` top === `12px` bottom === `12px` right in a `57px` app bar with `32px` buttons).
  - Align the top-right header action's right edge on **one exact vertical plumb line** with the main content/stage right edge below.
  - **Never stack right-side buttons vertically**—keep button rows horizontal (`display: flex; align-items: center`).
  - Full-width buttons inside a column or rail must span the exact `100%` width of the dividers and elements above them.
- **Standard Top Header & Strict 1-Primary-CTA Rule Above the Fold:**
  - Use a classic top sticky header (brand left, 3–4 section links center, actions right)—**never** a left sidebar as marketing site navigation.
  - **One bright primary CTA above the fold:** At `scrollY = 0`, do **not** put a second bright primary CTA in the header competing with the hero's primary CTA. Show only the flat, borderless, shadowless dark-tinted `Login` button at top-right.
  - When the hero CTA scrolls out of view, smoothly slide `Login` left (`margin-right: 10px`) and reveal the bright primary CTA beside it at the exact same height (`36px`) and corner inset (`20px`).
- **Two-Column Upper Hero + Dominant Stage (`1440×900`):**
  - Upper band: 2-line two-tone headline on the left; concise 2-line paragraph + horizontal CTA row (1 primary solid button + optional bare text link) aligned on the right.
  - Directly below: one substantial, calm focal stage (either an authentic, domain-grounded app preview or clean editorial visual) that fills the viewport naturally and invites scrolling into the next section.
- **Strict Column Alignment for Every Section Below the Hero:**
  - Every section header's right-side subtitle/copy MUST snap to a real column edge (e.g., the exact right-column left edge of the hero's `1fr 1fr` grid, or the exact left edge of column 2/3 below)—never float at an arbitrary `justify-content: space-between` width in the middle of the page.
  - **Top-aligned feature bands with a continuing horizontal rule:** In alternating `copy | preview` feature sections, **never vertically center** the copy column floating in mid-air beside the preview. Run a continuous `1px` horizontal line across the full container width aligned with the exact top edge of the preview, and place the feature headline and paragraph directly underneath that line on the opposite side.
  - Give major product capabilities **spacious, dedicated alternating chapters** (one clear focal preview per chapter) rather than cramming unrelated widgets together; alternate section rhythms so no two consecutive bands share the same layout.
  - Forms live directly on the open architectural ground (centered vertical stack or clean open columns, flat borderless tonal inputs, zero outer card box).

---

## 4. Authentic, Usable Product Previews (When Showing Software)

When a hero or section showcases the product interface:

- **Never Mix Landing-Page Marketing Copy Into App Previews:**
  - Everything inside a product preview must be **100% real, usable UI** that an expert user would actually see and interact with inside the application.
  - **Never** add marketing KPI banners (`"Compliant · Standard X"`, `"10-year retention"`), explanatory feature blurbs under table rows telling experts what standard domain terms mean, or promotional footer strips (`"Export anytime"`) inside an app preview. Keep all value propositions and explanations in the page's copy column; keep the preview purely authentic software (real tabs, controls, data tables, expandable rows, files, and quiet real-app metadata).
- **Ground Every Label in the Real Product:** Inspect the actual codebase/docs for exact stage names, domain metrics, and workflow items—never invent generic SaaS filler.
- **Make the Preview Look Genuinely Usable & Navigable:**
  - Include real top-level stage tabs (matching the product's actual workflow stages) and a **real secondary navigation list** (e.g., a quiet sidebar nav at the bottom of the left rail with a clear active state) so the interface reads as a working, navigable application rather than an inert receipt or static card.
  - Anchor the left rail with 1–3 high-resonance domain numbers/benchmarks above the navigation list—no metric footers, no redundant labels, no decorative charts.
- **Collapse Redundant Columns into One Clean Trailing Slot:**
  - In main work lists/tables, avoid separate `Status` and `Action` columns where half the action cells sit empty. Collapse them into **one right-aligned trailing slot** per row: show either the live progress indicator (`◌ In corso`), the single actionable quiet button (`Esamina` / `Approva`), or the completed state (`Verificata`), while the concise detail sits directly beneath the item title on the left.
- **Zero Information Repetition Inside Preview Rows:**
  - Never duplicate a row's status or action in both subtext and its right-side state/button (e.g., no *"letter ready to prepare"* subtitle beside a *Generate letter* button, no *"discrepancy"* subtitle beside a *Discrepancy* badge).
- **Live Progress Without Loud Animation:**
  - Communicate active agent/background work using a **minimal rotating `13px` SVG arc spinner + subtle text shimmer** (disabled cleanly under `prefers-reduced-motion: reduce`)—never flashing dots or loud progress bars.
- **Respect CTA Hierarchy Inside the Preview:**
  - All in-preview buttons use the muted flat tinted surface (`rgba(ink, 0.08)`, borderless, shadowless)—never bright white/ivory fills that compete with the page's primary CTA above.
- **Stage Previews on a Textured Backdrop with a Seamless `mask-image` Dissolve:**
  - Give app previews embedded in feature sections a subtle textured stage backdrop (e.g., brushed monochrome grain) distinct from the page ground so they unmistakably read as embedded software windows rather than raw tables floating on the page.
  - Dissolve the bottom of cropped preview stages seamlessly into the page ground with CSS `mask-image: linear-gradient(...)` rather than an opaque gradient overlay, which avoids visible grain-seam edges against a textured body background.
- **Mute Secondary Encodings Inside Dark Previews:**
  - Keep secondary status and risk glyphs (stepped bars, indicators, subtle hairlines) calmly muted in warm-neutral opacities rather than high-contrast pure white, reserving bright ink for primary titles and figures so the UI stays quiet, refined, and legible at a glance.
- **Ban ALL-CAPS Tracked Section Labels Inside Product Previews:**
  - **Never** set group or section headers inside product UI previews in shouted tracked uppercase (`PIANIFICAZIONE`, `ESECUZIONE`). Use calm Sentence case (`Pianificazione`, `Esecuzione`) in muted weight and color (`12px–13px`, `letter-spacing: 0`, `text-transform: none`).

---

## 5. Typography, Copy & Editorial Hierarchy

- **Calm Sans Authority & Two-Tone Headlines:**
  - Prefer a crisp, regular-weight (`400`) geometric/neo-grotesque sans (`Inter`, `Plus Jakarta Sans`, `DM Sans`) at a calm, architectural scale (`~44px` hero `<h1>` on `1440px` desktop, `1.12` leading, `-0.032em` tracking)—not billboard-sized display type.
  - Two-tone headlines (first line full ink, closing line/word muted stone) create quiet rhythm without bolding, italics, or color gimmicks.
  - Use serif (`Cinzel` or editorial serif) sparingly where brand identity calls for it (e.g., an uppercase wordmark), and keep UI/body copy crisp sans with `font-variant-numeric: tabular-nums` on every real figure.
- **Sharp, Direct Copy (Anti-Cliché):**
  - Keep hero copy concrete and concise (2 short headline lines; 2-line opening paragraph max).
  - Never use worn SaaS formulas (*"Meno X, più Y"*, *"come dovrebbe essere"*, *"senza lavoro manuale"*), never enumerate raw document types, and never tack compliance/qualifier phrases awkwardly after a trailing comma.
- **Declarative Domain-Object Voice:**
  - Avoid both 2nd-person tutorial narration (*"Carichi i dati, selezioni le voci, ottieni..."* / *"You upload, you click..."*) and repetitive brand-as-subject loops (*"<Product> maps..."*, *"<Product> checks..."*).
  - Make the **domain artifact or workflow** the grammatical subject (e.g., *"Every account maps to the statutory layout"*, *"Journal anomalies surface across the full ledger"*). Name the human role only for judgment or sign-off, and name the AI/agent only inside the section specifically about the agent.
- **Zero Missing-Glyph Boxes (`□`):** Never place exotic Unicode symbols (`★`, `✦`, `◈`, `⌘`, `↺`, `⬡`, emojis) inside webfont text; use crisp inline `<svg>` (`stroke="currentColor" stroke-width="1.5"`).

---

## 6. Visual Craft: Photography, Graphics & Motion Safety

- **Frameless Conceptual Visuals (When Not Showing Product UI):** Let architectural photography or clean dithered/geometric artwork breathe without caption footers or noisy overlays.
- **Eager-Loaded Photography:** Always use `object-fit: cover` and **never** put `loading="lazy"` on `<img>` tags so every image resolves cleanly with `naturalWidth > 0`.
- **Inline SVGs Only** for icons and brand marks (never external icon CDNs).
- **Motion & Canvas Safety:** Paint Frame 0 synchronously; never hijack `wheel`/`touch` scroll (`touch-action: pan-y`); honor `prefers-reduced-motion: reduce` on all transitions, spinners, and shimmers.

---

## 7. Bulletproof Frontend Engineering & Accessibility

- **CSS & Stacking Discipline:**
  - Include `[hidden] { display: none !important; }`, cohesive `:root` tokens, zero horizontal overflow (`overflow-x: hidden` only as guard, never hiding real layout bugs), and clean `z-index` layering.
  - Above-the-fold content is always `opacity: 1` immediately on load.
- **Honest Controls & Clean State:**
  - Zero dead `href="#"` links; targeted DOM updates without empty `catch {}` blocks; explicit `aria-label` on icon-only controls; full keyboard focus visibility (`:focus-visible`) and dialog accessibility (`inert`, focus trap, `Escape`, focus restore).

---

## 8. Pre-Finish Verification (Code + Visual)

Before finishing:
1. Syntax-check all JS with `node --check`.
2. Audit: zero decorative section/figure numbers, zero eyebrows above headings, zero figure captions, zero browser-chrome dots, zero rounded-square grey-bordered buttons, zero pill CTAs, zero shadows/borders behind flat dark-tinted buttons, zero square dot-pills or muddy amber status tints, zero left-border accent/callout bands on rows or cards, zero ALL-CAPS tracked section labels inside product previews, zero numbers in circles, zero decorative charts, zero sidebar marketing nav, zero disconnected/stopping-short structural lines, zero pale-circle icon bullets, zero `loading="lazy"` on `<img>`, and zero dead `href="#"` links.
3. **Visual & Geometric Self-Check (`1440×900`):** Render both the initial viewport (`scrollY = 0`) and scrolled sticky-header state, inspect the rendered PNGs directly, and verify:
   - Equal corner insets on every corner-adjacent squared button (`top === bottom === right`).
   - Exact vertical plumb alignment between nav right edge, stage right edge, and outer rails.
   - Single bright primary CTA above the fold; clean scroll reveal of the sticky header CTA.
   - Clean, scannable preview hierarchy with zero clipped rows, zero awkward wraps, zero console/page errors, and `0px` horizontal overflow.
   Fix every defect you spot before replying.
