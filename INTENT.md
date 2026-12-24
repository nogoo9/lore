# INTENT.md — Lore

## What Lore Is

A fast, art-first portfolio and visual archive built to let **artworks, concept art, short videos, and 3D studies** stand out without visual clutter or slow page loads.

## Who It Serves

- Art directors, recruiters, and collaborators reviewing finished pieces and process work.
- Visitors browsing on both desktop monitors and mobile devices.
- The creator + AI agents (Antigravity and Claude Code) collaborating to curate, optimize, and publish new work with minimal friction.

## Core Design Principles

1. **Art first, chrome second.** Neutral dark canvas, restrained typography, generous breathing room, zero distracting gimmicks.
2. **Static-first speed.** Zero client JavaScript by default via Astro. Heavy features (lightboxes, video players, 3D viewers) load only when needed.
3. **Structured, portable content.** Every piece is a typed Markdown/MDX entry validated by Zod in `apps/web/src/content.config.ts`. No vendor-locked CMS required.
4. **Heavy media belongs outside Git.** Optimized web derivatives stay lightweight; source masters live in external backup or object storage (e.g., Cloudflare R2 / Git LFS).
5. **Graceful degradation.** If a 3D model or video cannot load, visitors always see a sharp static poster image.

## Non-Goals (For Now)

- No user accounts, comments, likes, or social feed.
- No heavy SPA runtime or client-side router complexity until a clear need arises.
- No database or backend server unless a future feature genuinely requires one.
- No unoptimized 4K raw textures, uncompressed `.gltf`/`.obj`, or auto-playing audio.

## Resolved & Open Decisions

- **Media host (resolved):** Offline local `apps/web/public/media/` for dev; **Cloudflare R2 (`lore-media` / `media.nogoo9.xyz`)** for non-video assets and **YouTube (`@TechnicallyArt-eterna2`)** for short films in production.
- **Hosting target (resolved):** **Cloudflare Workers Static Assets** (`lore.nogoo9.xyz`) via `apps/web/wrangler.jsonc` and GitHub Workers Builds.
- **Licensing (resolved):** Split license — **MIT** for software source code, **CC BY-NC-ND 4.0** for creative works (sharing with credit & link-back, non-commercial, no derivatives).
- **3D viewer implementation (open):** `@google/model-viewer` (drop-in, AR-ready) vs Three.js / React Three Fiber (custom shaders & lighting).
