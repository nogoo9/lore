export type MediaKind = 'novel' | 'fiction' | 'poem' | 'character' | 'lore' | 'film';

export interface SiteMeta {
  title: string;
  author: string;
  tagline: string;
  description: string;
}

export const SITE_META: SiteMeta = {
  title: 'Lore',
  author: 'eterna2',
  tagline: 'Dark Fantasy Graphic Novels, Fiction, Poems, Worldbuilding & Short Films',
  description:
    'A dark-fantasy archive by eterna2 — collecting graphic novels, illustrated novellas, poems, character studies, world lore, and animated shorts.',
};

const ABSOLUTE_URL_RE = /^https?:\/\//i;

/**
 * Resolve a relative media key (e.g. "novels/desires-fool/page-01.webp").
 *
 * - If `path` is already absolute (http/https), return as-is.
 * - If `baseUrl` (PUBLIC_MEDIA_BASE_URL) is set, serve from Cloudflare R2 / CDN:
 *     `${baseUrl}/${path}`
 * - Otherwise (offline / local mode), serve from `apps/web/public/media/`:
 *     `/media/${path}`
 */
export function mediaUrl(path: string, baseUrl = ''): string {
  if (!path || ABSOLUTE_URL_RE.test(path)) return path;
  let start = 0;
  while (start < path.length && path.charCodeAt(start) === 47) start++;
  const cleanPath = path.slice(start);
  const trimmedBase = baseUrl.trim();
  let end = trimmedBase.length;
  while (end > 0 && trimmedBase.charCodeAt(end - 1) === 47) end--;
  const cleanBase = trimmedBase.slice(0, end);
  return cleanBase ? `${cleanBase}/${cleanPath}` : `/media/${cleanPath}`;
}

export function isRemoteMedia(baseUrl = ''): boolean {
  return baseUrl.trim().length > 0;
}

export function estimateReadingMinutes(text: string): number {
  const words = text.trim().split(/\s+/).filter(Boolean).length;
  return Math.max(1, Math.round(words / 220));
}
