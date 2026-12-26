import * as THREE from 'three';

type PostMode = 'raw' | 'pixelated' | 'soft' | 'scale2x';

interface LabConfig {
  mount: HTMLElement;
  canvasHost: HTMLElement;
  statusEl: HTMLElement;
  errorEl: HTMLElement;
  baseUrl: string;
  onSelectUnit?: (unitId: number) => void;
  onModeChange?: (mode: PostMode) => void;
}

interface TileData {
  gx: number;
  gz: number;
  wx: number;
  wz: number;
  topY: number;
  mesh: THREE.Mesh;
}

interface HopState {
  from: TileData;
  to: TileData;
  t: number;
}

interface ActionState {
  kind: 'melee' | 'crouch';
  t: number;
  dir: THREE.Vector3;
  struck: boolean;
}

interface UnitState {
  id: number;
  name: string;
  gx: number;
  gz: number;
  footprint: number;
  canvasPx: number;
  fwdOffset: number;
  facing: number; // 0=SE, 1=NE, 2=NW, 3=SW
  shadowScale: number;
  mesh: THREE.Mesh;
  mat: THREE.MeshBasicMaterial;
  shadow: THREE.Mesh;
  staticTex: THREE.Texture[];
  stillTex: Array<THREE.Texture[] | null>;
  staticScale2x: Array<THREE.Texture | null>;
  stillScale2x: Array<Array<THREE.Texture | null> | null>;
  hop: HopState | null;
  action: ActionState | null;
  squashT: number;
  hurtT: number;
  statusT: number;
  statusColor: THREE.Color;
}

interface Particle {
  mesh: THREE.Mesh;
  vel: THREE.Vector3;
  gravity: number;
  age: number;
  maxAge: number;
  startScale: number;
}

interface Projectile {
  kind: 'top' | 'plush' | 'hex';
  mesh: THREE.Mesh;
  from: THREE.Vector3;
  to: THREE.Vector3;
  targetId: number | null;
  t: number;
  dur: number;
  hitDone: boolean;
  lastPuffTick: number;
}

interface ClockRing {
  mesh: THREE.Mesh;
  age: number;
  maxAge: number;
  spinSpeed: number;
  baseScale: number;
}

const GRID = 7;
const TILE_W = 1.0;
const STEP_H = 0.34;
const HALF = (GRID - 1) * 0.5;
const BOTTOM_PAD_PX = 8;
const PX_PER_TILE = 118.5;
const PIXEL_SCALE = 3;
const CAM_ELEV = THREE.MathUtils.degToRad(28);
const CAM_DIST = 18;
const DIRS = ['se', 'ne', 'nw', 'sw'] as const;
const DIR_LABELS = ['SE', 'NE', 'NW', 'SW'] as const;
const HEIGHTS = [
  [2, 2, 2, 2, 3, 3, 3],
  [1, 1, 1, 1, 2, 2, 2],
  [1, 1, 1, 1, 1, 2, 2],
  [1, 1, 1, 1, 1, 1, 1],
  [0, 1, 1, 1, 1, 1, 1],
  [0, 0, 1, 1, 1, 1, 0],
  [0, 0, 0, 0, 1, 0, 0],
];

const MODE_LABELS: Record<PostMode, string> = {
  raw: 'Raw',
  pixelated: 'Pixelated 3x',
  soft: 'Soft Linear',
  scale2x: 'Smooth Scale2x',
};
const MODE_ORDER: PostMode[] = ['raw', 'pixelated', 'soft', 'scale2x'];

function idleFrameIndex(elapsed: number, unitId: number): number {
  const t = (((elapsed + unitId * 1.15) % 2.8) + 2.8) % 2.8;
  if (t < 1.55) return 0;
  if (t < 2.35) return 1;
  if (t < 2.53) return 2;
  return 3;
}

function lcg(seed: number): () => number {
  let s = seed >>> 0;
  return () => {
    s = (Math.imul(s, 1664525) + 1013904223) >>> 0;
    return s / 4294967296;
  };
}

