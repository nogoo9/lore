---
name: cloudflare-lore-deploy
description: >-
  Reference playbook for deploying the Lore static Astro 7 portfolio to
  Cloudflare Workers Static Assets (lore.nogoo9.xyz) with Cloudflare R2 media
  hosting (media.nogoo9.xyz), Wrangler configuration, GitHub Workers Builds
  CI/CD, R2 sync, and EPUB 3 validation. Use when deploying, updating, or
  troubleshooting Lore on Cloudflare.
---

# Cloudflare Deployment Reference — Lore (`lore.nogoo9.xyz`)

## Overview

Deploys **Lore** (`https://github.com/nogoo9/lore.git`) as a split architecture on Cloudflare:

- **Site shell → `https://lore.nogoo9.xyz` (Cloudflare Workers Static Assets)**
  - Serves `apps/web/dist/` excluding `media/` (static HTML pages + bundled JS/CSS/SVG, including the Three.js `3D Lab` chunk).
  - Pure static Astro 7 (`output: 'static'`), so no `@astrojs/cloudflare` SSR adapter is needed.
  - Configured via `apps/web/wrangler.jsonc` and auto-deployed from GitHub via **Workers Builds**.
- **Heavy media archive → `https://media.nogoo9.xyz` (Cloudflare R2 bucket `lore-media`, Standard)**
  - Hosts non-video assets from `apps/web/public/media/` (`media-manifest.json`), including the `28` `lab/` files (`~482 KB` sprites, FX, and `poster.webp`).
  - Required because Workers Static Assets caps individual files at **`25 MiB`**, and two EPUBs exceed it:
    - `epubs/Desires-Fool_eterna2.epub` (`102.44 MB`)
    - `epubs/Not-Alone_eterna2.epub` (`51.70 MB`)
  - Fits inside R2 Standard free tier (`10 GB`/mo storage → ~2.5% used, `1M` Class A, `10M` Class B, `$0` egress).
- **Short films & musicals → YouTube (`youtube-nocookie.com` lazy embed)**
  - Offloads all `9` MP4 films (`115.96 MB`) to YouTube for free HD streaming, mobile playback, and captions.
  - Poster thumbnails (`films/*-poster.webp`) stay on R2 so `/films/` loads instantly with zero upfront YouTube cookies or script bloat.
  - Each film in `apps/web/src/content/films/<slug>.md` takes `youtubeId: "<VIDEO_ID>"` (falls back to local `videoKey` MP4 when `youtubeId` is unset for offline previews).

## Dependencies

Reference these installed skills rather than duplicating generic platform docs:

- `wrangler` — Wrangler CLI commands, config validation, secrets, and `wrangler deploy --dry-run`.
- `frameworks-on-cloudflare` — Workers Static Assets routing rules for static Astro sites.
- `astro` — Astro 7 build/check commands and content collections.

## Environment Snapshot (verified 2026-12-24)

| Resource | Value |
| :--- | :--- |
| Cloudflare account | Owner's Cloudflare account *(resolved via `wrangler whoami` — do not commit IDs/emails)* |
| Zone | `nogoo9.xyz` (active, Free plan) |
| Existing DNS | `@`, `www`, `opendv` → GitHub Pages (`lore` and `media` are free) |
| Existing Workers | `engineer4ai`, `engineer4ai-production`, `engineer4ai-staging`, `when-llm-fail` |
| R2 bucket | `lore-media` (provisioned: `APAC`, `Standard`, custom domain `media.nogoo9.xyz`, `minTLS: 1.2`, CORS via `scripts/r2-cors.json`) |
| Worker name | `lore` |
| Local toolchain | Node `v24.16.0`, Bun `1.4.5`, Moon `2.6.10`, Wrangler `4.177.0`, Python + Pillow + `ffmpeg`, `epubcheck` v5.4.0 |
| Config files | `apps/web/wrangler.jsonc`, `apps/web/public/.assetsignore`, `apps/web/public/_headers`, `scripts/r2-cors.json` |

## Quick Start

```powershell
# 1. Regenerate local web derivatives + media-manifest.json
bun run prepare:media

# 2. Preview R2 upload (skips YouTube MP4s, zero writes)
$env:R2_BUCKET = "lore-media"
bun run upload:media -- --sync-dir apps/web/public/media --dry-run

# 3. Verify R2 production build locally (0 `/media/` leaks)
$env:PUBLIC_MEDIA_BASE_URL = "https://media.nogoo9.xyz"
moon run :build --force
```

## Workflow

