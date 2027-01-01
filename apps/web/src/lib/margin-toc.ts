export interface TocItem {
  slug: string;
  num: string;
  label: string;
}

export interface MarginTocOptions {
  autoNumber?: boolean;
}

const PART_NUMERALS: Record<string, string> = {
  one: 'I',
  two: 'II',
  three: 'III',
  four: 'IV',
  five: 'V',
  six: 'VI',
  seven: 'VII',
  eight: 'VIII',
  nine: 'IX',
  ten: 'X',
};

export function buildMarginToc(
  headings: { depth: number; slug: string; text: string }[],
  options: MarginTocOptions = {},
): TocItem[] {
  const autoNumber = options.autoNumber ?? false;
  const h2s = headings.filter((h) => h.depth === 2);
  const hasEpisodes = autoNumber && h2s.some((h) => /^Episode\s+\d+/i.test(h.text));
  let seq = 0;

  return h2s.map((h) => {
    seq += 1;
    const numeric = h.text.match(/^(\d+)\.\s*(.*)$/);
    if (numeric) return { slug: h.slug, num: numeric[1], label: numeric[2] };
    const chapter = h.text.match(/^Chapter\s+([IVXLCDM]+|\d+):\s*(.*)$/i);
    if (chapter) return { slug: h.slug, num: chapter[1], label: chapter[2] };
    if (autoNumber) {
      const episode = h.text.match(/^Episode\s+(\d+)\s*[-–:]\s*(.*)$/i);
      if (episode) return { slug: h.slug, num: `Ep ${episode[1]}`, label: episode[2] };
      if (hasEpisodes) {
        if (/^Introduction\b/i.test(h.text)) return { slug: h.slug, num: 'Intro', label: h.text };
        if (/^Epilogue\b/i.test(h.text)) return { slug: h.slug, num: 'Epi', label: h.text };
        if (/^Cast\s*&\s*Credits\b/i.test(h.text)) return { slug: h.slug, num: 'End', label: h.text };
        return { slug: h.slug, num: '·', label: h.text };
      }
      const part = h.text.match(/^Part\s+(One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten|\d+)\s*[—–-]\s*(.*)$/i);
      if (part) {
        const key = part[1].toLowerCase();
        return { slug: h.slug, num: PART_NUMERALS[key] ?? part[1], label: part[2] };
      }
      return { slug: h.slug, num: String(seq).padStart(2, '0'), label: h.text };
    }
    return { slug: h.slug, num: '·', label: h.text };
  });
}

export function initMarginToc(tocId = 'blog-toc', bodyId = 'prose-body'): void {
  const tocEl = document.getElementById(tocId) as HTMLDetailsElement | null;
  if (!tocEl) return;

  if (window.matchMedia('(max-width: 980px)').matches) {
    tocEl.open = false;
  }

  const links = [...tocEl.querySelectorAll<HTMLAnchorElement>('a[href^="#"]')];
  const linkById = new Map(links.map((a) => [a.getAttribute('href')!.slice(1), a]));
  const sections = [...document.querySelectorAll<HTMLElement>(`#${bodyId} h2[id]`)].filter((el) =>
    linkById.has(el.id),
  );

  const setActive = (id: string) => {
    for (const a of links) {
      if (a.getAttribute('href') === `#${id}`) {
        a.setAttribute('aria-current', 'location');
      } else {
        a.removeAttribute('aria-current');
      }
    }
  };

  if (sections.length) {
    let ticking = false;
    const updateActive = () => {
      ticking = false;
      let activeId = sections[0].id;
      for (const section of sections) {
        if (section.getBoundingClientRect().top <= 160) {
          activeId = section.id;
        } else {
          break;
        }
      }
      setActive(activeId);
    };
    const onScroll = () => {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(updateActive);
      }
    };
    updateActive();
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll, { passive: true });
  }

  for (const a of links) {
    a.addEventListener('click', () => {
      if (window.matchMedia('(max-width: 980px)').matches) tocEl.open = false;
    });
  }
}

export function initReadingProgress(barId = 'reading-progress', targetId = 'prose-shell'): void {
  const bar = document.getElementById(barId);
  const target = document.getElementById(targetId);
  if (!bar || !target) return;

  let ticking = false;
  const update = () => {
    ticking = false;
    const rect = target.getBoundingClientRect();
    const total = Math.max(1, target.offsetHeight - window.innerHeight * 0.65);
    const passed = Math.max(0, -rect.top);
    const pct = Math.min(100, (passed / total) * 100);
    bar.style.width = `${pct.toFixed(1)}%`;
  };
  const onScroll = () => {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(update);
    }
  };
  update();
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll, { passive: true });
}
