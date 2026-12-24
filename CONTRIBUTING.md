# Contributing to Lore

Thanks for your interest in improving **Lore**! Contributions to the **website code, accessibility, performance, documentation, and typo fixes** are welcome.

By participating in this repository, you agree to abide by the [Code of Conduct](CODE_OF_CONDUCT.md).

## Licensing of Contributions

**Lore** uses a split license (see [LICENSING.md](LICENSING.md)):

- **Code contributions** (templates, scripts, styles, tooling, docs outside `apps/web/src/content/`) are accepted under the **[MIT License](LICENSE)**.
- **Original creative works** (artwork, stories, poems, character designs, world lore, films, EPUBs) belong to **eterna2** under **[CC BY-NC-ND 4.0](LICENSE-CONTENT)**. Do not open PRs submitting third-party copyrighted art, text, or audio.

## Reporting Bugs, Broken Links & Suggestions

- Use the **Bug Report** or **Feature Request** issue templates in `.github/ISSUE_TEMPLATE/`.
- **Do not open public issues for security vulnerabilities.** Follow [SECURITY.md](SECURITY.md) for private reporting.

## Local Development Setup

Toolchain versions are pinned in `.prototools` (`bun = 1.4.5`, `moon = 2.6.10`):

```bash
proto install          # Optional if bun & moon are already installed
bun install            # Use bun only — do not use npm or yarn
moon run web:dev       # Start local Astro dev server
```

Heavy local assets (`sources/`, `apps/web/public/media/`, `*.epub`) are gitignored and **must never be committed**.

## Pull Request Workflow

1. Create a short, focused branch from `main`.
2. Keep changes minimal—reuse existing Astro components, CSS tokens, and `@lore/shared` helpers; avoid adding new frameworks or unnecessary dependencies.
3. Follow the repository conventions:
   - Strict TypeScript across all workspaces.
   - Pure static Astro 7 output (`output: 'static'`).
   - Run `bun` (never `npm` or `yarn`) so `bun.lock` stays canonical.
   - Keep formatting consistent with [`.editorconfig`](.editorconfig).
   - If you update `.github/workflows/*.yml`, pin third-party actions to full commit SHAs (not mutable tags).
4. If you touch content schemas (`apps/web/src/content.config.ts`) or `apps/web/src/content/`:
   - Validate all frontmatter strictly against Zod.
   - Keep film `youtubeId` + `youtubeUrl` fields in sync.
   - Validate rebuilt EPUB 3 files with W3C EPUBCheck (`epubcheck <file.epub>`) with zero errors/warnings before syncing to R2.
5. Add or update automated tests (`*.test.ts`) when changing shared helpers, content schemas, security headers, or build verification, then run required checks locally before opening a PR:

```bash
moon run :check
moon run :build
bun test               # Runs shared unit tests and R2/header integrity checks
bun run security       # Runs bun audit, osv-scanner, and gitleaks when installed
```

For R2-affecting changes, also test production URL rewriting:

```bash
PUBLIC_MEDIA_BASE_URL=https://media.nogoo9.xyz moon run :build --force
```

6. Fill out the PR checklist completely. We recommend signing commits off with the Developer Certificate of Origin (`git commit -s`).

## Review Expectations

All PRs targeting `main` must pass CI (`check`, `build`, `bun test`, R2-mode leak check, `gitleaks`, and Dependency Review on GitHub) before merge. Security vulnerabilities are handled privately per [SECURITY.md](SECURITY.md).
