# Checked-In Skill Hygiene Rules

Mandatory rules for Antigravity and Claude Code whenever creating, editing, or importing skills under `.agents/skills/` (kept safe for public check-in and `npx skills add`).

## 1. Never Put Private or Machine-Specific Values in `.agents/skills/`

- **Secrets & credentials:** Never include API keys, bearer tokens, private keys, emails, or account IDs. Pass secrets via environment variables only (`RUNPOD_API_KEY`, `GEMINI_API_KEY`, etc.).
- **Private runtime & pod state:** Store pod IDs, cloud/account types, billing snapshots, budget caps, and local machine archive paths in **gitignored** `.agents/local/*.local.json` (e.g., `runpod.local.json`, `paths.local.json`). Never commit `.agents/local/`.
- **Non-sensitive project config:** Store repo-specific constants (site watermark, repo slug, R2 bucket, Worker name, YouTube channel, character voice IDs such as `voice_<id>`, pronunciation locks, and video defaults) in **`.agents/config/project-production.json`** — reference it from skills instead of hardcoding values.
- **Local OS paths:** Never commit `C:\Users\`, `H:\My Drive`, `AppData\Local`, `/Users/`, or `/home/` paths. Use repo-relative paths (`sources/ai-art/`) or placeholders (`<path-to>`).

## 2. Keep Skills Platform-Agnostic & Self-Contained

- **Bundle reference assets:** If a skill requires a visual style anchor, workflow JSON, or HTML template, copy a compact asset directly into `<skill>/assets/` and reference it via `./assets/...` instead of pointing at external Drive or R2 links.
- **Cross-platform examples:** Use POSIX `sh` (`\`) in markdown code blocks rather than `` ```powershell `` fences (add a one-line PowerShell note only when needed).
- **Line endings:** Keep `.sh` scripts strictly LF (no CRLF).
- **Fonts & scripts:** Default subtitle/text font flags to cross-platform values (e.g., `serif`) and keep Python scripts runnable via `uv run` with stdlib-first (or PEP 723 inline dependencies).

## 3. Verify Before Committing

Run:

```sh
bun run scripts/check-skills.ts
```

This same check runs automatically in GitHub CI (`ci.yml`) and `bun run security`. Fix every reported violation before opening a PR.
