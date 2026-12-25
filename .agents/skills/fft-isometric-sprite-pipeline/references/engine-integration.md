# Engine Choice & Integration (Final Fantasy Tactics Style)

All four engines accept the exact same `00_iso_se.png`, `01_iso_ne.png`, `02_iso_nw.png`, `03_iso_sw.png` textures produced by `slice_fft_sheet.py`.

## Comparison

| Engine | Best fit | Pros | Trade-offs |
| :--- | :--- | :--- | :--- |
| **Bevy 0.20** *(best code-first / Rust pick)* | Turn-based tactical RPGs where you prefer Rust ECS + code-driven maps & rules | MIT/Apache-2.0, zero royalties, clean ECS fits turn queues/status effects/grid queries naturally, compiles to native desktop AND WASM (WebGPU/WebGL2, no COOP/COEP needed for standard builds) | Code-first (still no mature official WYSIWYG scene editor), slower initial Rust compile times, smaller asset/tutorial ecosystem than Godot or Unity |
| **Godot 4** *(recommended for visual editing)* | Full standalone *Final Fantasy Tactics* game (desktop + web + mobile) | MIT license (no royalties), built-in visual `GridMap` editor, native `Sprite3D` with `Y-Billboard` + `Nearest` filtering + shadow casting, UI nodes for tactical menus, exports to Windows/macOS/Linux/Web/iOS/Android | Multi-threaded Web exports require `COOP`/`COEP` headers (use single-threaded Web export for plain static hosting like Cloudflare Workers) |
| **Three.js** *(used by `assets/diorama.html`)* | Instant playable browser demo or lore tie-in on `lore.nogoo9.xyz` | Tiny bundle, zero install, fits an existing TypeScript / Astro / Bun / Cloudflare Workers stack | No visual level editor; you code pathfinding, turn queue, UI menus, audio, and save/load yourself |
| **Unity** | Console releases (Switch/PS/Xbox) or teams wanting Asset Store tactical kits | Mature C# tooling, large library of ready-made tactics templates and shaders | Heavier editor, runtime/licensing policy checks, larger WebGL build sizes (15-30 MB+) |

## Integration pattern (same math in every engine)

1. **Map geometry:** stepped block tiles (`1×1` footprint, discrete height steps) with `16×16` or `32×32` pixel textures using **Nearest / Point filtering** and mipmaps off for crisp texels.
2. **Camera:** orthographic camera tilted at **`28°-30°`** elevation, orbiting in `90°` steps starting at `45°` azimuth.
3. **Sprite billboard:**
   - **Bevy 0.20 (Rust):** `Mesh3d` quad shifted up so feet sit at `y = 0`, `StandardMaterial { base_color_texture, alpha_mode: AlphaMode::Mask(0.5), unlit: true, cull_mode: None, ..default() }`, `ImagePlugin::default_nearest()` for global crisp pixel sampling, `OrthographicProjection` tilted `28°-30°`, rotate billboard entity around `Y` toward camera each frame in an `Update` system. *(Swap `base_color_texture` handle whenever `((facing - cam_step) % 4 + 4) % 4` changes.)*
     - **Bevy 0.20 WASM notes:** set `AssetPlugin { meta_check: AssetMetaCheck::Never, ..default() }` to avoid `.png.meta` 404 requests on static HTTP servers; use `shadow_maps_enabled: true` on `DirectionalLight` and `FontSize::Px(...)` on `TextFont`; stick to ASCII (or bundle a font) because `default_font` lacks glyphs such as `·` and `°`; match the `wasm-bindgen` CLI version to `Cargo.lock`; serve `.wasm` with `Content-Type: application/wasm`.
   - **Three.js:** `PlaneGeometry` shifted up so the bottom sits at feet height, `MeshBasicMaterial({ alphaTest: 0.5, side: THREE.DoubleSide })`, `tex.magFilter = tex.minFilter = THREE.NearestFilter`, rotate only around `Y` toward the camera (`Math.atan2(cam.x - pos.x, cam.z - pos.z)`).
   - **Godot 4:** `Sprite3D` with `Billboard = Y-Billboard`, `Texture Filter = Nearest`, `Pixel Size` calibrated so `192px` matches ~`1.5-1.6` tile heights, `Alpha Cut = Discard`, `Offset.y` raised so feet touch the tile top.
   - **Unity:** World-space quad or `SpriteRenderer` with `FilterMode.Point`, `AlphaTest` cutout material, Y-axis-only billboard script facing `Camera.main`.
