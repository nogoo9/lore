import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { glob } from 'astro/loaders';
import { THELANDRIA_ARC_IDS } from './lib/thelandria';

const pageSchema = z.object({
  src: z.string(),
  thumb: z.string().optional(),
  label: z.string(),
  caption: z.string().optional(),
});

const conceptArtVariantSchema = z.object({
  src: z.string(),
  label: z.string(),
  caption: z.string().optional(),
  aspect: z.string().optional(),
});

const conceptArtSchema = pageSchema.extend({
  kind: z.enum(['turnaround', 'artwork', 'wallpaper', 'original']).optional(),
  group: z.string().optional(),
  aspect: z.string().optional(),
  objectPosition: z.string().optional(),
  fit: z.enum(['cover', 'contain']).optional(),
  variants: z.array(conceptArtVariantSchema).optional(),
  variantLayout: z.enum(['compare', 'series']).optional(),
  storyHref: z.string().optional(),
});

const characterProductionSchema = z.object({
  ttsModel: z.string().optional(),
  primaryVoice: z.string().optional(),
  primaryVoiceNote: z.string().optional(),
  videoModel: z.string().optional(),
  altVoices: z
    .array(
      z.object({
        id: z.string(),
        label: z.string().optional(),
        note: z.string(),
      }),
    )
    .default([]),
  pronunciations: z
    .array(
      z.object({
        term: z.string(),
        spelling: z.string(),
        note: z.string().optional(),
      }),
    )
    .default([]),
  notes: z.array(z.string()).default([]),
});

const novels = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/novels' }),
  schema: z.object({
    title: z.string(),
    subtitle: z.string(),
    status: z.enum(['Complete', 'Preview', 'In Progress']).default('Complete'),
    year: z.number().int(),
    releaseDate: z.string().optional(),
    originYear: z.number().int().optional(),
    summary: z.string(),
    cover: z.string(),
    coverThumb: z.string().optional(),
    companionFictionSlug: z.string().optional(),
    characterSlugs: z.array(z.string()).default([]),
    loreSlugs: z.array(z.string()).default([]),
    tags: z.array(z.string()).default([]),
    featured: z.boolean().default(false),
    order: z.number().int().default(0),
    pages: z.array(pageSchema),
    bonusArt: z.array(pageSchema).default([]),
  }),
});

const fiction = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/fiction' }),
  schema: z.object({
    title: z.string(),
    subtitle: z.string(),
    kind: z.enum(['Novella', 'Short Story', 'Vignette', 'Flash Fiction']).default('Short Story'),
    year: z.number().int(),
    releaseDate: z.string().optional(),
    originYear: z.number().int().optional(),
    summary: z.string(),
    cover: z.string(),
    coverThumb: z.string().optional(),
    coverPosition: z.string().default('center 28%'),
    coverAspect: z.string().default('4 / 3'),
    companionNovelSlug: z.string().optional(),
    characterSlugs: z.array(z.string()).default([]),
    loreSlugs: z.array(z.string()).default([]),
    featured: z.boolean().default(false),
    order: z.number().int().default(0),
    note: z.string().optional(),
    bonusEnding: z
      .object({
        label: z.string(),
        image: z.string(),
        alt: z.string(),
        caption: z.string().optional(),
      })
      .optional(),
  }),
});

