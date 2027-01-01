import { isRemoteMedia, mediaUrl } from '@lore/shared';

export const MEDIA_BASE_URL = import.meta.env.PUBLIC_MEDIA_BASE_URL ?? '';

export const resolveMedia = (key: string): string => mediaUrl(key, MEDIA_BASE_URL);

const LOCAL_MEDIA_ATTR_RE = /(src|srcset|poster|data-lightbox-src)="\/media\/([^"]+)"/g;

export function rewriteMediaUrls(html: string): string {
  if (!html || !isRemoteMedia(MEDIA_BASE_URL)) return html;
  return html.replace(
    LOCAL_MEDIA_ATTR_RE,
    (_, attr: string, key: string) => `${attr}="${resolveMedia(key)}"`,
  );
}
