export const parseSeconds = (dur: string): number => {
  const [m = '0', s = '0'] = dur.split(':');
  return Number(m) * 60 + Number(s);
};

export const formatDuration = (totalSec: number): string => {
  const m = Math.floor(totalSec / 60);
  const s = totalSec % 60;
  return `${m}:${String(s).padStart(2, '0')}`;
};

export const parseAspect = (raw?: string): { css: string; num: number } => {
  const m = /^(\d+(?:\.\d+)?)\s*[/:x×]\s*(\d+(?:\.\d+)?)$/i.exec((raw ?? '').trim());
  if (!m) return { css: '16 / 9', num: 16 / 9 };
  const w = Number(m[1]);
  const h = Number(m[2]);
  if (!(w > 0) || !(h > 0)) return { css: '16 / 9', num: 16 / 9 };
  return { css: `${w} / ${h}`, num: w / h };
};
