# Lore — Dark-Fantasy Archive by eterna2

[![Code License: MIT](https://img.shields.io/badge/code-MIT-d4a259.svg)](LICENSE)
[![Content License: CC BY-NC-ND 4.0](https://img.shields.io/badge/art%20%26%20lore-CC%20BY--NC--ND%204.0-b54549.svg)](LICENSING.md)
[![CI](https://github.com/nogoo9/lore/actions/workflows/ci.yml/badge.svg)](https://github.com/nogoo9/lore/actions/workflows/ci.yml)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/nogoo9/lore/badge)](https://scorecard.dev/viewer/?uri=github.com/nogoo9/lore)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18648/badge)](https://www.bestpractices.dev/projects/18648)

**Lore** is a fast, static-first dark-fantasy portfolio and visual archive created by **eterna2**, gathering graphic novels, prose fiction, poems, character designs, world lore, and animated short films under one distraction-free site.

- **Site:** https://lore.nogoo9.xyz *(Cloudflare Workers Static Assets)*
- **Media CDN:** https://media.nogoo9.xyz *(Cloudflare R2 `lore-media`)*
- **Short Films:** [TechnicallyArt (`@TechnicallyArt-eterna2`) on YouTube](https://www.youtube.com/channel/UCqRfWyUUi3erIbMPmhg7_0g)
- **Creator:** [@nogoo9](https://github.com/nogoo9) (`eterna2`)

---

## Collections

| Section | Route | Count | Highlights |
| :--- | :--- | :---: | :--- |
| **Graphic Novels** | `/novels/` | 8 | Paged/Scroll comic reader, auto 2-page spread on wide screens, gallery thumbnails, `<dialog>` zoom lightbox, and bonus art. |
| **Fiction** | `/fiction/` | 6 | Short stories (*Desire’s Fool*, *Small Little Lake*) and vignettes (*Dream – Not Alone*, *The Whispering Hand*, *Curfew on Cobblestone Street*, *Nothing of Life*) with Dark/Parchment themes. |
| **RPG Archives** | `/rpg/` | 15 + 4 | *Thelandria* D&D campaign archive (`/rpg/thelandria/`) and *Legend of the Five Rings* Rokugan stories & *Tamori Dudigong* character sheet (`/rpg/l5r/`). |
| **Poems & Inscriptions** | `/poems/` | 172 (+ 23 haiku) | Hub-and-spoke anthology: era strip plot, theme/style/language filters (`/poems/`), individual reading rooms (`/poems/[slug]/`) with bilingual CJK & MP3 audio support, and standalone Haiku chapbook (`/poems/haiku/`). |
| **Characters** | `/characters/` | 12 | Dramatis Personae cards, turnaround studies, and dossiers. |
| **World Lore** | `/world/` | 12 | Cross-linked places, concepts, artifacts, and realms. |
| **Short Films** | `/films/` | 20 | Series-filtered screening room using lazy `youtube-nocookie.com` embeds (zero upfront cookies/iframes; all films tagged AI-generated on YouTube). |
| **Gallery** | `/gallery/` | 9 rooms | Curated rooms for 4K desktop wallpapers, 9:16 mobile lock screens, New Year 2027 poster/card/GIF, watercolor & ink sets, film stills & storyboards, model sheets, and 2004–2006 originals. |
| **Blog** | `/blog/` | 4 (+ 2 scripts) | Making-of notes, process strips, production scripts, code/prompt samples, and archival drafts with Dark/Parchment reading modes. |
| **3D Lab** | `/lab/` | 1 | Click-to-load Three.js isometric diorama of E2bi, Novel, and Monday & Horlicks with 4 render modes (`Raw`, `Pixel 3x`, `Soft`, `Scale2x`), stationary idle loops, and 9 skills. |

---

## Architecture

```mermaid
flowchart LR
  M["Master Archive (H:\\My Drive\\Collections\\AI-art)"] -->|"scripts/prepare-media.py"| P["apps/web/public/media/ (gitignored)"]
  P -->|"933 non-video files (222.83 MB)"| R2["Cloudflare R2: lore-media (media.nogoo9.xyz)"]
  M -->|"20 MP4 films"| YT["YouTube: TechnicallyArt (@TechnicallyArt-eterna2)"]
  C["apps/web/src/ (Astro 7 + Zod)"] -->|"PUBLIC_MEDIA_BASE_URL=https://media.nogoo9.xyz"| W["Cloudflare Workers Static Assets (lore.nogoo9.xyz)"]
  R2 -.->|"Images, posters, audio"| W
  YT -.->|"Lazy youtube-nocookie embeds"| W
```

- **Pure static Astro 7** (`output: 'static'`) — zero React/Tailwind/CMS bloat, zero backend/database.
- **Single-variable media switch** (`packages/shared/src/index.ts`): leave `PUBLIC_MEDIA_BASE_URL` unset for 100% offline `/media/...` previews, or set `https://media.nogoo9.xyz` for production R2 builds.
- **Workers Static Assets `.assetsignore`** excludes `media/` so the deployed bundle stays tiny (`< 1 MB`) and avoids Workers’ `25 MiB` per-file cap.
- **Short films on YouTube** with `youtubeId` and `youtubeUrl` committed in `apps/web/src/content/films/*.md` so CI/CD materializes lazy embeds and watch links automatically.

---

## Quick Start (Local Development)

Toolchain versions are pinned in [`.prototools`](.prototools) (`bun = 1.4.5`, `moon = 2.6.10`):

```bash
# Install pinned toolchain (optional if bun & moon are already installed)
proto install

# Install workspace dependencies (use bun only — not npm or yarn)
bun install

# Generate optimized WebP pages, thumbs, portraits & posters (requires Python + Pillow + ffmpeg)
bun run prepare:media

# Type-check & Astro diagnostics across all packages
moon run :check

# Build static production bundle (apps/web/dist/)
moon run :build

# Run unit tests & production bundle verification
bun test

# Start local Astro dev server
moon run web:dev
```

*(Heavy media assets in `sources/` and `apps/web/public/media/` are intentionally excluded from Git. Without local media, `moon run :check` and `moon run :build` still succeed for code changes.)*

---

## Production Media & Deployment

### Sync Non-Video Assets to Cloudflare R2

`scripts/upload-media.ts` reads `apps/web/public/media/media-manifest.json`, skips `.mp4`/`.webm` files by default (hosted on YouTube), sets `Cache-Control: public, max-age=86400`, and adds `Content-Disposition: attachment` on downloadable wallpaper JPEGs (because browsers ignore cross-origin `<a download>`):

```bash
# Preview upload (933 objects, zero writes)
bun run upload:media -- --sync-dir apps/web/public/media --bucket lore-media --dry-run

# Sync to R2
bun run upload:media -- --sync-dir apps/web/public/media --bucket lore-media
```

The version-controlled CORS policy lives in [`scripts/r2-cors.json`](scripts/r2-cors.json) (read-only `GET`/`HEAD` from `https://lore.nogoo9.xyz`).

### Build in R2 Mode

```bash
PUBLIC_MEDIA_BASE_URL=https://media.nogoo9.xyz moon run :build --force
```

Deployment targets **Cloudflare Workers Static Assets** via [`apps/web/wrangler.jsonc`](apps/web/wrangler.jsonc) (`lore.nogoo9.xyz`) and **Cloudflare Workers Builds** connected to `nogoo9/lore`. See [`.agents/skills/cloudflare-lore-deploy/SKILL.md`](.agents/skills/cloudflare-lore-deploy/SKILL.md) for the full runbook.

### Hosted Short Films (`TechnicallyArt`)

| Film | YouTube ID | Watch URL |
| :--- | :--- | :--- |
| Desire’s Fool — Act I: Where the Tethers Meet | `jIzMM6wXM20` | https://youtu.be/jIzMM6wXM20 |
| Desire’s Fool — Act II: The Fool’s Bargain | `DDFQ4VilUUI` | https://youtu.be/DDFQ4VilUUI |
| Desire’s Fool — Illustrated Stage Teaser | `ifRnVnRdC0k` | https://youtu.be/ifRnVnRdC0k |
| Bittersweet — A Love Passé | `EHHynCYZHwY` | https://youtu.be/EHHynCYZHwY |
| Bittersweet — Monochrome Perspective | `G-hJsVOge6E` | https://youtu.be/G-hJsVOge6E |
| I Am Not Alone | `PP-ksZMSx34` | https://youtu.be/PP-ksZMSx34 |
| A Hug — Never Forgotten, Always | `fWjMrxFUFQk` | https://youtu.be/fWjMrxFUFQk |
| A Crack, A Seam — A Flaw | `GKnnqKC3XlU` | https://youtube.com/shorts/GKnnqKC3XlU |
| A Flaw — Merry Christmas Special | `Yefqh5slBy8` | https://youtu.be/Yefqh5slBy8 |
| Monday — Blood Moon Ambush | `TjNR8qPunSc` | https://youtube.com/shorts/TjNR8qPunSc |
| Demon Hunter — New Year 2027 Special | `JVPvjfzQI34` | https://youtube.com/shorts/JVPvjfzQI34 |
| Starlight & Dragon Flame — New Year 2027 Song | `wdux9zl-Jdc` | https://youtube.com/shorts/wdux9zl-Jdc |
| Curfew on Cobblestone Street | `UdMxbyl7_Xk` | https://youtu.be/UdMxbyl7_Xk |
| Curfew on Cobblestone Street v2 | `CT_lCtfAr3g` | https://youtu.be/CT_lCtfAr3g |
| Monday — The Daylight Witch | `WUWdxypkbk4` | https://youtu.be/WUWdxypkbk4 |
| Dreams in Dark | `Mn7N9YYBNWk` | https://youtu.be/Mn7N9YYBNWk |
| Dreams in Dark — Mandarin (暗夜之梦) | `nkuWx7AeXhw` | https://youtu.be/nkuWx7AeXhw |
| 曜一 · 白晝聖女 — 角色介紹 PV (Monday: The Daylight Witch) | `bWAPFguy5bI` | https://youtu.be/bWAPFguy5bI |
| Come True 《成真》 | `kpI9_lcFwnA` | https://youtu.be/kpI9_lcFwnA |
| NOONBREAK · A Fresh New Day (破晓・新岁) | `8C-z51nptg4` | https://youtu.be/8C-z51nptg4 |

---

## Repository Structure

```text
lore/
├── apps/web/                  # Astro 7 static portfolio (@lore/web) & wrangler.jsonc
│   ├── public/.assetsignore   # Excludes media/ from Workers Static Assets bundle
│   └── src/
│       ├── content/           # Typed collections (novels, fiction, thelandria, l5r, poems, characters, lore, films, blog, scripts)
│       ├── components/        # Nav, Lightbox, FilterChips, ReaderShell, ShowcaseCard, EntryPager, SectionHead, YouTubeEmbed
│       ├── layouts/           # BaseLayout
│       ├── pages/             # Static routes (incl. /poems/[slug]/ and /poems/haiku/)
│       └── styles/            # Design tokens & responsive CSS
├── packages/shared/           # Shared TypeScript types & mediaUrl() helper (@lore/shared)
├── scripts/                   # prepare-media.py, upload-media.ts, r2-cors.json
├── docs/ARCHITECTURE.md       # System & asset pipeline design
├── .github/                   # CI, Scorecard, Dependency Review, Dependabot, templates
└── .agents/                   # Agent rules & cloudflare-lore-deploy skill
```

---

## Documentation & Policies

- [Licensing (`LICENSING.md`)](LICENSING.md) — **MIT** for code, **CC BY-NC-ND 4.0** for creative works (with attribution template & commercial licensing info)
- [Contributing (`CONTRIBUTING.md`)](CONTRIBUTING.md) — How to report issues, submit PRs, and follow repo standards
- [Code of Conduct (`CODE_OF_CONDUCT.md`)](CODE_OF_CONDUCT.md) — Contributor Covenant v2.1
- [Security Policy (`SECURITY.md`)](SECURITY.md) — Private vulnerability reporting & response SLA
- [Changelog (`CHANGELOG.md`)](CHANGELOG.md) — Notable releases and changes
- [Architecture (`docs/ARCHITECTURE.md`)](docs/ARCHITECTURE.md) — Asset pipeline & static design decisions

---

## OpenSSF Best Practices Posture

- **Dual Licensing:** OSI-approved `MIT` license for software code (`LICENSE`) + `CC-BY-NC-ND-4.0` for original art/lore (`LICENSE-CONTENT`).
- **CI & Supply Chain Security:** SHA-pinned GitHub Actions, least-privilege `permissions`, `persist-credentials: false`, automated type-check/build/`bun test`/R2-leak checks, monthly grouped Dependabot updates, Dependency Review on PRs, **gitleaks** secret scanning, **bun audit**, **OSV-Scanner**, **CodeQL** (`javascript-typescript`, `python`, `actions`), and **OpenSSF Scorecard**. Run locally anytime with `bun test` and `bun run security` (`--report-only` for triage).
- **Static Attack Surface & HTTP Hardening:** Pure static HTML/CSS/vanilla JS — zero backend runtime, zero database, zero user auth — served with `Content-Security-Policy`, HSTS, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`, `COOP`, and `CORP` (`apps/web/public/_headers`).
- **Media Transport Security:** R2 custom domain `media.nogoo9.xyz` enforced at TLS 1.2+ with read-only CORS limited to `https://lore.nogoo9.xyz`.

---

## Licensing & Attribution

- **Software source code** is licensed under the **[MIT License](LICENSE)**.
- **All artwork, graphic novels, prose, poems, character designs, world lore, and short films** are licensed under **[CC BY-NC-ND 4.0](LICENSE-CONTENT)** — you may share unmodified works with credit and a link back to [lore.nogoo9.xyz](https://lore.nogoo9.xyz), **no commercial use and no derivatives without permission**. Commercial licensing, print rights, and commissions remain reserved by **eterna2** (see [LICENSING.md](LICENSING.md)).
