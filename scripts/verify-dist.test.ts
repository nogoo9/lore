import { describe, expect, test } from 'bun:test';
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { GALLERY_ROOMS } from '../apps/web/src/data/gallery';

const rootDir = join(import.meta.dir, '..');
const contentDir = join(rootDir, 'apps', 'web', 'src', 'content');
const filmsDir = join(contentDir, 'films');
const distDir = join(rootDir, 'apps', 'web', 'dist');
const headersPath = join(rootDir, 'apps', 'web', 'public', '_headers');
const mediaManifestPath = join(rootDir, 'apps', 'web', 'public', 'media', 'media-manifest.json');

function walkFiles(dir: string): string[] {
  return readdirSync(dir, { recursive: true, withFileTypes: true })
    .filter((entry) => entry.isFile())
    .map((entry) => join(entry.parentPath, entry.name));
}

function readFrontmatter(filePath: string): string {
  const text = readFileSync(filePath, 'utf8');
  const match = /^---\r?\n([\s\S]*?)\r?\n---/.exec(text);
  return match?.[1] ?? '';
}

// Slug-only frontmatter helpers (kebab-case IDs and integer orders; no embedded quotes or commas).
function parseYamlString(fm: string, key: string): string | undefined {
  const match = new RegExp(`^${key}:\\s*["']?([^"'\\r\\n]+)["']?\\s*$`, 'm').exec(fm);
  return match?.[1];
}

function parseYamlList(fm: string, key: string): string[] {
  const inline = new RegExp(`^${key}:\\s*\\[(.*?)\\]`, 'ms').exec(fm);
  if (inline?.[1] !== undefined) {
    return inline[1]
      .split(',')
      .map((item) => item.trim().replace(/^["']|["']$/g, ''))
      .filter(Boolean);
  }
  const block = new RegExp(`^${key}:\\s*\\r?\\n((?:\\s*-\\s+.*\\r?\\n?)+)`, 'm').exec(fm);
  if (block?.[1]) {
    return block[1]
      .split(/\r?\n/)
      .map((line) => line.trim())
      .filter((line) => line.startsWith('-'))
      .map((line) => line.replace(/^-\s+/, '').trim().replace(/^["']|["']$/g, ''))
      .filter(Boolean);
  }
  return [];
}

function parseYamlGalleryLinks(fm: string): Array<{ label: string; href: string }> {
  const block = /^galleryLinks:\s*\r?\n((?:\s*-\s+.*\r?\n?)+)/m.exec(fm);
  if (!block?.[1]) return [];
  const links: Array<{ label: string; href: string }> = [];
  for (const line of block[1].split(/\r?\n/)) {
    const label = /label:\s*["']([^"']+)["']/.exec(line)?.[1];
    const href = /href:\s*["']([^"']+)["']/.exec(line)?.[1];
    if (label && href) links.push({ label, href });
  }
  return links;
}

describe('security headers config', () => {
  test('defines baseline hardening headers including CSP and HSTS', () => {
    expect(existsSync(headersPath)).toBe(true);
    const headers = readFileSync(headersPath, 'utf8');
    expect(headers).toContain('Strict-Transport-Security:');
    expect(headers).toContain('Content-Security-Policy:');
    expect(headers).toContain('X-Content-Type-Options: nosniff');
    expect(headers).toContain('X-Frame-Options: DENY');
    expect(headers).toContain('Referrer-Policy:');
    expect(headers).toContain('Permissions-Policy:');
    expect(headers).toContain("object-src 'none'");
    expect(headers).toContain("frame-ancestors 'none'");
  });
});

describe('film metadata integrity', () => {
  const filmFiles = readdirSync(filmsDir).filter((f) => f.endsWith('.md'));

  test('has YouTube ID and URL in sync for every film', () => {
    expect(filmFiles.length).toBeGreaterThanOrEqual(9);
    for (const file of filmFiles) {
      const content = readFileSync(join(filmsDir, file), 'utf8');
      const idMatch = /^youtubeId:\s*"([^"]+)"/m.exec(content);
      const urlMatch = /^youtubeUrl:\s*"([^"]+)"/m.exec(content);
      const aspectMatch = /^aspectRatio:\s*"([^"]+)"/m.exec(content);

      expect(idMatch, `${file} missing youtubeId`).not.toBeNull();
      expect(urlMatch, `${file} missing youtubeUrl`).not.toBeNull();
      expect(urlMatch?.[1]).toContain(idMatch?.[1] ?? '');

      if (aspectMatch) {
        expect(aspectMatch[1]).toMatch(/^\d+(?:\.\d+)?\s*[/:x×]\s*\d+(?:\.\d+)?$/i);
      }
    }
  });
});