### 1. Enable R2 & Provision `lore-media`
1. **One-time dashboard step:** Cloudflare Dashboard → **R2 Object Storage** → enable R2 (payment method required even on the free tier).
2. Create bucket **`lore-media`** (Standard storage class).
3. Attach **Custom Domain** **`media.nogoo9.xyz`** directly to the bucket (do **not** use `r2.dev`, which is dev-only and rate-limited with `429`s).
4. Configure **CORS Policy** on `lore-media` to allow `GET` / `HEAD` from `https://lore.nogoo9.xyz` (not required for `<img>` or `<video>`, but future-proofs `.glb` 3D `<model-viewer>` fetches).
5. Cache headers: `scripts/upload-media.ts` sets `Cache-Control: public, max-age=86400` because updated assets reuse the same object keys (e.g., `novels/bittersweet/page-01.webp`).

### 2. YouTube Short Films (`TechnicallyArt` / `@TechnicallyArt-eterna2`)
All 10 films (`126.96 MB`) are published as **Public** on [TechnicallyArt](https://www.youtube.com/channel/UCqRfWyUUi3erIbMPmhg7_0g) (`@TechnicallyArt-eterna2`) with **AI use = Yes, AI was used** and **Not made for kids**, and their `youtubeId` + `youtubeUrl` fields are stored directly in `apps/web/src/content/films/<slug>.md` so CI/CD materializes lazy `youtube-nocookie.com` embeds and watch links automatically:

| Film Markdown | Duration / Size | YouTube ID / URL | Master MP4 Path |
| :--- | :--- | :--- | :--- |
| `apps/web/src/content/films/desires-fool-act-01.md` | `0:35` / `20.42 MB` | `jIzMM6wXM20` / https://youtu.be/jIzMM6wXM20 | `2026-12-23_Desires-Fool\films\2026-12-23_desires-fool_act-01_where-the-tethers-meet.mp4` |
| `apps/web/src/content/films/desires-fool-act-02.md` | `0:41` / `23.86 MB` | `DDFQ4VilUUI` / https://youtu.be/DDFQ4VilUUI | `2026-12-23_Desires-Fool\films\2026-12-23_desires-fool_act-02_the-fools-bargain.mp4` |
| `apps/web/src/content/films/desires-fool-teaser.md` | `0:15` / `9.43 MB` | `ifRnVnRdC0k` / https://youtu.be/ifRnVnRdC0k | `2026-12-23_Desires-Fool\films\2026-12-23_desires-fool_teaser_illustrated-stage.mp4` |
| `apps/web/src/content/films/bittersweet.md` | `0:15` / `10.21 MB` | `EHHynCYZHwY` / https://youtu.be/EHHynCYZHwY | `2026-12-23_Bittersweet\videos\2026-12-23_bittersweet_short-musical.mp4` |
| `apps/web/src/content/films/bittersweet-monochrome.md` | `0:15` / `6.67 MB` | `G-hJsVOge6E` / https://youtu.be/G-hJsVOge6E | `2026-12-23_Bittersweet\videos\2026-12-23_bittersweet_monochrome-alternate.mp4` |
| `apps/web/src/content/films/not-alone.md` | `0:41` / `19.31 MB` | `PP-ksZMSx34` / https://youtu.be/PP-ksZMSx34 | `2026-12-23_Not-Alone\videos\2026-12-23_not-alone_scene-05.mp4` |
| `apps/web/src/content/films/a-hug.md` | `0:15` / `8.16 MB` | `fWjMrxFUFQk` / https://youtu.be/fWjMrxFUFQk | `2026-12-23_Never-Forgotten-Always\videos\2026-12-23_a-hug_short-film.mp4` |
| `apps/web/src/content/films/a-crack-a-seam.md` | `0:15` / `9.4 MB` | `GKnnqKC3XlU` / https://youtube.com/shorts/GKnnqKC3XlU | `2026-12-23_Flaw-In-The-Heart-And-Echoes\videos\...` |
| `apps/web/src/content/films/a-flaw-xmas.md` | `0:15` / `8.5 MB` | `Yefqh5slBy8` / https://youtu.be/Yefqh5slBy8 | `2026-12-23_Flaw-In-The-Heart-And-Echoes\videos\...` |
| `apps/web/src/content/films/monday-blood-moon-ambush.md` | `0:15` / `11.0 MB` | `TjNR8qPunSc` / https://youtube.com/shorts/TjNR8qPunSc | `concept-art\monday\videos\2026-12-26_monday_ambush_short-film.mp4` |

### 3. Validate EPUBs, Prepare Media & Sync R2
- Master archive lives at `H:\My Drive\Collections\AI-art\` (linked read-only via Windows junction `lore/sources/ai-art/`).
- Validate any rebuilt EPUB 3 with official W3C EPUBCheck v5.4.0 before syncing:
  ```powershell
  epubcheck "H:\My Drive\Collections\AI-art\2026-12-23_Not-Alone\graphic-novel\Not-Alone_eterna2.epub"
  epubcheck "H:\My Drive\Collections\AI-art\2026-12-23_Desires-Fool\storyboard\Desires-Fool_eterna2.epub"
  epubcheck "H:\My Drive\Collections\AI-art\2026-12-23_Bittersweet\graphic-novel\Bittersweet_eterna2.epub"
  ```
- Regenerate derivatives and `media-manifest.json`:
  ```powershell
  bun run prepare:media
  ```
- Upload non-video assets to R2 (`upload-media.ts` skips `*.mp4`/`*.webm` by default; pass `--include-videos` only to override):
  ```powershell
  $env:R2_BUCKET = "lore-media"
  bun run upload:media -- --sync-dir apps/web/public/media --dry-run
  bun run upload:media -- --sync-dir apps/web/public/media
  ```
  - `upload-media.ts` automatically passes `--content-type`, `--cache-control "public, max-age=86400"`, `--remote`, and—for `*.epub`—`--content-disposition 'attachment; filename="..."'`.

### 4. Verify R2 Mode Build Locally
```powershell
$env:PUBLIC_MEDIA_BASE_URL = "https://media.nogoo9.xyz"
moon run :check
moon run :build --force
# Confirm zero leftover local /media/ references in generated HTML
Get-ChildItem apps/web/dist -Recurse -Filter *.html | Select-String -Pattern '="/media/|data-lightbox-src="/media/|srcset="/media/'
```
*(Unset `$env:PUBLIC_MEDIA_BASE_URL` or start a new shell before running offline preview builds.)*

### 5. Commit & Push `nogoo9/lore`
- Verify `.gitignore` keeps `sources/`, `apps/web/public/media/`, `*.epub`, and `.env` untracked (`git status`).
- Commit source, content, `apps/web/wrangler.jsonc`, `apps/web/public/.assetsignore`, `scripts/`, and `.agents/skills/cloudflare-lore-deploy/`.
- Push to `origin main`.

### 6. Connect GitHub Auto-Deploy (Cloudflare Workers Builds)
In **Cloudflare Dashboard → Compute → Workers & Pages → Create application → Import a repository** → select **`nogoo9/lore`**:

| Setting | Value |
| :--- | :--- |
| Worker name | `lore` (must match `apps/web/wrangler.jsonc`) |
| Root directory | `apps/web` *(if workspace deps fail to resolve from `apps/web`, switch root to `/` and run `bun install && bun run --filter @lore/web build` + `bunx --cwd apps/web wrangler deploy`)* |
| Build command | `bun run build` |
| Deploy command | `bunx wrangler deploy` |
| Build environment variable | `PUBLIC_MEDIA_BASE_URL` = `https://media.nogoo9.xyz` |
| Build Watch Paths | `apps/web/**`, `packages/**`, `package.json`, `bun.lock` |

Deploying `apps/web/wrangler.jsonc` attaches **`lore.nogoo9.xyz`** via `routes` (`custom_domain: true`), automatically creating the DNS record and TLS certificate on `nogoo9.xyz`.

### 7. Smoke-Test Live Production
- Confirm `https://lore.nogoo9.xyz/` loads all routes (including `/lab/`) and fetches artwork/posters/EPUBs/sprites from `https://media.nogoo9.xyz/`.
- Verify every film plays smoothly on `/films/` via lazy `youtube-nocookie.com` embed (zero upfront YouTube requests until clicked).
- Verify EPUB downloads (`Desires-Fool`, `Not-Alone`, `Bittersweet`) save cleanly with `Content-Disposition: attachment`.
- Run `bunx wrangler deploy --dry-run` from `apps/web/` before any config change.

## Common Mistakes

- **Using `r2.dev` in production:** `r2.dev` is throttled (`429`) and bypasses custom-domain caching/WAF. Always use `media.nogoo9.xyz`.
- **Uploading `media/` to Workers Static Assets:** fails on the `25 MiB` per-file cap (`Desires-Fool` EPUB is `102.44 MB`). Keep `media/` in `apps/web/public/.assetsignore`.
- **Relying on `<a download>` cross-origin:** browsers ignore `download` between `lore.nogoo9.xyz` and `media.nogoo9.xyz`; `Content-Disposition: attachment` must be set on the R2 object itself.
- **Setting `Cache-Control: immutable` on reused keys:** overwrites (e.g., cover v2) stay stale for up to a year. Use `max-age=86400` or purge cache after updates.
- **Forgetting `PUBLIC_MEDIA_BASE_URL` in Workers Builds:** CI builds will emit broken `/media/...` URLs since `apps/web/public/media/` is gitignored.
- **Missing `/2007/` in EPUB OPF namespace:** all three `build_epub.py` scripts must use `<package xmlns="http://www.idpf.org/2007/opf" version="3.0">` and `xml:lang="en"` on XHTML roots—always verify with `epubcheck`.
- **Mixing `cf` and `wrangler` for deploys:** this repo uses `apps/web/wrangler.jsonc` + GitHub Workers Builds; do not run `cf deploy` / `cf init` here.
