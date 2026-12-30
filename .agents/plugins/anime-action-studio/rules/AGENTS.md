# Anime Action Studio Rules

- Always route each stage to its focused skill (`fight-ekonte-director`, `action-3d-previs`, `wan-vace-runpod`, `omni-action-video`, `sakuga-post-edl`) via `anime-action-studio`.
- Require explicit pre-spend confirmation before booting any paid RunPod GPU, calling paid image-CLI fallbacks (try built-in `$0` image gen first), or rendering any Omni video above `360p`.
- Never print, log, write, or commit API keys (`RUNPOD_API_KEY`, `GEMINI_API_KEY`) or private runtime files under `.agents/local/`.
- Always pass `bun run scripts/check-skills.ts` before committing skill changes.
- Never overwrite prior versions (`v1`, `v2`, `v3`, `v4`); always inspect generated control clips, keyframes, previs sheets, and final renders before reporting.