4. **Camera-relative direction swap:** track `facing` (`0=SE, 1=NE, 2=NW, 3=SW`) and `camStep` (`0..3` per 90° camera snap); display sprite index `((facing - camStep) % 4 + 4) % 4`.
5. **Consistent height scaling (avoid mixels):** size every character at one shared `PX_PER_TILE` (for example `118.5 px / tile` so a `192 px` canvas renders at `1.62` tiles):
   - Keep `bottom_pad = 8` on every slice so feet share the same baseline; shift the quad upward by `quad_h * (0.5 - bottom_pad / canvas_px)`.
   - Control relative heights via `--padding-ratio` on the shared canvas (not by scaling quads differently per unit, which causes mismatched pixel sizes):
     - Small child / imp (e.g. **E2bi**): `--size 192 --padding-ratio 0.70` (`134 px` tall, `~1.13` tiles, `shadow_scale = 0.82`).
     - Young faerie / teen (e.g. **Novel**): `--size 192 --padding-ratio 0.88` (`168 px` tall, `~1.42` tiles, `shadow_scale = 1.00`).
     - Taller adults / bosses: bump `--size` (`224` or `256`) and size their quad to `canvas_px / PX_PER_TILE` so pixel density stays identical across the whole cast.
   - Check multi-word chest lettering after `NEAREST` downscaling: keep characters wearing small text at the largest `--padding-ratio` that fits their height tier (e.g. scaling **Novel** down below `~0.84` broke strokes in `I'M NOVEL`, while `0.88` kept it sharp).
   - Scale ground contact shadow width proportionally to each unit's footprint.
6. **Asymmetric text & handedness across rotations:** when a sprite uses `--mirror-slots`, chest lettering reverses and held items switch hands on the mirrored quadrants. Inspect both front diagonals (`00_iso_se.png` and `03_iso_sw.png`) and replace mirrored angles with true opposite diagonal renders whenever possible.
7. **Movement feel:** parabolic hop arc (`Math.sin(t * Math.PI) * jumpHeight`) between tile tops while scaling the ground contact shadow down at the apex.

## Post-Effects & Rendering Styles (WebGL2-Safe)

All four styles run without compute shaders in Bevy 0.20 on WebGL2 and can be wired to live hotkeys (`1`-`4` or `P` to cycle):

| Mode | Visual result | Implementation |
| :--- | :--- | :--- |
| **`1:Raw`** | Native crisp pixel art | `192 px` textures, `ImageSampler::nearest()`, `AlphaMode::Mask(0.5)`, full-res viewport. |
| **`2:Pixelated (3x)`** | Classic PS1 *Final Fantasy Tactics* look across sprites, tiles, and dust motes; crisp full-res HUD | Render `Camera3d` into a `TextureFormat::Rgba8UnormSrgb` `Image::new_target_texture` sized to `(win_w / 3, win_h / 3)` with `ImageSampler::nearest()`. Display fullscreen via `ImageNode` at `GlobalZIndex(-10)` under a dedicated `Camera2d` (`IsDefaultUiCamera`, `order: 1`, `ClearColorConfig::None`, `RenderLayers::layer(1)`). Scale pointer coordinates by `(low_w / win_w, low_h / win_h)` when raycasting. |
| **`3:Soft (Linear)`** | Softer sprite edges against tiles (slight haze) | Switch sprite `Image.sampler` to `ImageSampler::linear()` and material `alpha_mode` to `AlphaMode::Blend`. |
| **`4:Smooth (Scale2x)`** | Rounded diagonal outlines without bilinear haze | Run a tolerance-aware EPX/Scale2x `2x` upscale (`384 px`) in CPU code once each loaded PNG's `img.data` is ready (`|dr|+|dg|+|db|+|da| <= 28` handles subtle shading variation in JPEG-origin pixel art). Bind with `ImageSampler::linear()` and `AlphaMode::Blend`. |

