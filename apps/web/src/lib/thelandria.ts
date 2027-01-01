export const THELANDRIA_ARCS = [
  {
    id: 'world-and-early-campaign',
    num: '01',
    title: 'World & Early Campaign',
    shortLabel: 'World & Early',
    subtitle: 'Creation myth of the Lost Vale and the founding chapters around Polan.',
    pillClass: 'pill pill-gold',
  },
  {
    id: 'campaign-chronicles',
    num: '02',
    title: 'Campaign Chronicles',
    shortLabel: 'Chronicles',
    subtitle: 'The main early-2000s play-by-post D&D adventures from Iyachtu Xvim to Willowpeak.',
    pillClass: 'pill pill-gold',
  },
  {
    id: 'origins-and-side-tales',
    num: '03',
    title: 'Character Origins & Side Tales',
    shortLabel: 'Origins & Tales',
    subtitle: 'Backstories, revised drafts, and standalone crossroads vignettes.',
    pillClass: 'pill pill-moss',
  },
  {
    id: 'fungus-forest',
    num: '04',
    title: 'The Great Fungus Forest',
    shortLabel: 'Alternate Timeline',
    subtitle: 'Alternate timeline ruled by the Mold Queen, told from coastal Kasumi-Shiro.',
    pillClass: 'pill pill-crimson',
  },
  {
    id: 'post-campaign',
    num: '05',
    title: 'Post-Campaign Epilogues',
    shortLabel: 'Epilogues',
    subtitle: 'Later reunions and next-generation tales after the original table disbanded.',
    pillClass: 'pill pill-moss',
  },
  {
    id: 'fiap',
    num: '06',
    title: 'Chronicles of FIAP (Side Story)',
    shortLabel: 'FIAP Side Story',
    subtitle: 'A comedic side story set in the same world with players from the original Thelandria campaign (2000).',
    pillClass: 'pill',
  },
] as const;

export type ThelandriaArcId = (typeof THELANDRIA_ARCS)[number]['id'];

export const THELANDRIA_ARC_IDS = THELANDRIA_ARCS.map((arc) => arc.id) as [
  ThelandriaArcId,
  ...ThelandriaArcId[],
];

export function thelandriaArcMeta(id: string) {
  return THELANDRIA_ARCS.find((arc) => arc.id === id);
}

export function thelandriaArcLabel(id: string): string {
  const arc = thelandriaArcMeta(id);
  return arc ? `${arc.num} · ${arc.title}` : id;
}
