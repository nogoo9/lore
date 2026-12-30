/**
 * Bundles the canonical anime-action-studio skills (.agents/skills/) together
 * with the Antigravity plugin metadata, rules, and native subagents
 * (.agents/plugins/anime-action-studio/) into a single installable plugin dir.
 *
 * Avoids duplicating skill folders inside Git while producing a self-contained
 * global (or custom-target) Antigravity plugin bundle.
 *
 * Usage:
 *   bun run scripts/pack-anime-action-plugin.ts
 *   bun run scripts/pack-anime-action-plugin.ts --out /path/to/plugin-dir
 */
import { cpSync, existsSync, mkdirSync, rmSync } from 'node:fs';
import { homedir } from 'node:os';
import { join, resolve } from 'node:path';

const ROOT = resolve(import.meta.dir, '..');
const PLUGIN_SRC = join(ROOT, '.agents', 'plugins', 'anime-action-studio');
const SKILLS_SRC = join(ROOT, '.agents', 'skills');

const SUITE_SKILLS = [
  'anime-action-studio',
  'fight-ekonte-director',
  'action-3d-previs',
  'wan-vace-runpod',
  'omni-action-video',
  'sakuga-post-edl',
];

const outFlagIdx = process.argv.indexOf('--out');
const TARGET =
  outFlagIdx >= 0 && process.argv[outFlagIdx + 1]
    ? resolve(process.argv[outFlagIdx + 1]!)
    : join(homedir(), '.gemini', 'config', 'plugins', 'anime-action-studio');

if (!existsSync(PLUGIN_SRC)) {
  console.error(`[FAIL] Plugin source not found: ${PLUGIN_SRC}`);
  process.exit(1);
}

for (const skill of SUITE_SKILLS) {
  const sdir = join(SKILLS_SRC, skill);
  if (!existsSync(join(sdir, 'SKILL.md'))) {
    console.error(`[FAIL] Missing skill or SKILL.md: ${sdir}`);
    process.exit(1);
  }
}

if (existsSync(TARGET)) {
  rmSync(TARGET, { recursive: true, force: true });
}
mkdirSync(join(TARGET, 'skills'), { recursive: true });

// Copy plugin manifest, README, rules, and native subagents
cpSync(PLUGIN_SRC, TARGET, { recursive: true });

// Copy all 6 canonical skills without duplicating them in Git
for (const skill of SUITE_SKILLS) {
  cpSync(join(SKILLS_SRC, skill), join(TARGET, 'skills', skill), {
    recursive: true,
    filter: (src) => !src.includes('__pycache__'),
  });
}

console.log(`[PASS] Packed anime-action-studio (${SUITE_SKILLS.length} skills + agents/rules) -> ${TARGET}`);
