# Content, Voice & Codex Sync Rules

Mandatory editorial and cross-linking rules for all copy, blurbs, bios, captions, poems, fiction, and new works added to **Lore**.

## 1. Editorial Voice & AI-Writing Anti-Patterns

Every piece of prose written for this site (UI copy, page intros, card summaries, character dossiers, World Codex entries, captions, and film descriptions) represents **eterna2**'s portfolio.

- Use **concise third-person** voice for character bios, summaries, and World Codex entries.
- Keep `/about/` **purely creator-focused** (artwork, editions, licensing, and creator links). Keep build tooling, R2 commands, and local paths strictly in GitHub docs.
- Preserve **eterna2**'s original poems, fiction, and dialogue verbatim unless the user explicitly asks for a line-edit. End every poem entry with `— eterna2`.

Before finishing any text change, cross-reference this 14-point checklist and remove offending patterns:

1. **Em-dash overuse (`—`):** Do not use em-dashes as the default pause, appositive, tacked-on punchline, or clarifying clause across blurbs, character sheets, and captions. Prefer periods, commas, colons, or semicolons. Reserve `—` for attribution (`— eterna2`) and occasional `Label — Title` headings.
2. **Binary contrast formulas:** Cut *"not X, but Y"*, *"less X than Y"*, *"neither X nor Y"*, *"unlike traditional X..."*, *"to everyone else X; around Y..."*, and balanced *"treats X as Y and A as B"* cadences (e.g. avoid *"ends not in iron rigging, but in release"*). State the concrete fact directly.
3. **Stock LLM atmospheric words:** Avoid gratuitous use or stacking of filler adjectives such as *intertwined, enigmatic, melancholic, enchanted, enduring, monolithic, dizzying, tattered, billowing, weathered, shadowy*. Prefer specific visual details visible on the page.
4. **Overused adverbs & intensifiers:** Do not repeat calm adverbs (*quiet / quietly / softly / gently / tenderly / slowly / silently*) or LLM intensifiers (*fiercely, irreversibly, blissfully, deeply, morbidly, genuinely, all-consuming, unbothered*) across short summaries or consecutive beats. Cut pairs like *"fiercely observant"*, *"blissfully blank"*, *"deeply suspicious"*, or *"genuinely unhealthy, all-consuming"*.
5. **Rule-of-three padding & gag lists:** Avoid forcing triple noun, verb, or descriptor lists for rhythm (e.g. *"ink, light, and iron rigging"*, *"quietly, fiercely, and irreversibly"*, *"brightest, quietest, most well-ventilated"*), and avoid 4-item escalating gag lists stuffed into one sentence. List only what actually matters.
6. **SaaS / template marketing phrasing:** Cut hype terms like *"under one fast, distraction-free roof"*, *"distraction-free reading room"*, *"curated visual portfolio"*, or *"exact curated page set"*.
7. **Prompt-changelog and production-meta leaks:** Never expose drafting notes in public captions (no *"3D production reference"*, *"orthographic views"*, *"Colorway exploration"*, *"Revised Cover (v3)"*, *"revised 2-arm edition"*, *"anatomy-corrected edition"*, or repeating character disclaimers multiple times in one dossier).
8. **Museum-placard distancing:** Avoid repeating *"eterna2's original…"* in every sentence and avoid over-explaining moods (*"choosing tenderness over instinct"*). Describe what happens on the page.
9. **Stale facts, raw slugs, and private paths:**
   - Never hardcode aspect ratios or resolutions (e.g. `1280×720`) on shared cards; derive from frontmatter metadata (`aspectRatio`, `resolution`).
   - Always link deep destinations (e.g. `/films/?film=not-alone`, `/poems/#slug`).
   - Resolve human-readable titles/names on cross-link buttons instead of rendering raw lowercase slugs.
   - Keep canonical character names consistent across all entries (e.g. *The Elder Sentinel*, *Echoes*).
   - Keep counts (`README.md`, `AGENTS.md`, `/about/` download buttons) synced with collections.
   - Never expose local Windows paths (`C:\...`, `H:\My Drive\...`), raw export filenames (`.gsheet`, `.gdoc`, `.xlsx`, `.docx`), internal "Archive Notes" sections, Google Drive export bookkeeping, or skipped/non-content file logs (blank templates, Apache logs, email-stripping notes) on public pages. Keep file inventories strictly in local archive folders or private docs.
10. **Over-formatted headers & bold lead-ins:** Do not format every bullet as `**Bold Label:**` followed by 1 to 2 uniform medium-length sentences, separated by `---` horizontal rules between every section. Vary structure, keep raw fragments where they fit, and hold a single cohesive voice.
11. **Generic "quirky indie" humor:** Cut Tumblr-era dry-humor templates (burnt coffee counts, unsanctioned taxidermy at potlucks, damp-sock insults). Ground any humor in details specific to the character and setting.
12. **Prompt-echo telling instead of showing:** Do not repeat a prompt requirement back with inflated adjectives (e.g. *"Beyond a normal fondness, X has a genuinely unhealthy, all-consuming love for cats"*). Show concrete behavior or an observable detail once.
13. **Contradictory carryover across edits:** When adding or revising traits across iterations, rewrite affected lines instead of bolting new clauses onto old copy. Re-read the full sheet for clashes (such as pairing *"empty, blank mind"* with *"fiercely observant"*, or *"night blindness"* with *"moonlit swamps"*).
14. **Over-polished essay-bow endings:** Stop tying every paragraph or section back to an earlier trait with a neat callback line. End notes plainly once the fact is down.

