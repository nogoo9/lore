export interface CampaignSubLink {
  href: string;
  label: string;
  shortLabel: string;
}

export interface CampaignMeta {
  id: string;
  href: string;
  label: string;
  shortLabel: string;
  subLinks?: CampaignSubLink[];
}

/**
 * Single registry for top-level tabletop & online RPG campaign worlds.
 * Sub-branches of a shared world (e.g. FIAP and Dromia under Thelandria)
 * live in `subLinks` so navigation and world switchers stay aligned.
 */
export const CAMPAIGNS: CampaignMeta[] = [
  {
    id: 'thelandria',
    href: '/rpg/thelandria/',
    label: 'Thelandria',
    shortLabel: 'Thelandria',
    subLinks: [
      { href: '/rpg/thelandria/fiap/', label: 'FIAP (Side Story)', shortLabel: 'FIAP' },
      { href: '/rpg/dromia/', label: 'Dromia (PBEM)', shortLabel: 'Dromia' },
    ],
  },
  {
    id: 'l5r',
    href: '/rpg/l5r/',
    label: 'Legend of the Five Rings',
    shortLabel: 'L5R',
  },
  {
    id: 'woldian',
    href: '/rpg/woldian/',
    label: 'Woldian Games (The Wold)',
    shortLabel: 'Woldian',
  },
];
