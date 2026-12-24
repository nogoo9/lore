import { describe, expect, test } from 'bun:test';
import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const rootDir = join(import.meta.dir, '..');
const filmsDir = join(rootDir, 'apps', 'web', 'src', 'content', 'films');
const distDir = join(rootDir, 'apps', 'web', 'dist');
const headersPath = join(rootDir, 'apps', 'web', 'public', '_headers');

function walkFiles(dir: string): string[] {
  const out: string[] = [];
  for (const entry of readdirSync(dir)) {
    const full = join(dir, entry);
    if (statSync(full).isDirectory()) out.push(...walkFiles(full));
    else out.push(full);
  }
  return out;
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
    expect(filmFiles.length).toBeGreaterThanOrEqual(7);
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
    expect(textFiles.filter((f) => f.endsWith('.html')).length).toBeGreaterThanOrEqual(29);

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
