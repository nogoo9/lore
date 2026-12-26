/**
 * Cloudflare R2 upload helper using Wrangler CLI (no extra npm deps).
 *
 * Single file:
 *   R2_BUCKET=lore-media bun run upload:media -- ./study-01.webp artworks/study-01.webp [--dry-run]
 *
 * Sync prepared media folder (from scripts/prepare-media.py), skipping videos hosted on YouTube:
 *   R2_BUCKET=lore-media bun run upload:media -- --sync-dir apps/web/public/media [--include-videos] [--dry-run]
 */
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { basename, extname, join, relative } from 'node:path';

const MIME_TYPES: Record<string, string> = {
  '.avif': 'image/avif',
  '.webp': 'image/webp',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.gif': 'image/gif',
  '.svg': 'image/svg+xml',
  '.mp4': 'video/mp4',
  '.webm': 'video/webm',
  '.glb': 'model/gltf-binary',
  '.gltf': 'model/gltf+json',
  '.epub': 'application/epub+zip',
  '.json': 'application/json',
  '.hdr': 'application/octet-stream',
};

const args = process.argv.slice(2);
const dryRun = args.includes('--dry-run');
const includeVideos = args.includes('--include-videos');
const VIDEO_EXTS = new Set(['.mp4', '.webm']);
const bucketIdx = args.indexOf('--bucket');
const syncIdx = args.indexOf('--sync-dir');
const bucket =
  (bucketIdx !== -1 ? args[bucketIdx + 1] : undefined) ?? process.env.R2_BUCKET ?? '';
const syncDir = syncIdx !== -1 ? args[syncIdx + 1] : undefined;

if (!bucket) {
  console.error('Missing R2 bucket name. Set R2_BUCKET or pass --bucket <name>.');
  process.exit(1);
}

// Requires Bun / Node 20.12+ for Dirent.parentPath; intentionally skips symlinks.
function walkFiles(dir: string): string[] {
  return readdirSync(dir, { recursive: true, withFileTypes: true })
    .filter((entry) => entry.isFile())
    .map((entry) => join(entry.parentPath, entry.name));
}

async function uploadOne(localFile: string, r2Key: string): Promise<void> {
  const cleanKey = r2Key.replace(/^\/+/, '').replaceAll('\\', '/');
  const ext = extname(localFile).toLowerCase();
  const contentType = MIME_TYPES[ext] ?? 'application/octet-stream';
  const cmd = [
    'bunx',
    'wrangler',
    'r2',
    'object',
    'put',
    `${bucket}/${cleanKey}`,
    '--file',
    localFile,
    '--content-type',
    contentType,
    '--cache-control',
    'public, max-age=86400',
    '--remote',
  ];

  // Browsers ignore the HTML `download` attribute across origins (lore.nogoo9.xyz -> media.nogoo9.xyz).
  if (ext === '.epub' || (cleanKey.startsWith('gallery/wallpapers/') && ext === '.jpg')) {
    cmd.push('--content-disposition', `attachment; filename="${basename(cleanKey)}"`);
  }

  if (dryRun) {
    console.log(`[dry-run] ${cmd.join(' ')}`);
    return;
  }

  const proc = Bun.spawn(cmd, { stdout: 'inherit', stderr: 'inherit' });
  const exitCode = await proc.exited;
  if (exitCode !== 0) process.exit(exitCode);
}

if (syncDir) {
  if (!existsSync(syncDir)) {
    console.error(`Directory not found: ${syncDir}`);
    process.exit(1);
  }
  const manifestPath = join(syncDir, 'media-manifest.json');
  const allFiles: Array<{ local: string; key: string }> = existsSync(manifestPath)
    ? (JSON.parse(readFileSync(manifestPath, 'utf-8')).assets as Array<{ key: string }>).map(
        (a) => ({ local: join(syncDir, a.key), key: a.key }),
      )
    : walkFiles(syncDir)
        .filter((f) => !f.endsWith('media-manifest.json'))
        .map((f) => ({ local: f, key: relative(syncDir, f) }));

  const files = includeVideos
    ? allFiles
    : allFiles.filter((f) => !VIDEO_EXTS.has(extname(f.key).toLowerCase()));
  const skippedVideos = allFiles.length - files.length;

  for (const f of files) {
    await uploadOne(f.local, f.key);
  }
  const skipNote = skippedVideos > 0 ? ` (skipped ${skippedVideos} video(s) — hosted on YouTube)` : '';
  console.log(`${dryRun ? '[dry-run] ' : ''}Synced ${files.length} objects to r2://${bucket}/${skipNote}`);
  process.exit(0);
}

const positional = args.filter((arg, i) => {
  if (arg === '--dry-run' || arg === '--include-videos' || arg === '--bucket' || arg === '--sync-dir') return false;
  if (bucketIdx !== -1 && i === bucketIdx + 1) return false;
  if (syncIdx !== -1 && i === syncIdx + 1) return false;
  return true;
});

const [localFile, r2Key] = positional;

if (!localFile || !r2Key) {
  console.error(
    'Usage:\n' +
      '  bun run upload:media -- <local-file> <r2-key> [--bucket <name>] [--dry-run]\n' +
      '  bun run upload:media -- --sync-dir apps/web/public/media [--bucket <name>] [--dry-run]',
  );
  process.exit(1);
}

if (!existsSync(localFile)) {
  console.error(`File not found: ${localFile}`);
  process.exit(1);
}

await uploadOne(localFile, r2Key);
console.log(`${dryRun ? '[dry-run] ' : ''}Uploaded! Key: "${r2Key.replace(/^\/+/, '')}"`);
