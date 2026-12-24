# Architecture Rules

- Keep the monorepo rooted at `lore/` with `apps/*` and `packages/*` matching both `package.json` workspaces and `.moon/workspace.yml`.
- Use **moon** tasks for builds, checks, and dev orchestration. Update `moon.yml` inputs/outputs whenever adding new source folders or generated files.
- Do not add a UI framework (React, Vue, Svelte) until a feature genuinely requires stateful client interactivity (for example, a custom Three.js/R3F scene or advanced gallery filter).
- Prefer Astro Content Collections (`apps/web/src/content.config.ts`) as the single source of truth for portfolio metadata.
- Keep `packages/shared` small and dependency-free. Only move types/helpers into it when reused across multiple apps or packages.
