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

export const poemEra = (year: number): { key: string; label: string } => {
  if (year >= 2020) return { key: String(year), label: `${year} Editions` };
  if (year >= 2009) return { key: '2009-2010', label: '2009–2010' };
  if (year === 2008) return { key: '2008', label: '2008' };
  if (year <= 2003) return { key: '2002-2003', label: '2002–2003' };
  return { key: String(year), label: String(year) };
};

export const formatPoemYear = (year: number, originYear?: number): string =>
  originYear && originYear !== year ? `${originYear} / ${year}` : String(year);
