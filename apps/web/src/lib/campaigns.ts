export interface CampaignMeta {
  id: string;
  href: string;
  label: string;
  shortLabel: string;
}

/**
 * Single registry for all tabletop & online RPG campaign archives.
 * Add new campaigns (e.g. Rifts, Woldian) here to automatically wire
 * the top-nav Campaigns dropdown, footer links, Home links, and Fiction cross-links.
 */
export const CAMPAIGNS: CampaignMeta[] = [
  {
    id: 'thelandria',
    href: '/rpg/thelandria/',
    label: 'Thelandria',
    shortLabel: 'Thelandria',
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
  {
    id: 'dromia',
    href: '/rpg/dromia/',
    label: 'Dromia',
    shortLabel: 'Dromia',
  },
];