- **Bevy 0.20 `RenderTarget` gotcha:** `RenderTarget` is a separate `Component` in Bevy 0.20 (not `camera.target`). Mutating `RenderTarget` in place on a single `Camera3d` triggers a validation error because the cached depth attachment keeps the previous size (`lowres` vs `window`). Spawn **two permanent `Camera3d` entities** (`FullResCam` + `LowResCam`) and toggle `camera.is_active` instead so each keeps its own depth buffer.
- **CPU image data for runtime Scale2x:** Bevy's default PNG loader uses `RenderAssetUsages::default()` (`MAIN_WORLD | RENDER_WORLD`), so `images.get(&handle).data` stays available after loading without custom loader settings.
- **Bundled Three.js `0.188.0` pattern (strict CSP):** `apps/web/src/scripts/lab-diorama.ts` implements all four modes without CDN scripts: `PCFShadowMap` and `performance.now()` (avoid deprecated `PCFSoftShadowMap` / `THREE.Clock`), CSS `image-rendering: pixelated` at `1/3` viewport size for `Pixelated 3x`, and a tolerance-aware (`<= 28`) CPU Scale2x canvas texture cache.
- **Text trade-off under pixelation:** at `3x` on `1920x911`, short words (`SAD`) remain legible while longer multi-word shirt text (`I'M NOVEL`) gets chunky; avoid pushing to `4x` when small chest lettering must stay readable.

## Animation Patterns (FFT Tactical RPGs)

Organize sprite sheets as a matrix: **rows = 4 diagonal directions** (`SE`, `NE`, `NW`, `SW`), **columns = sequential action frames**.

- **Classic frame counts:** Idle `4` (stationary breathe + blink for hop-based games, or a march-in-place loop whose speed signals *Haste* / *Slow*), Walk `4`-`6`, Attack `3`-`6` (anticipation, impact, recovery), Cast `4`, Hurt `2`, KO `3`-`4`.
- **Four practical tiers:**
  1. **Procedural motion on static sprites (zero extra art, zero text flicker):** grounded breathing squash-and-stretch (feet anchored at `y = 0`), hop stretch + waddle tilt, landing squash + dust puff burst, action lunge with anticipation/recovery, hit-stop freeze frames (`~55 ms`), hurt shake + warm flash tint.
  2. **AI-generated sheets + Aseprite cleanup:** dedicated tools (PixelLab, Retro Diffusion, AutoSprite, Sprixen) or sampled short video clips on `#14161e` feed cleanly into `slice_fft_sheet.py`. Expect a quick Aseprite pass to lock palettes and stabilize eyes, props, and shirt lettering (`SAD`, `I'M NOVEL`).
  3. **2D cutout rigging (Spine, DragonBones, Godot `Skeleton2D`):** slice each angle once into head, torso, limbs, and props. Torso lettering stays rigid with zero frame flicker; requires separate front and back rigs and subtle deformations to avoid rubbery distortion.
  4. **3D-rigged render-to-sprite:** consistent across every frame and angle, highest upfront rigging cost.
- **Bevy 0.20 playback:** either swap pre-loaded `Handle<Image>` per `(row, col)` using `row = (facing - cam_step).rem_euclid(4)` and a per-state `Timer`, or pack one atlas PNG and drive `(u_offset, v_offset, u_scale, v_scale)` in a small custom WGSL `Material` (WebGL2-safe). Check version compatibility before adding `bevy_sprite3d`.
- **Keep projectiles and skill VFX separate from character frames:** render thrown props (such as a spinning top or boomerang plush), expanding clock rings, tear showers, and slash arcs as independent Bevy billboard/mesh entities. Character sheets only need short body poses (idle, crouch, lunge) with steady torso lettering.
