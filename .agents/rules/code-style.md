# Code Style & Verification Rules

- TypeScript strict mode is enabled across all workspaces.
- Keep components focused and small; avoid premature abstractions.
- Run `moon run :check` and `moon run :build` after structural or code changes.
- Keep all agent instructions aligned in `AGENTS.md` (with `CLAUDE.md` importing `@AGENTS.md`). Do not fork conflicting rules across tools.
