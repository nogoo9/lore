# Architecture — Lore

**Lore** is a zero-bloat static Astro 7 portfolio archiving `eterna2`’s dark-fantasy universe across six interconnected collections—graphic novels, prose fiction, poems, character designs, world lore, and short films—with instant offline rendering and seamless Cloudflare R2 switching.

## 1. Content Taxonomy (`apps/web/src/content/`)

All content is validated at build time with Zod schemas in `apps/web/src/content.config.ts`:

| Collection | Route | Purpose |
| :--- | :--- | :--- |
| `novels/` | `/novels/`, `/novels/[slug]/` | Full comic readers (Paged / Scroll modes, scrubber, keyboard nav, `<dialog>` lightbox, bonus art, EPUB 3 download). |
| `fiction/` | `/fiction/`, `/fiction/[slug]/` | Long-form prose reading room (chapter TOC, Dark / Parchment toggle persisted in `localStorage`, font sizing). |
| `poems/` | `/poems/`, `/poems/[slug]/`, `/poems/haiku/` | Hub-and-spoke anthology with era-filtered plate grid/index, individual reading rooms (bilingual CJK support), and standalone Haiku chapbook. |
| `characters/` | `/characters/`, `/characters/[slug]/` | Dramatis Personae cards (art-only portrait crops) and full dossiers (complete plate, bindings, currency, cues, archival studies). |
| `lore/` | `/world/`, `/world/[slug]/` | Worldbuilding codex linking places, concepts, artifacts, and realms across characters and novels. |
| `films/` | `/films/` | Lazy `youtube-nocookie.com` screening room for 10 short films & musicals on `TechnicallyArt` (`@TechnicallyArt-eterna2`), grouped/filtered by series with R2 posters and offline MP4 fallback. |

## 2. Offline-First & Cloudflare R2 Asset Pipeline

Heavy binaries are **never committed to Git** (`.gitignore` excludes `sources/`, `apps/web/public/media/`, and `*.epub`):

1. **Master Source Archive (Read-Only):**
   - `lore/sources/ai-art/` is a Windows directory junction pointing to `H:\My Drive\Collections\AI-art\` (keeping original 2K PNGs, JPEGs, MP4s, EPUB 3s, and revision history untouched).
   - Optional sibling archival study: `../eterna2/assets/061227_eterna_pencil2.jpg` (2006 Paz Eterna pencil illustration).
2. **Web Derivative Generator (`scripts/prepare-media.py`):**
   - Invoked via `bun run prepare:media` (Python + Pillow + ffmpeg).
   - Emits optimized WebP pages/thumbnails, full character plates + art-only `*-card.webp` crops, MP4 copies + extracted WebP video posters, EPUB 3 downloads, and `media-manifest.json` into `apps/web/public/media/`.
3. **Single-Variable Runtime Switch (`packages/shared/src/index.ts`):**
   - `mediaUrl(key, baseUrl)` resolves `/media/<key>` locally when `PUBLIC_MEDIA_BASE_URL` is unset (offline mode), or `${PUBLIC_MEDIA_BASE_URL}/${key}` when configured for Cloudflare R2.
   - See `apps/web/.env.example`.
4. **Cloudflare R2 Sync (`scripts/upload-media.ts`):**
   - Run `bun run upload:media -- --sync-dir apps/web/public/media --bucket lore-media` (append `--dry-run` to preview without credentials). Reads `media-manifest.json` and mirrors the exact folder tree to R2 with proper MIME types and zero egress fees.

## 3. Design System & Stack

- **Monorepo:** `proto` pins `bun = "1.4.5"` and `moon = "2.6.10"` (`.prototools`, `.moon/workspace.yml`).
- **Frontend:** Astro 7 (`output: 'static'`, `build.format: 'directory'`), strict TypeScript, zero React/Tailwind/CMS overhead.
- **Visual Direction:** Informed by *Prima Persona* (calm editorial rhythm), *Maren* (serif display hierarchy), and *Prisma/Black* (deep gallery canvas so artwork dominates). Uses offline-safe system serif/sans/mono stacks and pigments sampled directly from the artwork (`#09080a` obsidian, `#d4a259` lantern gold, `#b54549` crimson, `#7a9b73` moss).
- **Interactive Islands:** Lightweight vanilla JS only—native `<dialog>` lightbox, Paged/Scroll comic reader, Dark/Parchment prose toggle, HTML5 video playlist switcher, and mobile nav drawer.

## 4. Multi-Agent Workflow

- **Instructions:** `AGENTS.md` is the single source of truth (`CLAUDE.md` imports `@AGENTS.md`).
- **Key Commands:**
  - `bun run prepare:media` — Regenerate `apps/web/public/media/` and `media-manifest.json` from `sources/ai-art/`.
  - `moon run :check` — Type-check `@lore/shared` and `apps/web` (`astro check`).
  - `moon run :build` — Produce static production bundle in `apps/web/dist/`.
  - `bun run upload:media -- --sync-dir apps/web/public/media --bucket <name> --dry-run` — Preview R2 upload manifest.

## 5. Future Upgrade Paths

- **3D Model Viewer:** Add Google's lightweight `<model-viewer>` Web Component for `.glb` turntables hosted on R2 before considering Three.js.
- **Cloudflare Deployment:** Deploy `apps/web/dist` directly to Cloudflare Pages or Workers Static Assets with `PUBLIC_MEDIA_BASE_URL` set to the R2 custom domain.