### Quick Pre-Finish Check
Search edited files for `—`, `not .* but `, `neither .* nor`, `less .* than`, `unlike traditional`, `to everyone else`, `\b(quiet|quietly|softly|gently|tenderly|silently|fiercely|irreversibly|blissfully|deeply|morbidly|genuinely|all-consuming|unbothered)\b`, stock words above, `C:\\`, `H:\\My Drive`, `Archive Notes`, and `\.(gsheet|gdoc|xlsx|docx)` before opening a PR. Also scan character sheets manually for uniform `**Bold Label:**` + `---` formatting, generic indie jokes, prompt-echo lines, cross-section contradictions, and callback-bow endings. Confirm any remaining hit is intentional (verbatim poem/dialogue, title label, or technical metadata).

## 2. Characters & World Codex Sync on New Content

Whenever adding a **new graphic novel, poem, fiction piece, short film, or concept sheet**, update both the **Characters** and **World Codex** sections in the same PR (unless the work genuinely introduces zero character or setting connections):

1. **Cross-link existing characters** (`apps/web/src/content/characters/*.md`):
   - Add the new novel/story slug to `appearances` and any new/updated codex slug to `loreSlugs`.
   - Update `summary`, `firstSeen`, `epithet`, `cue`, and body bullets with concrete details grounded in the actual artwork, poem, or film (inspect the final plates/frames before writing).
   - Keep separate characters explicitly distinct where motifs overlap (e.g. **The Dark Knight** vs **Paz Eterna**; the **three Tree Sprites** as Adult, Teen, and Child).
2. **Add or refresh character avatars:**
   - If a character only has a turnaround crop, generate a cohesive `3:4` ink-and-watercolor `Dramatis Personae`-style profile avatar (aged cream parchment, thin double vertical ink borders, full-body 3/4 pose, bottom-right circular vignette medallion, no headers, bio text, or watermarks).
   - Archive the master in `H:\My Drive\Collections\AI-art\concept-art\<character>\` and update `MANIFEST.md`.
   - Export both the uncropped `3:4` dossier image and an edge-padded `4:5` grid card via `scripts/prepare-media.py` using **fresh R2 keys** (e.g. `characters/<slug>-avatar.webp` and `characters/<slug>-avatar-card.webp`) to avoid 24-hour `max-age=86400` browser cache collisions.
   - Upload the new WebPs to R2 (`lore-media`) and confirm HTTP `200` on `media.nogoo9.xyz`.
3. **Update profile-sheet showcases** (`apps/web/src/pages/characters/index.astro`):
   - Add a showcase band if the new work includes a canonical cast or group profile sheet (matching the existing `A FLAW`, `THELANDRIA`, `TRIO`, `APPENDIX`, and `SHEET` bands).
4. **Update World Codex entries** (`apps/web/src/content/lore/*.md` and `apps/web/src/pages/world/index.astro`):
   - Update `relatedCharacters`, `relatedNovels`, `era`, `summary`, and body prose with concrete details from the new work (or add a new codex entry when a distinct realm/place/artifact is introduced).
   - Add symmetrical `loreSlugs` on the new novel/fiction frontmatter so cross-links work in both directions.
   - Refresh the `/world/` intro text whenever new stories expand the codex scope.
5. **Verify before merging:**
   - Run `moon run :check`, R2 build (`PUBLIC_MEDIA_BASE_URL=https://media.nogoo9.xyz`), `REQUIRE_DIST=1 bun test`, and `bun run security`.
   - Visually inspect `/characters/`, any updated character dossier, and `/world/` in Chrome (`naturalWidth > 0`, unclipped medallions/borders, clean copy).
   - After merging, verify the updated pages live on `https://lore.nogoo9.xyz/`.

## 3. Homepage Cover Ordering Rules

Keep `apps/web/src/pages/index.astro` aligned with these rules whenever adding or updating works:

1. **Hero triptych (first section):** Randomize all 3 portrait cards client-side on load by picking 1 graphic novel, 1 portrait short-fiction entry (`coverAspect !== '16 / 9'`), and 1 illustrated poem, then shuffling them across the left, center, and right slots. Keep valid SSR fallback cards (most recent per category) in the static HTML.
2. **All remaining homepage sections (most recent first, matched to orientation with zero orphan cards):**
   - **Graphic Novels, Fiction, Dramatis Personae, World Lore Codex, and Short Films (including series order):** sort by `order` descending (`b.data.order - a.data.order`). Always append new entries at the highest `order` number.
   - **Poems & Inscriptions:** sort by `year` descending, then `order` ascending (`Number(b.data.year) - Number(a.data.year) || a.data.order - b.data.order`), because poems are stored newest-year first (`2026` → `1996`).
   - **Orientation & balanced grid caps (no mixed crops, no orphan trailing row):**
     - `01 Graphic Novels` (`3:4`/`2:3` portrait): `1` latest featured + `6` in `grid-3` (`2×3`).
     - `02 Novella & Short Fiction`: full-width `16:9` cards first (`grid-column: 1 / -1`), then an even count of most-recent `3:4` portrait cards in `grid-2` (currently `4` = `2×2`).
     - `03 Poems & Inscriptions` (`3:4` plates): `1` latest featured + `6` in `grid-3` (`2×3`).
     - `04 Dramatis Personae` (`4:5` avatars): top `4` in `grid-4` (`1×4`).
     - `05 World Lore Codex` (`16:9` plates): multiples of `3` in `grid-3` (currently all `9` = `3×3`).
     - `06 Short Films & Musicals` (`16:9` posters): `1` latest featured series + `4` next most recent series in `grid-4` (`1×4`).
     - Link each section header to its full archive with the total count when capped.
