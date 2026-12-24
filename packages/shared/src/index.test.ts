import { describe, expect, test } from 'bun:test';
import { estimateReadingMinutes, isRemoteMedia, mediaUrl, SITE_META } from './index';

describe('SITE_META', () => {
  test('exposes core archive metadata', () => {
    expect(SITE_META.title).toBe('Lore');
    expect(SITE_META.author).toBe('eterna2');
    expect(SITE_META.tagline.length).toBeGreaterThan(0);
    expect(SITE_META.description.length).toBeGreaterThan(0);
  });
});

describe('mediaUrl', () => {
  test('returns local /media/ path when baseUrl is empty', () => {
    expect(mediaUrl('novels/desires-fool/page-01.webp')).toBe('/media/novels/desires-fool/page-01.webp');
    expect(mediaUrl('/novels/desires-fool/page-01.webp', '   ')).toBe('/media/novels/desires-fool/page-01.webp');
  });

  test('rewrites relative keys against trimmed baseUrl without double slashes', () => {
    expect(mediaUrl('novels/desires-fool/page-01.webp', 'https://media.nogoo9.xyz')).toBe(
      'https://media.nogoo9.xyz/novels/desires-fool/page-01.webp',
    );
    expect(mediaUrl('///films/a-hug-poster.webp', ' https://media.nogoo9.xyz/// ')).toBe(
      'https://media.nogoo9.xyz/films/a-hug-poster.webp',
    );
    expect(mediaUrl('a.webp', `https://media.nogoo9.xyz${'/'.repeat(5000)}`)).toBe(
      'https://media.nogoo9.xyz/a.webp',
    );
  });

  test('preserves empty paths and absolute http(s) URLs', () => {
    expect(mediaUrl('', 'https://media.nogoo9.xyz')).toBe('');
    expect(mediaUrl('https://youtu.be/jIzMM6wXM20', 'https://media.nogoo9.xyz')).toBe('https://youtu.be/jIzMM6wXM20');
    expect(mediaUrl('http://example.com/a.webp', 'https://media.nogoo9.xyz')).toBe('http://example.com/a.webp');
  });
});

describe('isRemoteMedia', () => {
  test('detects whether PUBLIC_MEDIA_BASE_URL is configured', () => {
    expect(isRemoteMedia()).toBe(false);
    expect(isRemoteMedia('   ')).toBe(false);
    expect(isRemoteMedia('https://media.nogoo9.xyz')).toBe(true);
  });
});

describe('estimateReadingMinutes', () => {
  test('clamps short or empty passages to at least 1 minute', () => {
    expect(estimateReadingMinutes('')).toBe(1);
    expect(estimateReadingMinutes('   one two three  ')).toBe(1);
  });

  test('rounds word counts at 220 words per minute', () => {
    const words440 = Array.from({ length: 440 }, () => 'word').join(' ');
    const words660 = Array.from({ length: 660 }, () => 'word').join(' ');
    expect(estimateReadingMinutes(words440)).toBe(2);
    expect(estimateReadingMinutes(words660)).toBe(3);
  });
});
