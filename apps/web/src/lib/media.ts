import { mediaUrl } from '@lore/shared';

export const MEDIA_BASE_URL = import.meta.env.PUBLIC_MEDIA_BASE_URL ?? '';

export const resolveMedia = (key: string): string => mediaUrl(key, MEDIA_BASE_URL);
