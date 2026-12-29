/**
 * Local security & dependency scan runner (matches GitHub CI checks).
 *
 * Usage:
 *   bun run security               # Fail if any installed scanner finds issues
 *   bun run security --report-only # Print all findings and exit 0 (triage mode)
 */
const reportOnly = process.argv.includes('--report-only');

interface CheckResult {
  name: string;
  status: 'passed' | 'failed' | 'skipped';
  detail?: string;
}

const results: CheckResult[] = [];

function hasBinary(name: string): boolean {
  return Bun.which(name) !== null;
}

async function runCheck(name: string, cmd: string[], missingHint?: string): Promise<void> {
  if (!hasBinary(cmd[0]!)) {
    console.log(`\n[SKIP] ${name} — "${cmd[0]}" not found on PATH.${missingHint ? ` Install: ${missingHint}` : ''}`);
    results.push({ name, status: 'skipped', detail: missingHint });
    return;
  }

  console.log(`\n=== ${name} ===`);
  console.log(`$ ${cmd.join(' ')}`);
  const proc = Bun.spawn(cmd, { stdout: 'inherit', stderr: 'inherit' });
  const exitCode = await proc.exited;
  if (exitCode === 0) {
    results.push({ name, status: 'passed' });
  } else {
    results.push({ name, status: 'failed', detail: `exit ${exitCode}` });
  }
}

await runCheck('Skill hygiene scan (check-skills)', ['bun', 'run', 'scripts/check-skills.ts']);
await runCheck('Dependency audit (bun audit)', ['bun', 'audit']);
await runCheck(
  'OSV vulnerability scan (osv-scanner)',
  ['osv-scanner', 'scan', 'source', '--recursive', '.'],
  'scoop install osv-scanner  |  brew install osv-scanner',
);
await runCheck(
  'Secret scan (gitleaks)',
  ['gitleaks', 'git', '--no-banner', '--redact'],
  'scoop install gitleaks  |  brew install gitleaks',
);

console.log('\n=== Security scan summary ===');
for (const r of results) {
  const tag = r.status === 'passed' ? 'PASS' : r.status === 'failed' ? 'FAIL' : 'SKIP';
  console.log(`- [${tag}] ${r.name}${r.detail ? ` (${r.detail})` : ''}`);
}

const failed = results.some((r) => r.status === 'failed');
if (failed && !reportOnly) {
  process.exit(1);
}
