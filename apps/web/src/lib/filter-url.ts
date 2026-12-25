export const syncUrlParam = (key: string, value: string, defaultValue = 'all'): void => {
  const url = new URL(window.location.href);
  if (!value || value === defaultValue) url.searchParams.delete(key);
  else url.searchParams.set(key, value);
  window.history.replaceState(null, '', url);
};

export const readUrlParam = (key: string, allowed: readonly string[], fallback = 'all'): string => {
  const value = new URLSearchParams(window.location.search).get(key);
  return value && allowed.includes(value) ? value : fallback;
};