const poems = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/poems' }),
  schema: z.object({
    title: z.string(),
    sourceWork: z.string(),
    year: z.number().int(),
    releaseDate: z.string().optional(),
    originYear: z.number().int().optional(),
    epigraph: z.string().optional(),
    artwork: z.string().optional(),
    artworkThumb: z.string().optional(),
    artworkAlt: z.string().default(''),
    companionNovelSlug: z.string().optional(),
    variantSlugs: z.array(z.string()).default([]),
    embedFilm: z.boolean().default(false),
    stanzasLayout: z.enum(['toggle', 'interleaved']).default('toggle'),
    stills: z.array(pageSchema).default([]),
    audioTracks: z
      .array(
        z.object({
          lang: z.string(),
          label: z.string(),
          src: z.string(),
          duration: z.string().optional(),
          caption: z.string().optional(),
        }),
      )
      .default([]),
    translations: z
      .array(
        z.object({
          lang: z.string(),
          label: z.string(),
          title: z.string(),
          lines: z.array(z.string()),
          sig: z.string().optional(),
        }),
      )
      .default([]),
    form: z.enum(['poem', 'haiku']).default('poem'),
    themes: z
      .array(
        z.enum([
          'heartbreak-longing',
          'love-devotion',
          'death-grief',
          'myth-fantasy',
          'nature-seasons',
          'reflection-hope',
          'light-playful',
        ]),
      )
      .default([]),
    style: z
      .enum(['lyric', 'narrative', 'sonnet', 'acrostic', 'tanka', 'bilingual', 'refrain'])
      .default('lyric'),
    dateLabel: z.string().optional(),
    acrostic: z.boolean().default(false),
    order: z.number().int().default(0),
    featured: z.boolean().default(false),
  }),
});

const characters = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/characters' }),
  schema: z.object({
    name: z.string(),
    epithet: z.string(),
    archetype: z.enum(['Main Cast', 'Harbinger', 'Companion Realm']).default('Main Cast'),
    firstSeen: z.string(),
    portrait: z.string(),
    cardPortrait: z.string().optional(),
    fullArt: z.string().optional(),
    fullArtLabel: z.string().optional(),
    conceptArt: z.array(conceptArtSchema).default([]),
    familiar: z.string().optional(),
    binding: z.string().optional(),
    currency: z.string().optional(),
    cue: z.string().optional(),
    accent: z.enum(['gold', 'crimson', 'moss', 'ash']).default('gold'),
    appearances: z.array(z.string()).default([]),
    loreSlugs: z.array(z.string()).default([]),
    order: z.number().int().default(0),
    featured: z.boolean().default(false),
    summary: z.string(),
    featuredFilms: z
      .array(
        z.object({
          youtubeId: z.string(),
          title: z.string(),
          duration: z.string(),
          posterKey: z.string(),
          filmSlug: z.string().optional(),
          badges: z.array(z.string()).default([]),
          summary: z.string(),
        }),
      )
      .default([]),
    production: characterProductionSchema.optional(),
  }),
});

const lore = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/lore' }),
  schema: z.object({
    title: z.string(),
    category: z.enum(['Place', 'Concept', 'Artifact', 'Realm']),
    era: z.string().optional(),
    summary: z.string(),
    image: z.string().optional(),
    imageThumb: z.string().optional(),
    imageAlt: z.string().default(''),
    relatedCharacters: z.array(z.string()).default([]),
    relatedNovels: z.array(z.string()).default([]),
    order: z.number().int().default(0),
    featured: z.boolean().default(false),
  }),
});

const thelandria = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/thelandria' }),
  schema: z.object({
    title: z.string(),
    subtitle: z.string(),
    arc: z.enum(THELANDRIA_ARC_IDS),
    arcOrder: z.number().int(),
    order: z.number().int(),
    authors: z.array(z.string()).default([]),
    era: z.string().optional(),
    source: z.string(),
    summary: z.string(),
    kind: z
      .enum(['Lore', 'Campaign Chronicle', 'Character Origin', 'Alternate Timeline', 'Post-Campaign', 'Side Story', 'Interlude'])
      .default('Campaign Chronicle'),
    year: z.number().int().optional(),
    note: z.string().optional(),
    cover: z.string().optional(),
    coverAlt: z.string().default(''),
  }),
});

const thelandriaCast = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/thelandria-cast' }),
  schema: z.object({
    name: z.string(),
    subtitle: z.string(),
    order: z.number().int(),
    role: z.string(),
    group: z.enum(['heroines', 'party', 'supporting']).default('party'),
    face: z.string().optional(),
    poster: z.string().optional(),
    posterThumb: z.string().optional(),
    posterAlt: z.string().optional(),
    originals: z
      .array(
        z.object({
          src: z.string(),
          label: z.string(),
          caption: z.string().optional(),
          objectPosition: z.string().optional(),
          fit: z.enum(['cover', 'contain']).optional(),
        }),
      )
      .default([]),
    summary: z.string(),
    chapters: z.array(z.string()).default([]),
    note: z.string().optional(),
  }),
});

