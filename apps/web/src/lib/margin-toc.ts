export interface TocItem {
  slug: string;
  num: string;
  label: string;
}

export function buildMarginToc(headings: { depth: number; slug: string; text: string }[]): TocItem[] {
  return headings
    .filter((h) => h.depth === 2)
    .map((h) => {
      const numeric = h.text.match(/^(\d+)\.\s*(.*)$/);
      if (numeric) return { slug: h.slug, num: numeric[1], label: numeric[2] };
      const chapter = h.text.match(/^Chapter\s+([IVXLCDM]+|\d+):\s*(.*)$/i);
      if (chapter) return { slug: h.slug, num: chapter[1], label: chapter[2] };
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