function makePixelTex(drawFn: (ctx: CanvasRenderingContext2D) => void): THREE.CanvasTexture {
  const c = document.createElement('canvas');
  c.width = 16;
  c.height = 16;
  const ctx = c.getContext('2d');
  if (ctx) drawFn(ctx);
  const tex = new THREE.CanvasTexture(c);
  tex.magFilter = THREE.NearestFilter;
  tex.minFilter = THREE.NearestFilter;
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function buildScale2xTexture(srcTex: THREE.Texture): THREE.CanvasTexture | null {
  const img = srcTex.image as HTMLImageElement | undefined;
  if (!img || !img.complete || img.naturalWidth === 0 || img.naturalHeight === 0) return null;
  const w = img.naturalWidth;
  const h = img.naturalHeight;
  const srcCanvas = document.createElement('canvas');
  srcCanvas.width = w;
  srcCanvas.height = h;
  const sctx = srcCanvas.getContext('2d');
  if (!sctx) return null;
  sctx.drawImage(img, 0, 0);
  let data: Uint8ClampedArray;
  try {
    data = sctx.getImageData(0, 0, w, h).data;
  } catch {
    return null;
  }

  const outCanvas = document.createElement('canvas');
  outCanvas.width = w * 2;
  outCanvas.height = h * 2;
  const octx = outCanvas.getContext('2d');
  if (!octx) return null;
  const outImg = octx.createImageData(w * 2, h * 2);
  const out = outImg.data;

  const close = (i: number, j: number): boolean =>
    Math.abs(data[i]! - data[j]!) +
      Math.abs(data[i + 1]! - data[j + 1]!) +
      Math.abs(data[i + 2]! - data[j + 2]!) +
      Math.abs(data[i + 3]! - data[j + 3]!) <=
    28;
  const idx = (x: number, y: number): number => {
    const cx = Math.max(0, Math.min(w - 1, x));
    const cy = Math.max(0, Math.min(h - 1, y));
    return (cy * w + cx) * 4;
  };
  const copyPx = (srcI: number, dstI: number): void => {
    out[dstI] = data[srcI]!;
    out[dstI + 1] = data[srcI + 1]!;
    out[dstI + 2] = data[srcI + 2]!;
    out[dstI + 3] = data[srcI + 3]!;
  };

  for (let y = 0; y < h; y++) {
    for (let x = 0; x < w; x++) {
      const p = idx(x, y);
      const a = idx(x, y - 1);
      const b = idx(x + 1, y);
      const c = idx(x - 1, y);
      const d = idx(x, y + 1);
      let q0 = p;
      let q1 = p;
      let q2 = p;
      let q3 = p;
      if (!close(a, d) && !close(c, b)) {
        if (close(c, a)) q0 = a;
        if (close(a, b)) q1 = b;
        if (close(d, c)) q2 = c;
        if (close(b, d)) q3 = d;
      }
      const ox = x * 2;
      const oy = y * 2;
      copyPx(q0, (oy * w * 2 + ox) * 4);
      copyPx(q1, (oy * w * 2 + ox + 1) * 4);
      copyPx(q2, ((oy + 1) * w * 2 + ox) * 4);
      copyPx(q3, ((oy + 1) * w * 2 + ox + 1) * 4);
    }
  }
  octx.putImageData(outImg, 0, 0);
  const tex = new THREE.CanvasTexture(outCanvas);
  tex.magFilter = THREE.LinearFilter;
  tex.minFilter = THREE.LinearFilter;
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

export interface LabController {
  rotate: (delta: number) => void;
  selectNext: () => void;
  triggerSkill: (slot: 'basic' | 'sig' | 'spec') => void;
  setMode: (mode: PostMode) => void;
  cycleMode: () => void;
  moveSelected: (dx: number, dz: number) => void;
  dispose: () => void;
}

export function mountLabDiorama(cfg: LabConfig): LabController {
  const { mount, canvasHost, statusEl, errorEl, baseUrl } = cfg;
  const asset = (rel: string) => `${baseUrl.replace(/\/$/, '')}/${rel}`;

  let renderer: THREE.WebGLRenderer;
  try {
    renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
  } catch (err) {
    errorEl.hidden = false;
    errorEl.textContent = `WebGL is unavailable on this browser (${err instanceof Error ? err.message : String(err)}).`;
    throw err;
  }
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.domElement.className = 'lab-canvas';
  canvasHost.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  const camera = new THREE.OrthographicCamera(-5, 5, 3.7, -3.7, 0.1, 80);
  const frustum = 7.4;
  let postMode: PostMode = 'raw';

  const applyRendererSize = () => {
    const rect = canvasHost.getBoundingClientRect();
    const w = Math.max(320, Math.round(rect.width));
    const h = Math.max(220, Math.round(rect.height));
    if (postMode === 'pixelated') {
      const lw = Math.max(160, Math.round(w / PIXEL_SCALE));
      const lh = Math.max(90, Math.round(h / PIXEL_SCALE));
      renderer.setPixelRatio(1);
      renderer.setSize(lw, lh, false);
      renderer.domElement.style.imageRendering = 'pixelated';
    } else {
      renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
      renderer.setSize(w, h, false);
      renderer.domElement.style.imageRendering = 'auto';
    }
    const aspect = w / h;
    camera.left = (-frustum * aspect) / 2;
    camera.right = (frustum * aspect) / 2;
    camera.top = frustum / 2;
    camera.bottom = -frustum / 2;
    camera.updateProjectionMatrix();
  };
  applyRendererSize();

  scene.add(new THREE.HemisphereLight(0xcddaff, 0x3b352c, 1.05));
  const sun = new THREE.DirectionalLight(0xfff1d6, 1.45);
  sun.position.set(6, 11, 5);
  sun.castShadow = true;
  sun.shadow.mapSize.set(1024, 1024);
  Object.assign(sun.shadow.camera, { near: 1, far: 36, left: -7, right: 7, top: 7, bottom: -7 });
  scene.add(sun);

  const mossTop = makePixelTex((ctx) => {
    const r = lcg(42);
    ctx.fillStyle = '#526342';
    ctx.fillRect(0, 0, 16, 16);
    for (let y = 0; y < 16; y++) {
      for (let x = 0; x < 16; x++) {
        const n = r();
        if (n < 0.22) {
          ctx.fillStyle = '#62754d';
          ctx.fillRect(x, y, 1, 1);
        } else if (n < 0.38) {
          ctx.fillStyle = '#415035';
          ctx.fillRect(x, y, 1, 1);
        }
      }
    }
    ctx.strokeStyle = 'rgba(255,248,220,0.12)';
    ctx.strokeRect(0.5, 0.5, 15, 15);
  });
  const stoneTop = makePixelTex((ctx) => {
    const r = lcg(99);
    ctx.fillStyle = '#7a7468';
    ctx.fillRect(0, 0, 16, 16);
    for (let y = 0; y < 16; y++) {
      for (let x = 0; x < 16; x++) {
        const n = r();
        if (n < 0.18) {
          ctx.fillStyle = '#8d8678';
          ctx.fillRect(x, y, 1, 1);
        } else if (n < 0.35) {
          ctx.fillStyle = '#656056';
          ctx.fillRect(x, y, 1, 1);
        }
      }
    }
    ctx.fillStyle = '#4c4840';
    ctx.fillRect(0, 7, 16, 1);
    ctx.fillRect(7, 0, 1, 8);
    ctx.fillRect(12, 8, 1, 8);
    ctx.strokeStyle = 'rgba(30,28,24,0.35)';
    ctx.strokeRect(0.5, 0.5, 15, 15);
  });
  const cliffSide = makePixelTex((ctx) => {
    const r = lcg(123);
    ctx.fillStyle = '#4c4239';
    ctx.fillRect(0, 0, 16, 16);
    for (let y = 0; y < 16; y++) {
      const shade = y < 3 ? '#5e5043' : y > 11 ? '#352e28' : null;
      for (let x = 0; x < 16; x++) {
        if (shade) {
          ctx.fillStyle = shade;
          ctx.fillRect(x, y, 1, 1);
        }
        const n = r();
        if (n < 0.16) {
          ctx.fillStyle = '#3a322b';
          ctx.fillRect(x, y, 1, 1);
        } else if (n < 0.28) {
          ctx.fillStyle = '#635648';
          ctx.fillRect(x, y, 1, 1);
        }
      }
    }
  });

  const sideMat = new THREE.MeshStandardMaterial({ map: cliffSide, roughness: 0.96 });
  const stoneMat = new THREE.MeshStandardMaterial({ map: stoneTop, roughness: 0.9 });
  const mossMat = new THREE.MeshStandardMaterial({ map: mossTop, roughness: 0.95 });
  const tiles: TileData[] = [];
  const tileMeshes: THREE.Mesh[] = [];

  for (let z = 0; z < GRID; z++) {
    for (let x = 0; x < GRID; x++) {
      const hLevel = HEIGHTS[z]![x]!;
      const totalH = 0.85 + hLevel * STEP_H;
      const topMat = (x + z) % 2 === 0 || hLevel >= 2 ? stoneMat : mossMat;
      const mesh = new THREE.Mesh(
        new THREE.BoxGeometry(TILE_W, totalH, TILE_W),
        [sideMat, sideMat, topMat, sideMat, sideMat, sideMat],
      );
      const wx = (x - HALF) * TILE_W;
      const wz = (z - HALF) * TILE_W;
      const topY = hLevel * STEP_H;
      mesh.position.set(wx, topY - totalH / 2, wz);
      mesh.receiveShadow = true;
      mesh.castShadow = true;
      mesh.userData = { gx: x, gz: z };
      scene.add(mesh);
      tiles.push({ gx: x, gz: z, wx, wz, topY, mesh });
      tileMeshes.push(mesh);
    }
  }
  const tileAt = (gx: number, gz: number): TileData => tiles[gz * GRID + gx]!;

  const makeFootprintTex = (fill: string, stroke: string, cells: number): THREE.CanvasTexture => {
    const c = document.createElement('canvas');
    c.width = 64;
    c.height = 64;
    const ctx = c.getContext('2d');
    if (ctx) {
      ctx.fillStyle = fill;
      ctx.fillRect(2, 2, 60, 60);
      ctx.strokeStyle = stroke;
      ctx.lineWidth = 4;
      ctx.strokeRect(2, 2, 60, 60);
      if (cells > 1) {
        ctx.lineWidth = 2;
        ctx.globalAlpha = 0.65;
        for (let i = 1; i < cells; i++) {
          const p = (i / cells) * 64;
          ctx.beginPath();
          ctx.moveTo(p, 4);
          ctx.lineTo(p, 60);
          ctx.moveTo(4, p);
          ctx.lineTo(60, p);
          ctx.stroke();
        }
      }
    }
    const tex = new THREE.CanvasTexture(c);
    tex.magFilter = THREE.NearestFilter;
    tex.minFilter = THREE.NearestFilter;
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  };

  const hoverTex1 = makeFootprintTex('rgba(230,190,104,0.28)', 'rgba(244,209,122,0.92)', 1);
  const hoverTex2 = makeFootprintTex('rgba(230,190,104,0.26)', 'rgba(244,209,122,0.95)', 2);
  const selectTex1 = makeFootprintTex('rgba(140,209,245,0.22)', 'rgba(140,209,245,0.88)', 1);
  const selectTex2 = makeFootprintTex('rgba(192,132,252,0.22)', 'rgba(216,180,254,0.92)', 2);

  const hoverMat = new THREE.MeshBasicMaterial({ map: hoverTex1, transparent: true, depthWrite: false });
  const hoverCursor = new THREE.Mesh(new THREE.PlaneGeometry(TILE_W * 0.96, TILE_W * 0.96), hoverMat);
  hoverCursor.rotation.x = -Math.PI / 2;
  hoverCursor.visible = false;
  scene.add(hoverCursor);

  const selectMat = new THREE.MeshBasicMaterial({ map: selectTex1, transparent: true, depthWrite: false });
  const selectRing = new THREE.Mesh(new THREE.PlaneGeometry(TILE_W * 0.96, TILE_W * 0.96), selectMat);
  selectRing.rotation.x = -Math.PI / 2;
  scene.add(selectRing);

  const shadowCanvas = document.createElement('canvas');
  shadowCanvas.width = 32;
  shadowCanvas.height = 32;
  const sctx = shadowCanvas.getContext('2d');
  if (sctx) {
    const grad = sctx.createRadialGradient(16, 16, 2, 16, 16, 15);
    grad.addColorStop(0, 'rgba(0,0,0,0.48)');
    grad.addColorStop(1, 'rgba(0,0,0,0)');
    sctx.fillStyle = grad;
    sctx.fillRect(0, 0, 32, 32);
  }
  const shadowTex = new THREE.CanvasTexture(shadowCanvas);

  const loader = new THREE.TextureLoader();
  loader.setCrossOrigin('anonymous');
  const loadTex = (rel: string): THREE.Texture => {
    const tex = loader.load(asset(rel));
    tex.magFilter = THREE.NearestFilter;
    tex.minFilter = THREE.NearestFilter;
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  };

  const shadowGeo = new THREE.PlaneGeometry(0.76, 0.56);

  const footprintCenter = (gx: number, gz: number, footprint: number): { wx: number; wz: number; topY: number } => {
    let maxY = -Infinity;
    for (let dz = 0; dz < footprint; dz++) {
      for (let dx = 0; dx < footprint; dx++) {
        const t = tileAt(gx + dx, gz + dz);
        if (t.topY > maxY) maxY = t.topY;
      }
    }
    const offset = (footprint - 1) * 0.5;
    return {
      wx: (gx + offset - HALF) * TILE_W,
      wz: (gz + offset - HALF) * TILE_W,
      topY: maxY,
    };
  };

  const unitOccupies = (u: UnitState, tx: number, tz: number): boolean =>
    tx >= u.gx && tx < u.gx + u.footprint && tz >= u.gz && tz < u.gz + u.footprint;

  const unitDistance = (a: UnitState, b: UnitState): number => {
    let best = Infinity;
    for (let az = 0; az < a.footprint; az++) {
      for (let ax = 0; ax < a.footprint; ax++) {
        for (let bz = 0; bz < b.footprint; bz++) {
          for (let bx = 0; bx < b.footprint; bx++) {
            const d = Math.hypot(a.gx + ax - (b.gx + bx), a.gz + az - (b.gz + bz));
            if (d < best) best = d;
          }
        }
      }
    }
    return best;
  };

  const canPlaceUnit = (u: UnitState, nx: number, nz: number): boolean => {
    if (nx < 0 || nz < 0 || nx + u.footprint > GRID || nz + u.footprint > GRID) return false;
    for (let dz = 0; dz < u.footprint; dz++) {
      for (let dx = 0; dx < u.footprint; dx++) {
        if (units.some((o) => o.id !== u.id && unitOccupies(o, nx + dx, nz + dz))) return false;
      }
    }
    return true;
  };

  const roster = [
    { id: 0, name: 'E2bi', folder: 'e2bi', gx: 1, gz: 4, footprint: 1, canvasPx: 192, fwdOffset: 0, facing: 0, shadowScale: 0.82, hasIdle: true },
    { id: 1, name: 'Novel', folder: 'novel', gx: 5, gz: 4, footprint: 1, canvasPx: 192, fwdOffset: 0, facing: 3, shadowScale: 1.0, hasIdle: true },
    {
      id: 2,
      name: 'Monday & Horlicks',
      folder: 'monday-horlicks-v2',
      gx: 2,
      gz: 1,
      footprint: 2,
      canvasPx: 320,
      fwdOffset: 0.4,
      facing: 0,
      shadowScale: 2.35,
      hasIdle: false,
    },
  ];

  const units: UnitState[] = roster.map((r) => {
    const unitH = r.canvasPx / PX_PER_TILE;
    const footOffset = unitH * (0.5 - BOTTOM_PAD_PX / r.canvasPx);
    const geo = new THREE.PlaneGeometry(unitH, unitH);
    geo.translate(0, footOffset, 0);
    const staticTex = DIRS.map((d, i) => loadTex(`${r.folder}/0${i}_iso_${d}.png`));
    const stillTex: Array<THREE.Texture[] | null> = r.hasIdle
      ? [
          [0, 1, 2, 3].map((f) => loadTex(`${r.folder}/still_se_${f}.png`)),
          null,
          null,
          [0, 1, 2, 3].map((f) => loadTex(`${r.folder}/still_sw_${f}.png`)),
        ]
      : [null, null, null, null];
    const mat = new THREE.MeshBasicMaterial({
      map: staticTex[r.facing]!,
      alphaTest: 0.5,
      side: THREE.DoubleSide,
    });
    const mesh = new THREE.Mesh(geo, mat);
    const shadow = new THREE.Mesh(
      shadowGeo,
      new THREE.MeshBasicMaterial({ map: shadowTex, transparent: true, depthWrite: false }),
    );
    shadow.rotation.x = -Math.PI / 2;
    const c0 = footprintCenter(r.gx, r.gz, r.footprint);
    mesh.position.set(c0.wx, c0.topY, c0.wz);
    shadow.position.set(c0.wx, c0.topY + 0.012, c0.wz);
    scene.add(mesh, shadow);
    return {
      ...r,
      mesh,
      mat,
      shadow,
      staticTex,
      stillTex,
      staticScale2x: [null, null, null, null],
      stillScale2x: [[null, null, null, null], null, null, [null, null, null, null]],
      hop: null,
      action: null,
      squashT: 0,
      hurtT: 0,
      statusT: 0,
      statusColor: new THREE.Color(1, 1, 1),
    };
  });

  const fxGeo = new THREE.PlaneGeometry(0.52, 0.52);
  const ringGeo = new THREE.PlaneGeometry(1.38, 1.38);
  const puffGeo = new THREE.SphereGeometry(0.065, 8, 8);
  const puffMat = new THREE.MeshBasicMaterial({ color: 0xdccbb0, transparent: true, opacity: 0.72 });
  const sparkMat = new THREE.MeshBasicMaterial({ color: 0xffe073, transparent: true, opacity: 0.92 });
  const clothMat = new THREE.MeshBasicMaterial({ color: 0xd1dceb, transparent: true, opacity: 0.86 });
  const tearMat = new THREE.MeshBasicMaterial({ color: 0x73bdff, transparent: true, opacity: 0.88 });
  const hexMat = new THREE.MeshBasicMaterial({ color: 0xc074ff, transparent: true, opacity: 0.92 });
  const topMat = new THREE.MeshBasicMaterial({ map: loadTex('fx_spinning_top.png'), alphaTest: 0.5, side: THREE.DoubleSide });
  const plushMat = new THREE.MeshBasicMaterial({ map: loadTex('fx_plush.png'), alphaTest: 0.5, side: THREE.DoubleSide });
  const clockTex = loadTex('fx_clock_ring.png');
  clockTex.magFilter = THREE.LinearFilter;
  clockTex.minFilter = THREE.LinearFilter;
  const clockMat = new THREE.MeshBasicMaterial({
    map: clockTex,
    color: 0xffeb94,
    transparent: true,
    opacity: 0.92,
    depthWrite: false,
    side: THREE.DoubleSide,
  });
  const hexRingMat = new THREE.MeshBasicMaterial({
    map: clockTex,
    color: 0xd58aff,
    transparent: true,
    opacity: 0.92,
    depthWrite: false,
    side: THREE.DoubleSide,
  });

  const moteGeo = new THREE.BufferGeometry();
  const motePos = new Float32Array(28 * 3);
  const mr = lcg(777);
  for (let i = 0; i < 28; i++) {
    motePos[i * 3] = (mr() - 0.5) * 5.2;
    motePos[i * 3 + 1] = 0.35 + mr() * 2.6;
    motePos[i * 3 + 2] = (mr() - 0.5) * 5.2;
  }
  moteGeo.setAttribute('position', new THREE.BufferAttribute(motePos, 3));
  const motes = new THREE.Points(
    moteGeo,
    new THREE.PointsMaterial({ color: 0xf4dca4, size: 0.055, transparent: true, opacity: 0.5 }),
  );
  scene.add(motes);

  let selectedId = 0;
  let camStep = 0;
  let camAngle = Math.PI / 4;
  let targetCamAngle = camAngle;
  let hitStop = 0;
  let toastName = '';
  let toastT = 0;
  let lastStatus = '';

  const particles: Particle[] = [];
  const projectiles: Projectile[] = [];
  const clockRings: ClockRing[] = [];
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const spawnBurst = (
    origin: THREE.Vector3,
    count: number,
    mat: THREE.MeshBasicMaterial,
    speed: number,
    vy: number,
    maxAge: number,
    startScale: number,
  ) => {
    for (let i = 0; i < count; i++) {
      const a = (i / count) * Math.PI * 2 + 0.35;
      const mesh = new THREE.Mesh(puffGeo, mat);
      mesh.position.copy(origin);
      mesh.scale.setScalar(startScale);
      scene.add(mesh);
      particles.push({
        mesh,
        vel: new THREE.Vector3(Math.cos(a) * speed, vy, Math.sin(a) * speed),
        gravity: 2.8,
        age: 0,
        maxAge,
        startScale,
      });
    }
  };

  const spawnTearRain = (center: THREE.Vector3) => {
    const r = lcg(9182);
    for (let i = 0; i < 18; i++) {
      const mesh = new THREE.Mesh(puffGeo, tearMat);
      mesh.position.set(center.x + (r() - 0.5) * 1.45, center.y + 1.65 + r() * 1.25, center.z + (r() - 0.5) * 1.45);
      mesh.scale.set(0.45, 1.35, 0.45);
      scene.add(mesh);
      particles.push({
        mesh,
        vel: new THREE.Vector3(0, -3.4 - r() * 1.1, 0),
        gravity: 1.5,
        age: 0,
        maxAge: 0.72,
        startScale: 0.7,
      });
    }
  };

  const spawnClockRings = (center: THREE.Vector3, mat: THREE.MeshBasicMaterial = clockMat) => {
    [
      { h: 0.12, spin: 2.2, scale: 0.85, delay: 0 },
      { h: 0.85, spin: -3.1, scale: 0.68, delay: -0.08 },
    ].forEach((spec) => {
      const mesh = new THREE.Mesh(ringGeo, mat);
      mesh.rotation.x = -Math.PI / 2;
      mesh.position.set(center.x, center.y + spec.h, center.z);
      mesh.scale.setScalar(spec.scale * 0.3);
      scene.add(mesh);
      clockRings.push({
        mesh,
        age: spec.delay,
        maxAge: 1.05,
        spinSpeed: spec.spin,
        baseScale: spec.scale,
      });
    });
  };

  const spawnKopiRain = (center: THREE.Vector3) => {
    const r = lcg(2027);
    for (let i = 0; i < 22; i++) {
      const mesh = new THREE.Mesh(puffGeo, i % 3 === 0 ? sparkMat : hexMat);
      mesh.position.set(center.x + (r() - 0.5) * 1.65, center.y + 1.9 + r() * 1.2, center.z + (r() - 0.5) * 1.65);
      mesh.scale.set(0.62, 1.3, 0.62);
      scene.add(mesh);
      particles.push({
        mesh,
        vel: new THREE.Vector3((r() - 0.5) * 0.4, -3.9 - r() * 1.1, (r() - 0.5) * 0.4),
        gravity: 2.2,
        age: 0,
        maxAge: 0.72,
        startScale: 0.85,
      });
    }
  };

  const facingDir = (facing: number): THREE.Vector3 => {
    if (facing === 0) return new THREE.Vector3(0, 0, 1);
    if (facing === 1) return new THREE.Vector3(1, 0, 0);
    if (facing === 2) return new THREE.Vector3(0, 0, -1);
    return new THREE.Vector3(-1, 0, 0);
  };

  const updateSamplerForMode = () => {
    const filter = postMode === 'soft' ? THREE.LinearFilter : THREE.NearestFilter;
    const isBlend = postMode === 'soft' || postMode === 'scale2x';
    for (const u of units) {
      for (const tex of u.staticTex) {
        tex.magFilter = filter;
        tex.minFilter = filter;
        tex.needsUpdate = true;
      }
      for (const frames of u.stillTex) {
        if (!frames) continue;
        for (const tex of frames) {
          tex.magFilter = filter;
          tex.minFilter = filter;
          tex.needsUpdate = true;
        }
      }
      u.mat.transparent = isBlend;
      u.mat.alphaTest = isBlend ? 0.01 : 0.5;
      u.mat.needsUpdate = true;
    }
  };

  const setMode = (mode: PostMode) => {
    postMode = mode;
    applyRendererSize();
    updateSamplerForMode();
    cfg.onModeChange?.(mode);
    updateStatus(elapsedTime);
  };

  const rotate = (delta: number) => {
    camStep = ((camStep + delta) % 4 + 4) % 4;
    targetCamAngle += delta * (Math.PI / 2);
    updateStatus(elapsedTime);
  };

  const selectNext = () => {
    selectedId = (selectedId + 1) % units.length;
    cfg.onSelectUnit?.(selectedId);
    updateStatus(elapsedTime);
  };

  const hopUnit = (u: UnitState, nx: number, nz: number) => {
    if (nx === u.gx && nz === u.gz) return;
    if (!canPlaceUnit(u, nx, nz)) return;
    if (u.hop || u.action) return;
    const dx = nx - u.gx;
    const dz = nz - u.gz;
    u.facing = Math.abs(dx) >= Math.abs(dz) ? (dx > 0 ? 1 : 3) : dz > 0 ? 0 : 2;
    const fromC = footprintCenter(u.gx, u.gz, u.footprint);
    const toC = footprintCenter(nx, nz, u.footprint);
    u.hop = {
      from: { ...tileAt(u.gx, u.gz), wx: fromC.wx, wz: fromC.wz, topY: fromC.topY },
      to: { ...tileAt(nx, nz), wx: toC.wx, wz: toC.wz, topY: toC.topY },
      t: 0,
    };
    u.gx = nx;
    u.gz = nz;
    u.squashT = 0.45;
  };

  const moveSelected = (dx: number, dz: number) => {
    const u = units[selectedId];
    if (u) hopUnit(u, u.gx + dx, u.gz + dz);
  };

  const nearestOther = (caster: UnitState): UnitState | null => {
    let best: UnitState | null = null;
    let bestDist = Infinity;
    for (const o of units) {
      if (o.id === caster.id) continue;
      const d = unitDistance(caster, o);
      if (d < bestDist) {
        bestDist = d;
        best = o;
      }
    }
    return best;
  };

  const triggerSkill = (slot: 'basic' | 'sig' | 'spec') => {
    const caster = units[selectedId];
    if (!caster || caster.hop || caster.action) return;
    const other = nearestOther(caster);
    const cCenter = footprintCenter(caster.gx, caster.gz, caster.footprint);
    const cpos = new THREE.Vector3(cCenter.wx, cCenter.topY, cCenter.wz);
    const oCenter = other ? footprintCenter(other.gx, other.gz, other.footprint) : null;
    const tpos = oCenter
      ? new THREE.Vector3(oCenter.wx, oCenter.topY, oCenter.wz)
      : cpos.clone().add(facingDir(caster.facing).multiplyScalar(2));
    const diff = new THREE.Vector3(tpos.x - cpos.x, 0, tpos.z - cpos.z);
    const dir = diff.length() > 0.1 ? diff.normalize() : facingDir(caster.facing);

    if (slot === 'basic') {
      toastName = caster.id === 0 ? 'Blanket Snap' : caster.id === 1 ? 'Plush Swat' : 'Paw Slam';
      toastT = 1.6;
      caster.action = { kind: 'melee', t: 0, dir, struck: false };
    } else if (slot === 'sig') {
      if (caster.id === 0) {
        toastName = 'Spinning Top Toss';
        toastT = 1.8;
        const mesh = new THREE.Mesh(fxGeo, topMat);
        mesh.position.set(cpos.x, cpos.y + 0.55, cpos.z);
        mesh.scale.setScalar(0.75);
        scene.add(mesh);
        projectiles.push({
          kind: 'top',
          mesh,
          from: new THREE.Vector3(cpos.x, cpos.y + 0.55, cpos.z),
          to: new THREE.Vector3(tpos.x, tpos.y + 0.2, tpos.z),
          targetId: other?.id ?? null,
          t: 0,
          dur: 1.15,
          hitDone: false,
          lastPuffTick: -1,
        });
      } else if (caster.id === 1) {
        toastName = 'Pocket Watch Chime';
        toastT = 1.8;
        spawnClockRings(tpos);
        if (other) {
          other.statusT = 1.8;
          other.statusColor.setRGB(1.45, 1.3, 0.72);
          other.squashT = 0.6;
        }
        caster.action = { kind: 'crouch', t: 0, dir, struck: true };
      } else {
        toastName = 'Twig Hex';
        toastT = 1.8;
        const orb = new THREE.Mesh(puffGeo, hexMat);
        const start = new THREE.Vector3(cpos.x, cpos.y + 1.65, cpos.z);
        orb.position.copy(start);
        orb.scale.setScalar(2.4);
        scene.add(orb);
        projectiles.push({
          kind: 'hex',
          mesh: orb,
          from: start,
          to: new THREE.Vector3(tpos.x, tpos.y + 0.75, tpos.z),
          targetId: other?.id ?? null,
          t: 0,
          dur: 0.78,
          hitDone: false,
          lastPuffTick: -1,
        });
        caster.squashT = 0.45;
      }
    } else if (caster.id === 0) {
      toastName = 'Tear Squall';
      toastT = 1.8;
      spawnTearRain(tpos);
      if (other) {
        other.statusT = 1.8;
        other.statusColor.setRGB(0.68, 0.85, 1.45);
        other.squashT = 0.55;
      }
      caster.action = { kind: 'crouch', t: 0, dir, struck: true };
    } else if (caster.id === 1) {
      toastName = 'Plush Toss';
      toastT = 1.8;
      const mesh = new THREE.Mesh(fxGeo, plushMat);
      mesh.position.set(cpos.x, cpos.y + 0.72, cpos.z);
      mesh.scale.setScalar(0.95);
      scene.add(mesh);
      projectiles.push({
        kind: 'plush',
        mesh,
        from: new THREE.Vector3(cpos.x, cpos.y + 0.72, cpos.z),
        to: new THREE.Vector3(tpos.x, tpos.y + 0.72, tpos.z),
        targetId: other?.id ?? null,
        t: 0,
        dur: 0.92,
        hitDone: false,
        lastPuffTick: -1,
      });
      caster.squashT = 0.5;
    } else {
      toastName = 'Kopi Barrage';
      toastT = 1.9;
      spawnKopiRain(tpos);
      spawnClockRings(tpos, hexRingMat);
      if (other) {
        other.hurtT = 1;
        other.statusT = 1.8;
        other.statusColor.setRGB(1.22, 0.78, 1.48);
        other.squashT = 0.8;
      }
      caster.action = { kind: 'crouch', t: 0, dir, struck: true };
    }
    updateStatus(elapsedTime);
  };

  const updateStatus = (elapsed: number) => {
    const u = units[selectedId]!;
    const sIdx = ((u.facing - camStep) % 4 + 4) % 4;
    const anim = u.stillTex[sIdx] ? `Idle ${idleFrameIndex(elapsed, u.id) + 1}/4` : 'Breath';
    const toast = toastT > 0 && toastName ? ` · [${toastName}]` : '';
    const coord =
      u.footprint > 1
        ? `${u.gx}..${u.gx + u.footprint - 1}, ${u.gz}..${u.gz + u.footprint - 1} · ${u.footprint}×${u.footprint}`
        : `${u.gx}, ${u.gz}`;
    const nextStatus = `${u.name} (${coord}) · Facing ${DIR_LABELS[u.facing]} · Cam ${(camStep * 90 + 360) % 360}° · iso_${DIRS[sIdx]} (${anim}) · ${MODE_LABELS[postMode]}${toast}`;
    if (nextStatus !== lastStatus) {
      lastStatus = nextStatus;
      statusEl.textContent = nextStatus;
    }
  };

  const raycaster = new THREE.Raycaster();
  const pointer = new THREE.Vector2();
  const pickTile = (ev: PointerEvent | MouseEvent): TileData | null => {
    const rect = renderer.domElement.getBoundingClientRect();
    if (rect.width <= 0 || rect.height <= 0) return null;
    pointer.x = ((ev.clientX - rect.left) / rect.width) * 2 - 1;
    pointer.y = -((ev.clientY - rect.top) / rect.height) * 2 + 1;
    raycaster.setFromCamera(pointer, camera);
    const hits = raycaster.intersectObjects(tileMeshes, false);
    if (!hits.length) return null;
    const d = hits[0]!.object.userData as { gx: number; gz: number };
    return tileAt(d.gx, d.gz);
  };

  const onPointerMove = (ev: PointerEvent) => {
    const hit = pickTile(ev);
    const sel = units[selectedId];
    if (hit && sel) {
      const ax = Math.max(0, Math.min(GRID - sel.footprint, hit.gx));
      const az = Math.max(0, Math.min(GRID - sel.footprint, hit.gz));
      const fc = footprintCenter(ax, az, sel.footprint);
      hoverMat.map = sel.footprint > 1 ? hoverTex2 : hoverTex1;
      hoverCursor.scale.set(sel.footprint, sel.footprint, 1);
      hoverCursor.position.set(fc.wx, fc.topY + 0.011, fc.wz);
      hoverCursor.visible = canPlaceUnit(sel, ax, az) || (ax === sel.gx && az === sel.gz);
    } else {
      hoverCursor.visible = false;
    }
  };
  const onClick = (ev: MouseEvent) => {
    const hit = pickTile(ev);
    if (!hit) return;
    const clickedUnit = units.find((u) => unitOccupies(u, hit.gx, hit.gz));
    if (clickedUnit) {
      selectedId = clickedUnit.id;
      cfg.onSelectUnit?.(selectedId);
      updateStatus(elapsedTime);
      return;
    }
    const sel = units[selectedId];
    if (sel) {
      const tx = Math.max(0, Math.min(GRID - sel.footprint, hit.gx));
      const tz = Math.max(0, Math.min(GRID - sel.footprint, hit.gz));
      hopUnit(sel, tx, tz);
    }
  };

  const onKeyDown = (ev: KeyboardEvent) => {
    const tag = (ev.target as HTMLElement | null)?.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
    const k = ev.key.toLowerCase();
    if (k === 'q') rotate(-1);
    else if (k === 'e') rotate(1);
    else if (k === 'tab' && mount.contains(document.activeElement)) {
      ev.preventDefault();
      selectNext();
    } else if (k === 'w' || k === 'arrowup') {
      ev.preventDefault();
      moveSelected(0, -1);
    } else if (k === 's' || k === 'arrowdown') {
      ev.preventDefault();
      moveSelected(0, 1);
    } else if (k === 'a' || k === 'arrowleft') {
      ev.preventDefault();
      moveSelected(-1, 0);
    } else if (k === 'd' || k === 'arrowright') {
      ev.preventDefault();
      moveSelected(1, 0);
    } else if (k === ' ' || k === 'z') {
      ev.preventDefault();
      triggerSkill('basic');
    } else if (k === 'x') {
      triggerSkill('sig');
    } else if (k === 'c') {
      triggerSkill('spec');
    } else if (k === '1') setMode('raw');
    else if (k === '2') setMode('pixelated');
    else if (k === '3') setMode('soft');
    else if (k === '4') setMode('scale2x');
    else if (k === 'p') setMode(MODE_ORDER[(MODE_ORDER.indexOf(postMode) + 1) % MODE_ORDER.length]!);
  };

  renderer.domElement.addEventListener('pointermove', onPointerMove);
  renderer.domElement.addEventListener('click', onClick);
  window.addEventListener('keydown', onKeyDown);

  const resizeObserver = new ResizeObserver(applyRendererSize);
  resizeObserver.observe(canvasHost);

  let lastMs = performance.now();
  let elapsedTime = 0;
  let rafId: number | null = null;
  let disposed = false;
  let inView = true;

  const tick = () => {
    if (disposed || document.hidden || !inView) {
      rafId = null;
      return;
    }
    const nowMs = performance.now();
    const rawDt = Math.min((nowMs - lastMs) / 1000, 0.05);
    lastMs = nowMs;
    elapsedTime += rawDt;
    const elapsed = elapsedTime;
    if (toastT > 0) toastT = Math.max(0, toastT - rawDt);

    camAngle = reduceMotion
      ? targetCamAngle
      : THREE.MathUtils.lerp(camAngle, targetCamAngle, Math.min(1, rawDt * 8));
    camera.position.set(
      Math.cos(CAM_ELEV) * Math.sin(camAngle) * CAM_DIST,
      0.55 + Math.sin(CAM_ELEV) * CAM_DIST,
      Math.cos(CAM_ELEV) * Math.cos(camAngle) * CAM_DIST,
    );
    camera.lookAt(0, 0.55, 0);

    if (hitStop > 0) {
      hitStop = Math.max(0, hitStop - rawDt);
    } else {
      const dt = rawDt;
      for (const u of units) {
        const sIdx = ((u.facing - camStep) % 4 + 4) % 4;
        const stillFrames = u.stillTex[sIdx];
        const usingStill = stillFrames !== null;
        const home = footprintCenter(u.gx, u.gz, u.footprint);
        const base = new THREE.Vector3(home.wx, home.topY, home.wz);
        let arc = 0;
        const lunge = new THREE.Vector3();
        let sx = 1;
        let sy = 1;
        let tilt = 0;

        if (u.hop) {
          u.hop.t = Math.min(1, u.hop.t + dt * 3.4);
          const p = u.hop.t;
          base.set(
            THREE.MathUtils.lerp(u.hop.from.wx, u.hop.to.wx, p),
            THREE.MathUtils.lerp(u.hop.from.topY, u.hop.to.topY, p),
            THREE.MathUtils.lerp(u.hop.from.wz, u.hop.to.wz, p),
          );
          arc = Math.sin(p * Math.PI) * 0.58;
          if (!reduceMotion) {
            sy = 1 + Math.sin(p * Math.PI) * 0.14;
            sx = 1 / Math.sqrt(sy);
            tilt = Math.sin(p * Math.PI * 2) * 0.1;
          }
          u.mesh.position.set(base.x, base.y + arc, base.z);
          if (p >= 1) {
            const landPos = new THREE.Vector3(u.hop.to.wx, u.hop.to.topY + 0.06, u.hop.to.wz);
            u.hop = null;
            u.squashT = 1;
            spawnBurst(landPos, 5, puffMat, 0.85, 0.65, 0.38, 0.75);
          }
        } else if (u.action) {
          const speed = u.action.kind === 'crouch' ? 1.7 : 2.4;
          u.action.t = Math.min(1, u.action.t + dt * speed);
          const p = u.action.t;
          if (u.action.kind === 'crouch') {
            const w = Math.sin(p * Math.PI);
            sy = 1 - w * 0.14;
            sx = 1 + w * 0.12;
            u.mesh.position.copy(base);
          } else if (p < 0.34) {
            const k = p / 0.34;
            lunge.copy(u.action.dir).multiplyScalar(-0.22 * k);
            sy = 1 - 0.12 * k;
            sx = 1 + 0.1 * k;
            tilt = -0.15 * k;
            u.mesh.position.copy(base).add(lunge);
          } else if (p < 0.58) {
            const k = (p - 0.34) / 0.24;
            lunge.copy(u.action.dir).multiplyScalar(-0.22 + 0.68 * k);
            sy = 0.88 + 0.2 * k;
            sx = 1.1 - 0.16 * k;
            tilt = -0.15 + 0.36 * k;
            u.mesh.position.copy(base).add(lunge);
            if (!u.action.struck && p >= 0.45) {
              u.action.struck = true;
              const reach = u.footprint > 1 ? 1.1 : 0.58;
              const impact = base.clone().addScaledVector(u.action.dir, reach).add(new THREE.Vector3(0, u.footprint > 1 ? 0.5 : 0.72, 0));
              spawnBurst(impact, u.footprint > 1 ? 12 : 7, u.id === 0 ? clothMat : u.id === 2 ? hexMat : sparkMat, u.footprint > 1 ? 2.8 : 2.2, 1.8, 0.36, u.footprint > 1 ? 1.25 : 0.9);
              if (u.footprint > 1) spawnClockRings(base.clone().addScaledVector(u.action.dir, 0.8), hexRingMat);
              const target = units.find((o) => o.id !== u.id && unitDistance(o, u) <= 2.8);
              if (target) {
                target.hurtT = 1;
                target.squashT = 0.8;
                const oc = footprintCenter(target.gx, target.gz, target.footprint);
                spawnBurst(new THREE.Vector3(oc.wx, oc.topY + 0.75, oc.wz), 8, sparkMat, 2.2, 1.8, 0.32, 0.9);
                hitStop = 0.055;
              }
            }
          } else {
            const ease = 1 - (p - 0.58) / 0.42;
            lunge.copy(u.action.dir).multiplyScalar(0.46 * ease);
            sy = 1 + 0.08 * ease;
            sx = 1 - 0.06 * ease;
            tilt = 0.21 * ease;
            u.mesh.position.copy(base).add(lunge);
          }
          if (p >= 1) {
            u.action = null;
            u.squashT = 0.55;
          }
        } else {
          if (!reduceMotion) {
            const amp = usingStill ? 0.008 : 0.026;
            const breath = Math.sin(elapsed * 3.1 + u.id * 1.4);
            sy = 1 + breath * amp;
            sx = 1 - breath * amp * 0.55;
          }
          u.mesh.position.copy(base);
        }

        if (u.squashT > 0) {
          u.squashT = Math.max(0, u.squashT - dt * 4.2);
          const sq = Math.sin(u.squashT * Math.PI) * 0.16;
          sy *= 1 - sq;
          sx *= 1 + sq * 0.9;
        }

        u.mat.color.setRGB(1, 1, 1);
        if (u.statusT > 0) {
          u.statusT = Math.max(0, u.statusT - dt);
          const k = Math.min(1, u.statusT / 1.8) * 0.75;
          u.mat.color.setRGB(
            1 + (u.statusColor.r - 1) * k,
            1 + (u.statusColor.g - 1) * k,
            1 + (u.statusColor.b - 1) * k,
          );
        }
        if (u.hurtT > 0) {
          u.hurtT = Math.max(0, u.hurtT - dt * 2.8);
          const rattle = Math.sin(u.hurtT * 58) * 0.11 * u.hurtT;
          u.mesh.position.x += rattle;
          u.mesh.position.z -= rattle * 0.5;
          tilt += rattle * 1.3;
          const f = Math.min(1, u.hurtT * 1.6);
          u.mat.color.setRGB(1 + 1.35 * f, 1 + 0.55 * f, 1 + 0.55 * f);
        }

        const yaw = Math.atan2(camera.position.x - u.mesh.position.x, camera.position.z - u.mesh.position.z);
        if (u.fwdOffset > 0) {
          u.mesh.position.x += Math.sin(yaw) * u.fwdOffset;
          u.mesh.position.z += Math.cos(yaw) * u.fwdOffset;
        }
        u.mesh.rotation.set(0, yaw, tilt, 'YXZ');
        u.mesh.scale.set(sx, sy, 1);

        const fIdx = reduceMotion ? 0 : idleFrameIndex(elapsed, u.id);
        let tex: THREE.Texture = usingStill && u.hurtT <= 0 ? stillFrames[fIdx]! : u.staticTex[sIdx]!;
        if (postMode === 'scale2x') {
          if (usingStill && u.hurtT <= 0) {
            const cache = u.stillScale2x[sIdx]!;
            if (!cache[fIdx]) cache[fIdx] = buildScale2xTexture(stillFrames[fIdx]!);
            if (cache[fIdx]) tex = cache[fIdx]!;
          } else {
            if (!u.staticScale2x[sIdx]) u.staticScale2x[sIdx] = buildScale2xTexture(u.staticTex[sIdx]!);
            if (u.staticScale2x[sIdx]) tex = u.staticScale2x[sIdx]!;
          }
        }
        if (u.mat.map !== tex) {
          u.mat.map = tex;
          u.mat.needsUpdate = true;
        }

        u.shadow.position.set(base.x + lunge.x, base.y + 0.012, base.z + lunge.z);
        const sScale = (1 - arc * 0.45) * u.shadowScale * sx;
        u.shadow.scale.set(sScale, sScale, 1);
        if (u.id === selectedId) {
          selectMat.map = u.footprint > 1 ? selectTex2 : selectTex1;
          selectRing.scale.set(u.footprint, u.footprint, 1);
          selectRing.position.set(base.x, base.y + 0.008, base.z);
        }
      }

      for (let i = particles.length - 1; i >= 0; i--) {
        const p = particles[i]!;
        p.age += dt;
        if (p.age >= p.maxAge) {
          scene.remove(p.mesh);
          particles.splice(i, 1);
          continue;
        }
        p.mesh.position.addScaledVector(p.vel, dt);
        p.vel.y -= p.gravity * dt;
        p.vel.x *= 0.94;
        p.vel.z *= 0.94;
        p.mesh.scale.setScalar(Math.max(0.05, p.startScale * (1 - p.age / p.maxAge)));
      }

      for (let i = projectiles.length - 1; i >= 0; i--) {
        const pr = projectiles[i]!;
        pr.t += dt / pr.dur;
        if (pr.t >= 1) {
          scene.remove(pr.mesh);
          projectiles.splice(i, 1);
          continue;
        }
        const pos = new THREE.Vector3();
        let spin = 0;
        let sc = 0.85;
        if (pr.kind === 'top') {
          if (pr.t < 0.42) {
            const k = pr.t / 0.42;
            pos.lerpVectors(pr.from, pr.to, k);
            pos.y += Math.sin(k * Math.PI) * 0.95;
            spin = k * 14;
            sc = 0.72;
          } else {
            if (!pr.hitDone) {
              pr.hitDone = true;
              spawnBurst(pr.to.clone().add(new THREE.Vector3(0, 0.35, 0)), 8, sparkMat, 2.0, 1.5, 0.3, 0.8);
              const t = units.find((u) => u.id === pr.targetId);
              if (t) {
                t.hurtT = 0.85;
                t.squashT = 0.75;
                hitStop = 0.045;
              }
            }
            const k = (pr.t - 0.42) / 0.58;
            const ang = k * Math.PI * 6;
            const r = 0.34 * (1 - k * 0.5);
            pos.set(pr.to.x + Math.cos(ang) * r, pr.to.y - 0.14, pr.to.z + Math.sin(ang) * r);
            spin = Math.sin(pr.t * 36) * 0.25;
            sc = 0.72 * (1 - k * 0.25);
            const tickN = Math.floor(k * 16);
            if (tickN !== pr.lastPuffTick) {
              pr.lastPuffTick = tickN;
              spawnBurst(pos, 1, puffMat, 0.45, 0.35, 0.24, 0.45);
            }
          }
        } else if (pr.kind === 'hex') {
          pos.lerpVectors(pr.from, pr.to, pr.t);
          pos.y += Math.sin(pr.t * Math.PI) * 0.6;
          spin = pr.t * 10;
          sc = 2.0 + Math.sin(pr.t * Math.PI) * 0.9;
          const tickN = Math.floor(pr.t * 12);
          if (tickN !== pr.lastPuffTick) {
            pr.lastPuffTick = tickN;
            spawnBurst(pos, 1, hexMat, 0.4, 0.25, 0.24, 0.6);
          }
          if (!pr.hitDone && pr.t >= 0.92) {
            pr.hitDone = true;
            spawnBurst(pr.to, 12, hexMat, 2.5, 2.0, 0.38, 1.0);
            spawnClockRings(new THREE.Vector3(pr.to.x, pr.to.y - 0.65, pr.to.z), hexRingMat);
            const t = units.find((u) => u.id === pr.targetId);
            if (t) {
              t.hurtT = 1;
              t.statusT = 1.8;
              t.statusColor.setRGB(1.25, 0.72, 1.5);
              t.squashT = 0.8;
              hitStop = 0.055;
            }
          }
        } else if (pr.t < 0.5) {
          const k = pr.t / 0.5;
          pos.lerpVectors(pr.from, pr.to, k);
          pos.y += Math.sin(k * Math.PI) * 0.85;
          spin = -k * Math.PI * 4;
          sc = 0.95;
        } else {
          if (!pr.hitDone) {
            pr.hitDone = true;
            spawnBurst(pr.to, 9, sparkMat, 2.3, 1.9, 0.34, 0.85);
            const t = units.find((u) => u.id === pr.targetId);
            if (t) {
              t.hurtT = 1;
              t.squashT = 0.8;
              hitStop = 0.055;
            }
          }
          const k = (pr.t - 0.5) / 0.5;
          pos.lerpVectors(pr.to, pr.from, k);
          pos.y += Math.sin(k * Math.PI) * 0.72;
          spin = -pr.t * Math.PI * 4;
          sc = 0.95;
        }
        pr.mesh.position.copy(pos);
        const yaw = Math.atan2(camera.position.x - pos.x, camera.position.z - pos.z);
        pr.mesh.rotation.set(0, yaw, spin, 'YXZ');
        pr.mesh.scale.setScalar(sc);
      }

      for (let i = clockRings.length - 1; i >= 0; i--) {
        const cr = clockRings[i]!;
        cr.age += dt;
        if (cr.age < 0) continue;
        if (cr.age >= cr.maxAge) {
          scene.remove(cr.mesh);
          clockRings.splice(i, 1);
          continue;
        }
        const k = cr.age / cr.maxAge;
        cr.mesh.rotation.z = cr.age * cr.spinSpeed;
        cr.mesh.scale.setScalar(Math.max(0.05, cr.baseScale * (0.35 + Math.sin(k * Math.PI * 0.65) * 0.95)));
      }
    }

    if (!reduceMotion) motes.rotation.y = elapsed * 0.05;
    updateStatus(elapsed);
    renderer.render(scene, camera);
    rafId = requestAnimationFrame(tick);
  };

  const ensureLoop = () => {
    if (!disposed && !document.hidden && inView && rafId === null) {
      lastMs = performance.now();
      rafId = requestAnimationFrame(tick);
    }
  };

  const onVisibility = () => ensureLoop();
  document.addEventListener('visibilitychange', onVisibility);
  const io = new IntersectionObserver(
    (entries) => {
      inView = entries.some((e) => e.isIntersecting);
      ensureLoop();
    },
    { threshold: 0.05 },
  );
  io.observe(mount);

  cfg.onSelectUnit?.(selectedId);
  cfg.onModeChange?.(postMode);
  ensureLoop();

  return {
    rotate,
    selectNext,
    triggerSkill,
    setMode,
    cycleMode: () => setMode(MODE_ORDER[(MODE_ORDER.indexOf(postMode) + 1) % MODE_ORDER.length]!),
    moveSelected,
    dispose: () => {
      disposed = true;
      if (rafId !== null) cancelAnimationFrame(rafId);
      io.disconnect();
      resizeObserver.disconnect();
      document.removeEventListener('visibilitychange', onVisibility);
      window.removeEventListener('keydown', onKeyDown);
      renderer.domElement.removeEventListener('pointermove', onPointerMove);
      renderer.domElement.removeEventListener('click', onClick);
      scene.traverse((obj) => {
        if (obj instanceof THREE.Mesh || obj instanceof THREE.Points) {
          obj.geometry.dispose();
        }
      });
      for (const tex of [mossTop, stoneTop, cliffSide, shadowTex, clockTex, hoverTex1, hoverTex2, selectTex1, selectTex2]) tex.dispose();
      for (const mat of [sideMat, stoneMat, mossMat, puffMat, sparkMat, clothMat, tearMat, hexMat, topMat, plushMat, clockMat, hexRingMat]) {
        mat.dispose();
      }
      for (const u of units) {
        for (const tex of u.staticTex) tex.dispose();
        for (const tex of u.staticScale2x) tex?.dispose();
        for (const frames of u.stillTex) {
          if (frames) for (const tex of frames) tex.dispose();
        }
        for (const frames of u.stillScale2x) {
          if (frames) for (const tex of frames) tex?.dispose();
        }
        u.mat.dispose();
        (u.shadow.material as THREE.Material).dispose();
      }
      (hoverCursor.material as THREE.Material).dispose();
      (selectRing.material as THREE.Material).dispose();
      (motes.material as THREE.Material).dispose();
      renderer.dispose();
      renderer.domElement.remove();
    },
  };
}