describe('content integrity', () => {
  const collectionNames = ['novels', 'fiction', 'thelandria', 'thelandria-cast', 'l5r', 'woldian', 'dromia', 'poems', 'characters', 'lore', 'films', 'blog', 'scripts'] as const;
  const loaded = Object.fromEntries(
    collectionNames.map((name) => {
      const dir = join(contentDir, name);
      const entries = new Map<string, string>();
      for (const file of readdirSync(dir).filter((f) => /\.mdx?$/.test(f))) {
        entries.set(file.replace(/\.mdx?$/, ''), readFrontmatter(join(dir, file)));
      }
      return [name, entries];
    }),
  ) as Record<(typeof collectionNames)[number], Map<string, string>>;

  test('has unique order values within every collection', () => {
    for (const name of collectionNames) {
      const seen = new Map<number, string>();
      for (const [slug, fm] of loaded[name]) {
        const orderStr = parseYamlString(fm, 'order');
        if (orderStr === undefined) continue;
        const order = Number(orderStr);
        expect(seen.has(order), `${name}/${slug} duplicates order ${order} (${seen.get(order)})`).toBe(false);
        seen.set(order, slug);
      }
    }
  });

  test('keeps novel, character, and lore cross-links valid and symmetric', () => {
    for (const [nid, fm] of loaded.novels) {
      const compFiction = parseYamlString(fm, 'companionFictionSlug');
      if (compFiction) expect(loaded.fiction.has(compFiction), `novels/${nid} -> missing fiction/${compFiction}`).toBe(true);
      for (const cid of parseYamlList(fm, 'characterSlugs')) {
        expect(loaded.characters.has(cid), `novels/${nid} -> missing characters/${cid}`).toBe(true);
        expect(parseYamlList(loaded.characters.get(cid)!, 'appearances'), `characters/${cid}.appearances omits ${nid}`).toContain(nid);
      }
      for (const lid of parseYamlList(fm, 'loreSlugs')) {
        expect(loaded.lore.has(lid), `novels/${nid} -> missing lore/${lid}`).toBe(true);
        expect(parseYamlList(loaded.lore.get(lid)!, 'relatedNovels'), `lore/${lid}.relatedNovels omits ${nid}`).toContain(nid);
      }
    }

    for (const [cid, fm] of loaded.characters) {
      for (const nid of parseYamlList(fm, 'appearances')) {
        expect(loaded.novels.has(nid), `characters/${cid} -> missing novels/${nid}`).toBe(true);
        expect(parseYamlList(loaded.novels.get(nid)!, 'characterSlugs'), `novels/${nid}.characterSlugs omits ${cid}`).toContain(cid);
      }
      for (const lid of parseYamlList(fm, 'loreSlugs')) {
        expect(loaded.lore.has(lid), `characters/${cid} -> missing lore/${lid}`).toBe(true);
        expect(parseYamlList(loaded.lore.get(lid)!, 'relatedCharacters'), `lore/${lid}.relatedCharacters omits ${cid}`).toContain(cid);
      }
    }

    for (const [lid, fm] of loaded.lore) {
      for (const nid of parseYamlList(fm, 'relatedNovels')) {
        expect(loaded.novels.has(nid), `lore/${lid} -> missing novels/${nid}`).toBe(true);
        expect(parseYamlList(loaded.novels.get(nid)!, 'loreSlugs'), `novels/${nid}.loreSlugs omits ${lid}`).toContain(lid);
      }
      for (const cid of parseYamlList(fm, 'relatedCharacters')) {
        expect(loaded.characters.has(cid), `lore/${lid} -> missing characters/${cid}`).toBe(true);
        expect(parseYamlList(loaded.characters.get(cid)!, 'loreSlugs'), `characters/${cid}.loreSlugs omits ${lid}`).toContain(lid);
      }
    }

    const gallerySectionsByRoom = new Map(
      GALLERY_ROOMS.map((room) => [room.slug, new Set(room.sections.map((s) => s.id))]),
    );

    for (const [fid, fm] of loaded.films) {
      const cn = parseYamlString(fm, 'companionNovelSlug');
      const cf = parseYamlString(fm, 'companionFictionSlug');
      const cp = parseYamlString(fm, 'companionPoemId');
      const scriptHref = parseYamlString(fm, 'scriptHref');
      const blogHref = parseYamlString(fm, 'blogHref');
      if (cn) expect(loaded.novels.has(cn), `films/${fid} -> missing novels/${cn}`).toBe(true);
      if (cf) expect(loaded.fiction.has(cf), `films/${fid} -> missing fiction/${cf}`).toBe(true);
      if (cp) expect(loaded.poems.has(cp), `films/${fid} -> missing poems/${cp}`).toBe(true);
      if (scriptHref) {
        const sm = /^\/films\/([^/]+)\/script\/?$/.exec(scriptHref);
        expect(sm && loaded.scripts.has(sm[1]!), `films/${fid} -> invalid or missing scriptHref ${scriptHref}`).toBeTruthy();
      }
      if (blogHref) {
        const bm = /^\/blog\/([^/]+)\/?$/.exec(blogHref);
        expect(bm && loaded.blog.has(bm[1]!), `films/${fid} -> invalid or missing blogHref ${blogHref}`).toBeTruthy();
      }
      for (const link of parseYamlGalleryLinks(fm)) {
        const match = /^\/gallery\/([^/#]+)\/?(?:#([^/#]+))?$/.exec(link.href);
        expect(match, `films/${fid} invalid galleryLinks href: ${link.href}`).not.toBeNull();
        const roomSlug = match?.[1] ?? '';
        const sectionId = match?.[2];
        const sections = gallerySectionsByRoom.get(roomSlug);
        expect(sections, `films/${fid} -> missing gallery room ${roomSlug}`).toBeDefined();
        if (sectionId) {
          expect(sections?.has(sectionId), `films/${fid} -> missing gallery section ${roomSlug}#${sectionId}`).toBe(true);
        }
      }
    }

    for (const [fid, fm] of loaded.fiction) {
      const cn = parseYamlString(fm, 'companionNovelSlug');
      if (cn) expect(loaded.novels.has(cn), `fiction/${fid} -> missing novels/${cn}`).toBe(true);
    }

    for (const [pid, fm] of loaded.poems) {
      const cn = parseYamlString(fm, 'companionNovelSlug');
      if (cn) expect(loaded.novels.has(cn), `poems/${pid} -> missing novels/${cn}`).toBe(true);
    }

    for (const [cid, fm] of loaded['thelandria-cast']) {
      for (const ch of parseYamlList(fm, 'chapters')) {
        expect(loaded.thelandria.has(ch), `thelandria-cast/${cid} -> missing thelandria/${ch}`).toBe(true);
      }
    }

    for (const [lid, fm] of loaded.l5r) {
      const rp = parseYamlString(fm, 'relatedPoemSlug');
      if (rp) expect(loaded.poems.has(rp), `l5r/${lid} -> missing poems/${rp}`).toBe(true);
    }
  });

  test.skipIf(!existsSync(mediaManifestPath))('local media-manifest.json covers every referenced src/ key', () => {
    const manifest = JSON.parse(readFileSync(mediaManifestPath, 'utf8')) as { assets: Array<{ key: string }> };
    const manifestKeys = new Set(manifest.assets.map((a) => a.key));
    const srcFiles = walkFiles(join(rootDir, 'apps', 'web', 'src')).filter((f) => /\.(md|mdx|astro|ts)$/.test(f));
    const keyRe = /["']((?:novels|fiction|poems|characters|lore|films|gallery|blog|rpg)\/[^"'?#]+\.(?:webp|jpg|jpeg|png|mp4|webm|svg))(?:\?[^"']*)?["']/g;
    const srcText = srcFiles.map((f) => readFileSync(f, 'utf8')).join('\n');
    for (const match of srcText.matchAll(keyRe)) {
      const key = match[1]!;
      expect(manifestKeys.has(key), `media-manifest.json missing referenced key: ${key}`).toBe(true);
    }
  });
});

describe('production R2 bundle verification', () => {
  const distExists = existsSync(distDir);
  const requireDist = process.env.REQUIRE_DIST === '1';

  test('verifies .assetsignore, _headers, and zero local media or R2 video leaks', () => {
    if (!distExists) {
      if (requireDist) throw new Error('REQUIRE_DIST=1 but apps/web/dist does not exist');
      return;
    }

    expect(existsSync(join(distDir, '.assetsignore'))).toBe(true);
    expect(existsSync(join(distDir, '_headers'))).toBe(true);

    const assetsIgnore = readFileSync(join(distDir, '.assetsignore'), 'utf8');
    expect(assetsIgnore).toContain('media/');

    const textFiles = walkFiles(distDir).filter((f) => /\.(html|css|js)$/.test(f));
    expect(textFiles.filter((f) => f.endsWith('.html')).length).toBeGreaterThanOrEqual(120);

    const localMediaLeakRe = /="(?:\/)?media\/|data-lightbox-src="\/media\/|srcset="\/media\//;
    const urlAttrRe = /(?:src|href|data-lightbox-src)="([^"]+)"/g;

    const usesMediaHost = (html: string) => {
      for (const match of html.matchAll(urlAttrRe)) {
        try {
          if (new URL(match[1]).hostname === 'media.nogoo9.xyz') return true;
        } catch {
          // Relative URL
        }
      }
      return false;
    };

    const hasR2VideoUrl = (html: string) => {
      for (const match of html.matchAll(urlAttrRe)) {
        try {
          const parsed = new URL(match[1]);
          if (parsed.hostname === 'media.nogoo9.xyz' && /\.(mp4|webm)$/i.test(parsed.pathname)) {
            return true;
          }
        } catch {
          // Relative URL
        }
      }
      return false;
    };

    for (const file of textFiles) {
      const text = readFileSync(file, 'utf8');
      if (requireDist || usesMediaHost(text)) {
        expect(localMediaLeakRe.test(text), `Local /media/ leak in ${file}`).toBe(false);
      }
      expect(hasR2VideoUrl(text), `R2 video fallback leak in ${file}`).toBe(false);
    }

    const filmsHtml = readFileSync(join(distDir, 'films', 'index.html'), 'utf8');
    expect(filmsHtml).toContain('jIzMM6wXM20');
  });
});
