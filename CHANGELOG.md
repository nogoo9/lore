# Changelog

All notable changes to **Lore** are documented here. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.2.0] — 2026-12-24

### Added
- Automated Cloudflare Workers Builds deployment on `nogoo9/lore` (`main` → `lore.nogoo9.xyz`, PR previews via `"previews": {}` in `apps/web/wrangler.jsonc`).
- Local and CI security scanning suite (`bun run security`: `bun audit`, `osv-scanner`, SHA-256 verified MIT `gitleaks` CLI) plus monthly grouped Dependabot updates and `CodeQL` (`javascript-typescript`, `python`, `actions`).
- `bun test` unit and production-bundle verification suite (`packages/shared/src/index.test.ts`, `scripts/verify-dist.test.ts`).
- `Content-Security-Policy` and `Cross-Origin-Resource-Policy: same-site` headers in `apps/web/public/_headers`.
- Stricter TypeScript compiler flags (`noUnusedLocals`, `noUnusedParameters`, `noFallthroughCasesInSwitch`) in `tsconfig.base.json`.
- Short Films screening room redesign (#10): sticky full-bleed mobile player, desktop wide Theater mode (`T`), full-viewport Maximize mode (`F`) for all aspect ratios, optional `aspectRatio` film metadata, and scrollable series chips above the playlist.

### Changed
- Upgraded Astro from `5.18.2` to `7.5.3` (#8), migrated Zod schema imports to `astro/zod` (`z.url()`), cleared all 27 dependency advisories, and made `bun audit` + `osv-scanner` strictly blocking in CI.
- Reorganized the mobile graphic novel reader toolbar (#9) into a compact single-row bar (`191px → 47px`) with bottom thumb-zone page selector, dynamic `100dvh` height fitting, zero horizontal overflow, and equal-height desktop 2-page spreads.
- Updated `README.md`, `CONTRIBUTING.md`, and `SECURITY.md` to reflect Astro 7, live private vulnerability reporting, `bun test`, and HTTP hardening headers.

## [0.1.0] — 2026-12-24

### Added
- Static Astro 7 portfolio monorepo (`@lore/web`, `@lore/shared`) pinned with `proto`, `moon`, and `bun`.
- Six Zod-validated content collections: **Graphic Novels** (5), **Fiction** (2), **Poems** (5), **Characters** (8), **World Lore** (6), and **Short Films** (7).
- Comic reader with Paged/Scroll modes, auto 2-page spread on wide screens, gallery thumbnails, fade transitions, fullscreen mode, and fit-to-width `<dialog>` zoom lightbox.
- Prose reading room with Dark/Parchment toggle, full-width faint cover backdrop, centered reading column, inline story plates, and spoiler-safe `<details>` alternate ending for *Dream – Not Alone*.
- Three EPUB 3 bundles (*Desire’s Fool*, *I Am Not Alone*, *Bittersweet*) validated with W3C EPUBCheck v5.4.0 (EPUB 3.4, 0 errors/warnings).
- Cloudflare R2 media bucket (`lore-media`) with custom domain `media.nogoo9.xyz` (TLS 1.2+, read-only CORS) syncing 144 non-video assets (`183.74 MB`) via `scripts/upload-media.ts` with `Content-Disposition: attachment` on EPUBs.
- All 7 short films published publicly on YouTube ([TechnicallyArt](https://www.youtube.com/channel/UCqRfWyUUi3erIbMPmhg7_0g)), tagged as AI-generated, and integrated via lazy `youtube-nocookie.com` embeds with `youtubeId` and `youtubeUrl` materialized at build time.
- Cloudflare Workers Static Assets deployment config (`apps/web/wrangler.jsonc`, `apps/web/public/.assetsignore`) targeting `lore.nogoo9.xyz`.
- Split licensing (`LICENSE` MIT for code, `LICENSE-CONTENT` CC BY-NC-ND 4.0 for creative works, `LICENSING.md` credit & commercial licensing guide).
- OpenSSF community and supply-chain setup: `README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `.editorconfig`, `.gitattributes`, Dependabot, PR/issue templates, and SHA-pinned GitHub Actions (`ci.yml`, `scorecard.yml`).
