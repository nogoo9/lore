export const toRoman = (num: number): string => {
  const pairs: Array<[number, string]> = [
    [100, 'C'],
    [90, 'XC'],
    [50, 'L'],
    [40, 'XL'],
    [10, 'X'],
    [9, 'IX'],
    [5, 'V'],
    [4, 'IV'],
    [1, 'I'],
  ];
  let n = num;
  let out = '';
  for (const [val, sym] of pairs) {
    while (n >= val) {
      out += sym;
      n -= val;
    }
  }
  return out;
};

export const parseStanzas = (body: string): string[][] =>
  body
    .trim()
    .split(/\r?\n\s*\r?\n/)
    .map((block) =>
      block
        .split(/\r?\n/)
        .map((line) => line.trim())
        .filter(Boolean),
    )
    .filter((lines) => lines.length > 0);

export const hasCjk = (text: string): boolean => /[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]/.test(text);

export type PoemThemeKey =
  | 'heartbreak-longing'
  | 'love-devotion'
  | 'death-grief'
  | 'myth-fantasy'
  | 'nature-seasons'
  | 'reflection-hope'
  | 'light-playful';

export interface PoemTheme {
  readonly key: PoemThemeKey;
  readonly label: string;
  readonly summary: string;
  readonly coverPoemId?: string;
  readonly coverPosition?: string;
}

export const POEM_THEMES: readonly PoemTheme[] = [
  {
    key: 'heartbreak-longing',
    label: 'Heartbreak & Longing',
    summary: 'Missing someone who left, and waiting past the hour they promised.',
    coverPoemId: 'forgotten',
    coverPosition: 'center 45%',
  },
  {
    key: 'love-devotion',
    label: 'Love & Devotion',
    summary: 'Vows kept across distance and stubborn affection that outlasts bad seasons.',
    coverPoemId: 'valentine-winter-song',
    coverPosition: 'center 35%',
  },
  {
    key: 'death-grief',
    label: 'Death & Grief',
    summary: 'Epitaphs and graveside verse written in the wake of loss.',
    coverPoemId: 'last-prayers',
    coverPosition: 'center 50%',
  },
  {
    key: 'myth-fantasy',
    label: 'Myth & Fantasy',
    summary: 'Ruined citadels and faerie bargains shared with the graphic novels.',
    coverPoemId: 'desires-fool-refrain',
    coverPosition: 'center 25%',
  },
  {
    key: 'nature-seasons',
    label: 'Nature & Seasons',
    summary: 'Rain on midnight stone and turning seasons from monsoon heat to winter snow.',
    coverPoemId: 'summer-song',
    coverPosition: 'center 55%',
  },
  {
    key: 'reflection-hope',
    label: 'Reflection & Hope',
    summary: 'Taking stock after hard years and deciding what comes next.',
    coverPoemId: 'as-you-sow',
    coverPosition: 'center 25%',
  },
  {
    key: 'light-playful',
    label: 'Light & Playful',
    summary: 'Dry jokes and stray everyday moments, written light.',
    coverPoemId: 'puppy-love',
    coverPosition: 'center 60%',
  },
];

export const POEM_STYLES = [
  { key: 'lyric', label: 'Lyric' },
  { key: 'narrative', label: 'Narrative' },
  { key: 'sonnet', label: 'Sonnet' },
  { key: 'acrostic', label: 'Acrostic' },
  { key: 'tanka', label: 'Tanka' },
  { key: 'bilingual', label: 'Bilingual' },
  { key: 'refrain', label: 'Refrain' },
] as const;

export const poemThemeLabel = (key: string): string =>
  POEM_THEMES.find((t) => t.key === key)?.label ?? key;

export const poemStyleLabel = (key: string): string =>
  POEM_STYLES.find((s) => s.key === key)?.label ?? key;

export const poemEra = (year: number): { key: string; label: string } => {
  if (year >= 2020) return { key: String(year), label: `${year} Editions` };
  if (year >= 2008) return { key: '2008-2010', label: '2008–2010' };
  if (year === 2007) return { key: '2007', label: '2007' };
  if (year >= 2005) return { key: '2005-2006', label: '2005–2006' };
  if (year <= 1999) return { key: '1996-1999', label: '1996–1999' };
  return { key: String(year), label: String(year) };
};

export const formatPoemYear = (year: number, originYear?: number): string =>
  originYear && originYear !== year ? `${originYear} / ${year}` : String(year);