const l5r = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/l5r' }),
  schema: z.object({
    title: z.string(),
    subtitle: z.string(),
    order: z.number().int(),
    kind: z.enum(['Short Story', 'Character Sheet']).default('Short Story'),
    authors: z.array(z.string()).default([]),
    date: z.string().optional(),
    year: z.number().int().optional(),
    clan: z.string().optional(),
    source: z.string(),
    summary: z.string(),
    note: z.string().optional(),
    relatedPoemSlug: z.string().optional(),
    cover: z.string().optional(),
    coverAlt: z.string().default(''),
  }),
});

const woldian = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/woldian' }),
  schema: z.object({
    title: z.string(),
    subtitle: z.string(),
    order: z.number().int(),
    group: z.enum(['uncharted', 'other']).default('other'),
    campaign: z.string(),
    system: z.string(),
    kind: z.enum(['Character Sheet', 'Story & Sheet', 'Campaign Notes']).default('Character Sheet'),
    date: z.string().optional(),
    source: z.string(),
    summary: z.string(),
    note: z.string().optional(),
    cover: z.string().optional(),
    coverAlt: z.string().default(''),
  }),
});

const dromia = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/dromia' }),
  schema: z.object({
    title: z.string(),
    subtitle: z.string(),
    order: z.number().int(),
    group: z.enum(['stories', 'drafts', 'characters']).default('stories'),
    kind: z.enum(['PBEM Thread', 'Side Vignette', 'Alternate Draft', 'Character Sheet', 'Character Dossier']).default('PBEM Thread'),
    system: z.string().optional(),
    date: z.string().optional(),
    source: z.string(),
    summary: z.string(),
    note: z.string().optional(),
    cover: z.string().optional(),
    coverAlt: z.string().default(''),
  }),
});

const films = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/films' }),
  schema: z.object({
    title: z.string(),
    series: z.string(),
    tags: z.array(z.string()).default([]),
    sceneNumber: z.number().int(),
    duration: z.string(),
    resolution: z.string().default('1280×720 H.264'),
    aspectRatio: z.string().optional(),
    sizeLabel: z.string().optional(),
    youtubeId: z.string().optional(),
    youtubeUrl: z.url().optional(),
    videoKey: z.string().optional(),
    posterKey: z.string(),
    posterThumb: z.string().optional(),
    summary: z.string(),
    companionNovelSlug: z.string().optional(),
    companionNovelLabel: z.string().optional(),
    companionFictionSlug: z.string().optional(),
    companionPoemId: z.string().optional(),
    scriptHref: z.string().optional(),
    blogHref: z.string().optional(),
    galleryLinks: z
      .array(
        z.object({
          label: z.string(),
          href: z.string(),
        }),
      )
      .default([]),
    order: z.number().int().default(0),
    featured: z.boolean().default(false),
  }),
});

const blog = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/blog' }),
  schema: z.object({
    title: z.string(),
    subtitle: z.string(),
    date: z.string(),
    summary: z.string(),
    cover: z.string(),
    coverThumb: z.string().optional(),
    coverAspect: z.string().default('16 / 9'),
    tags: z.array(z.string()).default([]),
    relatedStoryHref: z.string().optional(),
    relatedFilmHref: z.string().optional(),
    relatedFilmLabel: z.string().optional(),
    relatedGalleryHref: z.string().optional(),
    relatedGalleryLabel: z.string().optional(),
    relatedScriptHref: z.string().optional(),
    relatedScriptLabel: z.string().optional(),
    featured: z.boolean().default(false),
    order: z.number().int().default(0),
  }),
});

const scripts = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/scripts' }),
  schema: z.object({
    title: z.string(),
    subtitle: z.string(),
    filmSlug: z.string(),
    duration: z.string(),
    youtubeUrl: z.url().optional(),
    date: z.string(),
    summary: z.string(),
  }),
});

export const collections = { novels, fiction, thelandria, thelandriaCast, l5r, woldian, dromia, poems, characters, lore, films, blog, scripts };
