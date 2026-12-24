# Changelog

All notable changes to **Lore** are documented here. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.1.0] — 2026-12-24

### Added
- Static Astro 5 portfolio monorepo (`@lore/web`, `@lore/shared`) pinned with `proto`, `moon`, and `bun`.
- Six Zod-validated content collections: **Graphic Novels** (5), **Fiction** (2), **Poems** (5), **Characters** (8), **World Lore** (6), and **Short Films** (7).
- Comic reader with Paged/Scroll modes, auto 2-page spread on wide screens, gallery thumbnails, fade transitions, fullscreen mode, and fit-to-width `<dialog>` zoom lightbox.
- Prose reading room with Dark/Parchment toggle, full-width faint cover backdrop, centered reading column, inline story plates, and spoiler-safe `<details>` alternate ending for *Dream – Not Alone*.
- Three EPUB 3 bundles (*Desire’s Fool*, *I Am Not Alone*, *Bittersweet*) validated with W3C EPUBCheck v5.4.0 (EPUB 3.4, 0 errors/warnings).
- Cloudflare R2 media bucket (`lore-media`) with custom domain `media.nogoo9.xyz` (TLS 1.2+, read-only CORS) syncing 144 non-video assets (`183.74 MB`) via `scripts/upload-media.ts` with `Content-Disposition: attachment` on EPUBs.
- All 7 short films published publicly on YouTube ([TechnicallyArt](https://www.youtube.com/channel/UCqRfWyUUi3erIbMPmhg7_0g)), tagged as AI-generated, and integrated via lazy `youtube-nocookie.com` embeds with `youtubeId` and `youtubeUrl` materialized at build time.
- Cloudflare Workers Static Assets deployment config (`apps/web/wrangler.jsonc`, `apps/web/public/.assetsignore`) targeting `lore.nogoo9.xyz`.
- Split licensing (`LICENSE` MIT for code, `LICENSE-CONTENT` CC BY-NC-ND 4.0 for creative works, `LICENSING.md` credit & commercial licensing guide).
- OpenSSF community and supply-chain setup: `README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `.editorconfig`, `.gitattributes`, Dependabot, PR/issue templates, and SHA-pinned GitHub Actions (`ci.yml`, `scorecard.yml`).
