export interface FullscreenController {
  isActive: () => boolean;
  toggle: () => Promise<void>;
  exitOverlay: () => boolean;
}

export const createFullscreenController = (
  element: HTMLElement,
  overlayClass: string,
  onSync: (active: boolean) => void,
): FullscreenController => {
  const isActive = () =>
    document.fullscreenElement === element || element.classList.contains(overlayClass);

  const sync = () => onSync(isActive());

  const exitOverlay = (): boolean => {
    if (!element.classList.contains(overlayClass)) return false;
    element.classList.remove(overlayClass);
    sync();
    return true;
  };

  const toggle = async () => {
    if (isActive()) {
      if (document.fullscreenElement === element) {
        await document.exitFullscreen().catch(() => {});
      }
      element.classList.remove(overlayClass);
      sync();
      return;
    }
    try {
      await element.requestFullscreen();
    } catch {
      element.classList.add(overlayClass);
    }
    sync();
  };

  document.addEventListener('fullscreenchange', sync);
  return { isActive, toggle, exitOverlay };
};
