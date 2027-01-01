# AGENTS.md — Lore

Canonical instructions for **Antigravity** and **Claude Code** agents working in this repository.

## Project Summary

**Lore** is a static-first dark-fantasy portfolio monorepo by **eterna2** showcasing:
- **Graphic Novels** (`novels/` — 8 titles, comic reader + bonus art)
- **Short Fiction & Vignettes** (`fiction/` — 2 short stories, 4 vignettes)
- **RPG Archives** (`thelandria/` — 15 D&D chapters under `/rpg/thelandria/`; `l5r/` — 3 Rokugan stories + Tamori Dudigong sheet under `/rpg/l5r/`)
- **Poems & Inscriptions** (`poems/` — 172 illustrated poems + 23 haiku across `/poems/`, `/poems/[slug]/`, and `/poems/haiku/`)
- **Character Designs** (`characters/` — 12 Dramatis Personae dossiers & turnaround studies)
- **World Lore Codex** (`lore/` — 12 cross-linked places, concepts, artifacts, realms)
- **Short Films** (`films/` — 20 animated shorts & musicals hosted on YouTube `@TechnicallyArt-eterna2`)
- **Gallery** (`/gallery/` — 9 curated artwork rooms with 4K desktop wallpaper downloads & New Year 2027 poster/card/GIF)
- **Blog** (`/blog/` — 4 making-of notes and process logs + 2 production scripts)
- **3D Lab** (`/lab/` — click-to-load Three.js isometric diorama of E2bi and Novel using R2 sprites under `lab/`)

See `INTENT.md` for product direction and non-goals, and `docs/ARCHITECTURE.md` for asset pipeline decisions.

## Toolchain & Commands

Managed by **proto** + **moon** + **bun** (pinned in `.prototools`):

```bash
proto install          # Install pinned bun & moon
bun install            # Install workspace dependencies
bun run prepare:media  # Build WebP pages, thumbs, portraits, posters & copy MP4 to public/media/
moon run web:dev       # Start local Astro dev server (works 100% offline)
moon run :build        # Build all projects
moon run :check        # Type-check & Astro diagnostics across all projects
moon run :clean        # Remove build artifacts
bun run upload:media -- --sync-dir apps/web/public/media --bucket <name> --dry-run  # Sync media to R2
```

Do not use `npm` or `yarn` for installs or lockfiles. Use `bun` only.

## Repository Layout

- `.prototools` — Pinned `bun` and `moon` versions
- `.moon/` — Moon v2 workspace and toolchain configs
- `apps/web/` — Astro 7 static portfolio site (`@lore/web`)
- `packages/shared/` — Shared TypeScript types and constants (`@lore/shared`)
- `.agents/rules/` — Modular rules for architecture, media/3D, code style, content/voice/codex sync, and checked-in skill hygiene (`skills-hygiene.md`)
- `.agents/config/project-production.json` — Checked-in non-sensitive project config (repo, deploy domains/R2/YouTube, watermark, character voice IDs, pronunciation locks, video/subtitle defaults)
- `.agents/config/runpod.local.example.json` — Template for private runtime state (copy to gitignored `.agents/local/runpod.local.json`)
- `.agents/local/runpod.local.json` — **Gitignored** private pod IDs, cloud/account type, budget cap, and billing history (never store API keys here; use `RUNPOD_API_KEY` env var)
- `.agents/local/paths.local.json` — **Gitignored** machine-specific media archive paths (repo symlink lives at `sources/ai-art/`)
- `.agents/skills/cloudflare-lore-deploy/` — Cloudflare R2 + Workers Static Assets + YouTube deploy runbook
- `.agents/skills/fft-isometric-sprite-pipeline/` — Gemini isometric pixel-art sprite slicing, scale calibration, and diorama integration
- `.agents/skills/anime-action-studio/` — Composite router + knowledge base orchestrating the modular anime action suite (`fight-ekonte-director`, `action-3d-previs`, `wan-vace-runpod`, `omni-action-video`, `sakuga-post-edl`)
- `.agents/plugins/anime-action-studio/` — Workspace Antigravity plugin manifest + native subagents (`fight-ekonte-artist`, `sakuga-choreographer`); bundle all 6 skills + agents into a global plugin via `bun run scripts/pack-anime-action-plugin.ts`
- `docs/ARCHITECTURE.md` — Asset strategy, 3D viewer design, and scaling brainstorm
- `LICENSING.md` / `LICENSE` / `LICENSE-CONTENT` — Split license (`MIT` code, `CC-BY-NC-ND-4.0` art & lore)
- `SECURITY.md` / `CONTRIBUTING.md` / `CODE_OF_CONDUCT.md` — OpenSSF community & security docs

## Agent Collaboration (Antigravity + Claude Code)

- **Keep changes minimal** (follow `ponytail` principles: reuse existing Astro primitives, avoid speculative dependencies).
- **Use installed skills when relevant**:
  - `astro` for `.astro` components, content collections, routing, and static builds
  - `ponytail` / `ponytail-review` for minimal implementations and reviews
  - `egm` (Elephant-Goldfish Model) for design specs, multi-lens reviews, and drift checks
- **Respect `INTENT.md`** before proposing new features, frameworks, or CMS layers.
- **Never commit heavy raw media** (`.psd`, `.blend`, `.fbx`, `.mov`, uncompressed `.gltf`). Follow `.agents/rules/media-and-3d.md`.
- **Avoid AI-writing anti-patterns in all copy.** Before finalizing any text, blurb, bio, caption, or story edit, read and cross-reference `.agents/rules/content-and-voice.md` (no em-dash overuse, binary contrast formulas, stock LLM adjectives, calm-adverb stacking, rule-of-three padding, SaaS phrasing, prompt-changelog leaks, museum-placard distancing, or stale facts/local paths; third-person bios; creator-focused `/blog/`).
- **Keep Characters & World Codex synced on new content.** Whenever adding a graphic novel, poem, fiction piece, short film, or concept sheet, follow Section 2 of `.agents/rules/content-and-voice.md` to update affected `characters/*.md`, `lore/*.md`, symmetrical `loreSlugs`/`appearances`, `characters/index.astro` profile-sheet bands, and cohesive profile avatars (fresh R2 keys).
- **Follow Homepage Cover Ordering Rules.** On `/`, randomize the 3 hero triptych cards client-side (1 novel, 1 portrait fiction, 1 illustrated poem, shuffled across left/center/right) and sort every remaining section most recent first (see Section 3 of `.agents/rules/content-and-voice.md`).
- **Always run verification** (`moon run :check` and `moon run :build`) before claiming work is done.
