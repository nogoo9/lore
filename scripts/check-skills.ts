/**
 * Checks all committed skills under .agents/skills/ for secrets, private IDs,
 * local OS paths, PowerShell-only markdown fences, and CRLF shell scripts.
 *
 * Also verifies that .agents/local/ stays ignored by Git when running inside a git repo.
 *
 * Usage:
 *   bun run scripts/check-skills.ts
 */
import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs';
import { extname, join, relative, resolve } from 'node:path';

const ROOT = resolve(import.meta.dir, '..');
const SKILLS_DIR = join(ROOT, '.agents', 'skills');

const BINARY_EXTS = new Set([
  '.png', '.jpg', '.jpeg', '.webp', '.gif', '.svg', '.mp4', '.webm',
  '.wav', '.mp3', '.woff', '.woff2', '.ttf', '.otf', '.pyc', '.ico', '.pdf',
]);

interface Finding {
  file: string;
  line: number;
  rule: string;
  sample: string;
}

const LINE_RULES: Array<{ rule: string; re: RegExp }> = [
  { rule: 'runpod-api-key', re: /\brpa_[A-Za-z0-9]{6,}/ },
  { rule: 'google-api-key', re: /\bAIza[A-Za-z0-9_-]{12,}/ },
  { rule: 'github-token', re: /\bgh[pousr]_[A-Za-z0-9]{12,}/ },
  { rule: 'sk-api-key', re: /(?<![A-Za-z0-9-])sk-[A-Za-z0-9_-]{16,}/ },
  { rule: 'bearer-token', re: /Bearer\s+(?!<)[A-Za-z0-9._-]{16,}/ },
  { rule: 'private-key', re: /BEGIN [A-Z ]*PRIVATE KEY/ },
  { rule: 'email-address', re: /[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/ },
  { rule: 'custom-voice-id', re: /\bvoice_[a-z0-9]{8,}\b/ },
  { rule: 'windows-user-path', re: /[A-Za-z]:\\Users\\/i },
  { rule: 'windows-drive-path', re: /\b[A-Za-z]:\\My Drive\b/i },
  { rule: 'windows-appdata-path', re: /AppData\\Local/i },
  { rule: 'unix-home-path', re: /(?<![A-Za-z0-9_])(?:\/Users|\/home)\/[A-Za-z0-9._-]+/ },
  { rule: 'powershell-fence', re: /^```powershell\b/i },
];

function walkFiles(dir: string, out: string[] = []): string[] {
  if (!existsSync(dir)) return out;
  for (const name of readdirSync(dir)) {
    if (name === '__pycache__' || name === 'node_modules') continue;
    const full = join(dir, name);
    const st = statSync(full);
    if (st.isDirectory()) walkFiles(full, out);
    else if (st.isFile()) out.push(full);
  }
  return out;
}

// Dynamically protect any pod IDs stored in gitignored .agents/local/runpod.local.json
// without hardcoding private IDs in this committed script.
const privateIds: string[] = [];
const runpodLocal = join(ROOT, '.agents', 'local', 'runpod.local.json');
if (existsSync(runpodLocal)) {
  try {
    const data = JSON.parse(readFileSync(runpodLocal, 'utf8'));
    const pods = [...(data.active_pods ?? []), ...(data.history ?? [])];
    for (const p of pods) {
      if (typeof p?.pod_id === 'string' && p.pod_id.length >= 6) {
        privateIds.push(p.pod_id);
      }
    }
  } catch {
    // Ignore malformed local file during check
  }
}

const findings: Finding[] = [];
const files = walkFiles(SKILLS_DIR);

for (const file of files) {
  const rel = relative(ROOT, file).replace(/\\/g, '/');
  const ext = extname(file).toLowerCase();
  if (BINARY_EXTS.has(ext)) continue;

  const rawBuf = readFileSync(file);
  if (ext === '.sh' && rawBuf.includes(0x0d)) {
    findings.push({ file: rel, line: 1, rule: 'crlf-in-sh', sample: 'Shell script contains CRLF (\\r\\n); convert to LF.' });
  }

  const lines = rawBuf.toString('utf8').split(/\r?\n/);
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i]!;
    for (const { rule, re } of LINE_RULES) {
      if (re.test(line)) {
        findings.push({
          file: rel,
          line: i + 1,
          rule,
          sample: line.trim().slice(0, 120),
        });
      }
    }
    for (const pid of privateIds) {
      if (line.includes(pid)) {
        findings.push({
          file: rel,
          line: i + 1,
          rule: 'private-pod-id',
          sample: `[matched private pod_id from .agents/local/runpod.local.json]`,
        });
      }
    }
  }
}

// Verify .agents/local/ is ignored by git (when inside a git worktree).
let gitIgnoreOk = true;
if (existsSync(join(ROOT, '.git')) && Bun.which('git')) {
  const proc = Bun.spawnSync(['git', '-C', ROOT, 'check-ignore', '-q', '.agents/local/runpod.local.json']);
  if (proc.exitCode !== 0) {
    gitIgnoreOk = false;
    findings.push({
      file: '.gitignore',
      line: 1,
      rule: 'local-state-not-ignored',
      sample: '.agents/local/ must be listed in .gitignore',
    });
  }
}

if (findings.length > 0) {
  console.error(`\n[FAIL] Skill hygiene check found ${findings.length} issue(s):\n`);
  for (const f of findings) {
    console.error(`  ${f.file}:${f.line} [${f.rule}] ${f.sample}`);
  }
  console.error('\nSee .agents/rules/skills-hygiene.md for required fixes.');
  process.exit(1);
}

console.log(
  `[PASS] Skill hygiene check passed (${files.length} files scanned, ${privateIds.length} local pod ID(s) guarded, gitignore=${gitIgnoreOk ? 'ok' : 'skipped'}).`,
);
