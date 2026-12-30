# Anime Action Studio Plugin

Workspace plugin metadata and native subagents for the `anime-action-studio` modular skill suite:

- **Canonical skills (single source of truth in `.agents/skills/`):** `anime-action-studio`, `fight-ekonte-director`, `action-3d-previs`, `wan-vace-runpod`, `omni-action-video`, `sakuga-post-edl`.
- **Native subagents (`agents/`):** `fight-ekonte-artist`, `sakuga-choreographer`.
- **Pack into your global Antigravity plugin directory (`~/.gemini/config/plugins/anime-action-studio/`):**

```sh
bun run scripts/pack-anime-action-plugin.ts
```

Skills remain directly installable via `npx skills add nogoo9/lore --skill <name>` without duplicating files in Git.
