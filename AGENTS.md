# AGENTS.md — Lore

Canonical instructions for **Antigravity** and **Claude Code** agents working in this repository.

## Project Summary

**Lore** is a static-first dark-fantasy portfolio monorepo by **eterna2** showcasing:
- **Graphic Novels** (`novels/` — 5 titles, comic reader + bonus art + 3 EPUB 3 downloads)
- **Novella & Short Fiction** (`fiction/` — 2 works, Dark/Parchment reading room)
- **Poems & Inscriptions** (`poems/` — 5 entries, broadside anthology with lightbox plates)
- **Character Designs** (`characters/` — 8 Dramatis Personae dossiers & turnaround studies)
- **World Lore Codex** (`lore/` — 6 cross-linked places, concepts, artifacts, realms)
- **Short Films** (`films/` — 7 animated shorts & musicals hosted on YouTube `@TechnicallyArt-eterna2`)

See `INTENT.md` for product direction and non-goals, and `docs/ARCHITECTURE.md` for asset pipeline decisions.

## Toolchain & Commands

Managed by **proto** + **moon** + **bun** (pinned in `.prototools`):

```bash
proto install          # Install pinned bun & moon
bun install            # Install workspace dependencies
bun run prepare:media  # Build WebP pages, thumbs, portraits, posters & copy MP4/EPUB to public/media/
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
- `apps/web/` — Astro 5 static portfolio site (`@lore/web`)
- `packages/shared/` — Shared TypeScript types and constants (`@lore/shared`)
- `.agents/rules/` — Modular rules for architecture, media/3D, and code style
- `.agents/skills/cloudflare-lore-deploy/` — Cloudflare R2 + Workers Static Assets + YouTube deploy runbook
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
- **Always run verification** (`moon run :check` and `moon run :build`) before claiming work is done.
