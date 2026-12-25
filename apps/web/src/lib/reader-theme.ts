const STORAGE_KEY = 'lore-reader-theme';

export const initReaderTheme = (targetId: string, buttonId: string): void => {
  const target = document.getElementById(targetId);
  const toggleBtn = document.getElementById(buttonId);
  if (!target || !toggleBtn) return;

  const applyTheme = (theme: 'dark' | 'parchment') => {
    target.dataset.theme = theme;
    const isParchment = theme === 'parchment';
    toggleBtn.textContent = isParchment ? 'Obsidian' : 'Parchment';
    toggleBtn.setAttribute('aria-pressed', String(isParchment));
    try {
      localStorage.setItem(STORAGE_KEY, theme);
    } catch {}
  };

  try {
    const saved = localStorage.getItem(STORAGE_KEY);
    if (saved === 'parchment' || saved === 'dark') applyTheme(saved);
  } catch {}

  toggleBtn.addEventListener('click', () => {
    applyTheme(target.dataset.theme === 'dark' ? 'parchment' : 'dark');
  });
};
