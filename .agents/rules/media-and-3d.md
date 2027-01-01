# Media & 3D Asset Rules

## Images (Artworks & Concept Art)
- Never commit raw masters (`.psd`, `.xcf`, `.kra`, `.tiff`) to Git.
- Prefer modern web formats (`avif`, `webp`) via Astro's image pipeline or a CDN transform layer.
- Always provide descriptive `coverAlt` text for accessibility.
- Use `loading="lazy"` and `decoding="async"` on gallery grid images.
- When generating new artwork, **always include the subtle diegetic creator mark `e2` directly in the generation prompt itself** (hidden naturally inside the scene — e.g., etched into stone, wood grain, ironwork, stitching, leather, or masonry). Keep it quiet and natural, never as a corner watermark or overlay label, and do not rely on post-hoc compositing/editing to stamp it in afterward.

## Short Videos
- Never commit raw `.mov`, `.mkv`, or high-bitrate masters to Git.
- Encode web loops as muted `.mp4` (H.264) and/or `.webm` (VP9/AV1), ideally ≤ 15 seconds and ≤ 5–8 MB for inline loops.
- Always pair videos with a static `posterSrc` fallback image and use `muted playsinline loop`.

## 3D Models
- Only ship `.glb` models compressed with **Draco** or **Meshopt** (never raw `.obj`, `.fbx`, `.blend`, or uncompressed `.gltf`).
- Keep web textures at 1K–2K max (prefer KTX2/Basis where practical).
- Lazy-load 3D viewers using visibility (`IntersectionObserver` / `client:visible`) or explicit click-to-load so initial page load stays fast.
- Pause render loops when off-screen or when the tab is hidden.
- Always render a static poster fallback when WebGL is unavailable or `prefers-reduced-motion` is set.
