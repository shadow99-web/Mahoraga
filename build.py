"""Builds index.html for the avatar decoration site, with the manifest inlined."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
items = json.load(open(os.path.join(ROOT, "assets", "deco.json")))
manifest = json.dumps(items, separators=(",", ":"))

HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Avatar Decorations</title>
<meta name="description" content="Pick a decoration, drop in your avatar and download it. Free, no Nitro.">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='42' fill='%237c5cff'/></svg>">
<style>
:root{
  --bg:#0d0b14; --bg2:#14111f; --panel:#191527; --panel2:#211b33; --line:#2c2440;
  --text:#efeaff; --muted:#a79fc4; --dim:#7c7396; --accent:#8b5cf6; --accent2:#c4b5fd;
  --radius:16px;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{
  background:
    radial-gradient(900px 500px at 12% -10%, #2a1c4d 0%, transparent 60%),
    radial-gradient(700px 500px at 100% 0%, #1b2a4d 0%, transparent 55%),
    var(--bg);
  color:var(--text); font:15px/1.5 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  min-height:100vh;
}
a{color:var(--accent2)}
header{max-width:1180px;margin:0 auto;padding:34px 22px 8px}
h1{font-size:clamp(26px,4vw,38px);letter-spacing:-.02em;margin:0 0 8px;font-weight:800}
h1 span{background:linear-gradient(92deg,#c4b5fd,#8b5cf6 45%,#38bdf8);-webkit-background-clip:text;background-clip:text;color:transparent}
header p{margin:0;color:var(--muted);max-width:64ch}
header .count{color:var(--dim);font-size:13px;margin-top:10px}

main{max-width:1180px;margin:0 auto;padding:18px 22px 60px;display:grid;grid-template-columns:minmax(300px,380px) 1fr;gap:24px;align-items:start}
@media (max-width:900px){ main{grid-template-columns:1fr} .stage{position:static !important} }

/* ── the stage ── */
.stage{position:sticky;top:18px;background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:20px}
.preview{position:relative;width:100%;aspect-ratio:1/1;max-width:300px;margin:0 auto 6px;
  display:grid;place-items:center}
.preview canvas{width:100%;height:100%;display:block;border-radius:18px;
  box-shadow:0 0 0 1px rgba(255,255,255,.06), 0 26px 60px -30px #000}
.preview.drag{outline:2px dashed var(--accent);outline-offset:8px;border-radius:22px}
.hint{text-align:center;color:var(--dim);font-size:12.5px;margin:2px 0 14px}
.controls{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}
.btn{appearance:none;border:1px solid var(--line);background:var(--panel2);color:var(--text);
  padding:10px 14px;border-radius:11px;font:inherit;font-size:13.5px;cursor:pointer;transition:.18s}
.btn:hover{border-color:var(--accent);transform:translateY(-1px)}
.btn.primary{background:linear-gradient(180deg,#9d7bff,#7c3aed);border-color:#7c3aed;color:#fff;font-weight:650}
.btn.primary:hover{box-shadow:0 14px 30px -16px #8b5cf6}
.btn:disabled{opacity:.45;cursor:not-allowed;transform:none}
.check{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--muted);
  margin:4px 0 12px;cursor:pointer;user-select:none}
.check input{accent-color:var(--accent);width:15px;height:15px;cursor:pointer}
.check .sub{color:var(--dim);font-size:11.5px}
.field .sub{color:var(--dim);font-size:11.5px;margin-top:4px}
.field{margin:12px 0}
.field label{display:flex;justify-content:space-between;font-size:12.5px;color:var(--muted);margin-bottom:6px}
.field output{color:var(--accent2);font-variant-numeric:tabular-nums}
input[type=range]{width:100%;accent-color:var(--accent)}

/* ── the picker ── */
.picker{min-width:0}
.search{position:relative;margin-bottom:14px}
.search input{width:100%;height:46px;border-radius:999px;border:1px solid var(--line);background:var(--panel);
  color:var(--text);padding:0 44px 0 42px;font:inherit;font-size:14.5px;transition:.2s}
.search input:focus{outline:none;border-color:var(--accent);box-shadow:0 0 0 4px rgba(139,92,246,.18)}
.search svg{position:absolute;left:15px;top:50%;transform:translateY(-50%);width:16px;height:16px;
  stroke:var(--muted);fill:none;stroke-width:2}
.search .x{position:absolute;right:12px;top:50%;transform:translateY(-50%);border:0;background:transparent;
  color:var(--muted);font-size:18px;cursor:pointer;padding:4px 8px;border-radius:8px;display:none}
.search.has .x{display:block}
.search .x:hover{color:var(--text)}
.count-row{color:var(--dim);font-size:12.5px;margin-bottom:10px}

.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:10px}
.tile{position:relative;aspect-ratio:1/1;border-radius:14px;border:1px solid var(--line);
  background:radial-gradient(circle at 50% 45%, #2a2340, var(--panel));cursor:pointer;padding:6px;
  display:grid;place-items:center;transition:transform .18s, border-color .18s, background .18s}
.tile img{width:100%;height:100%;object-fit:contain;pointer-events:none;display:block}
.tile:hover{transform:translateY(-3px);border-color:var(--accent)}
.tile.on{border-color:var(--accent);box-shadow:0 0 0 2px rgba(139,92,246,.45), 0 16px 30px -18px #8b5cf6;
  background:radial-gradient(circle at 50% 45%, #362a5c, var(--panel))}
.tile .name{position:absolute;left:6px;right:6px;bottom:5px;font-size:10px;color:var(--dim);
  text-align:center;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;opacity:0;transition:.15s;
  text-shadow:0 1px 3px #000}
.tile:hover .name,.tile.on .name{opacity:1}
.tile.none{font-size:12px;color:var(--muted);text-align:center;padding:4px}
.tile .anim{position:absolute;top:6px;right:7px;font-size:9px;line-height:1;color:#c4b5fd;
  background:rgba(20,16,32,.72);border:1px solid rgba(139,92,246,.5);border-radius:6px;
  padding:2px 4px;opacity:.75}
.tile:hover .anim,.tile.on .anim{opacity:1}
.empty{color:var(--dim);padding:30px 6px;text-align:center}
footer{max-width:1180px;margin:0 auto;padding:0 22px 50px;color:var(--dim);font-size:12.5px}
@media (prefers-reduced-motion: reduce){ *{transition:none !important} }
</style>
</head>
<body>
<header>
  <h1>Avatar <span>Decorations</span></h1>
  <p>Pick a decoration, drop in your avatar, download it. Everything happens in your browser —
     the picture never leaves this page.</p>
  <div class="count" id="count"></div>
</header>

<main>
  <section class="stage">
    <div class="preview" id="preview">
      <canvas id="canvas" width="576" height="576" aria-label="Preview"></canvas>
    </div>
    <div class="hint">Click the circle to upload an avatar, or drop an image on it — a GIF stays animated</div>
    <div class="controls">
      <button class="btn primary" id="upload">Upload avatar</button>
      <button class="btn" id="random">Random</button>
      <button class="btn" id="clear">No decoration</button>
    </div>
    <div class="field">
      <label>Decoration size <output id="dsOut">100%</output></label>
      <input type="range" id="dsize" min="60" max="140" value="100">
    </div>
    <div class="field">
      <label>Avatar zoom <output id="azOut">1.00×</output></label>
      <input type="range" id="azoom" min="100" max="220" value="100">
    </div>
    <div class="field">
      <label>Fit inside Discord's circle <output id="fitOut">50%</output></label>
      <input type="range" id="fit" min="0" max="100" value="50">
      <div class="sub">100% keeps every pixel inside the circle · 0% fills the square and the corners go</div>
    </div>
    <label class="check"><input type="checkbox" id="round"> Round the corners off</label>
    <div class="controls">
      <button class="btn primary" id="download">Download PNG</button>
      <button class="btn" id="downloadJpg">Download JPG</button>
    </div>
    <div class="hint" id="gifnote" hidden>Animated — the download keeps every frame, JPG saves the frame you see.</div>
    <input type="file" id="file" accept="image/*,.gif" hidden>
  </section>

  <section class="picker">
    <div class="search" id="search">
      <svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg>
      <input id="q" type="search" placeholder="Search decorations…" autocomplete="off" aria-label="Search decorations">
      <button class="x" id="qx" type="button" aria-label="Clear">×</button>
    </div>
    <div class="count-row" id="shown"></div>
    <div class="grid" id="grid"></div>
    <div class="empty" id="empty" hidden>Nothing matches that.</div>
  </section>
</main>

<footer>Decorations: Discord's Nitro avatar decorations, collected by you. This page runs entirely in your browser. · build __BUILD__</footer>

<script src="assets/vendor/omggif.js"></script>
<script src="assets/vendor/gifenc.js"></script>
<script>
const DECO = __MANIFEST__;

const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');
const grid = document.getElementById('grid');
const q = document.getElementById('q');
const searchBox = document.getElementById('search');
const shown = document.getElementById('shown');
const empty = document.getElementById('empty');
const dsize = document.getElementById('dsize');
const azoom = document.getElementById('azoom');

const state = {
  deco: null,          // {n, f, img}
  avatar: null,        // Image, when the avatar is a still picture
  gif: null,           // {w, h, frames: [{canvas, delay}]}, when it is animated
  zoom: 1,
  scale: 1,
  round: false,         // optional: clip the corners off the finished picture
  fitPct: 50,           // halfway: the avatar stays big, only the tips of the art are trimmed
  frame: 0,
};

// the avatar circle is this much of the canvas; the decoration fills the canvas
const AVATAR_RATIO = 240 / 288;
// How far the decoration reaches from the centre, in 288-space. Measured once per
// decoration and cached: the fit only has to shrink as much as this one needs.
const reachCache = new Map();
function decoReach(item, deco) {
  if (item && reachCache.has(item.f)) return reachCache.get(item.f);
  let reach = 203.6;                       // the corner of the square, if all else fails
  try {
    const c = document.createElement('canvas');
    c.width = c.height = 288;
    const x = c.getContext('2d');
    const sources = [];
    if (deco.anim && deco.anim.frames.length) {
      const n = deco.anim.frames.length;
      for (let i = 0; i < n; i += Math.max(1, Math.floor(n / 8))) sources.push(deco.anim.frames[i].canvas);
    } else if (deco.img && deco.img.complete && deco.img.naturalWidth) {
      sources.push(deco.img);
    }
    let max = 0;
    for (const src of sources) {
      x.clearRect(0, 0, 288, 288);
      x.drawImage(src, 0, 0, 288, 288);
      const d = x.getImageData(0, 0, 288, 288).data;
      for (let y = 0; y < 288; y++) {
        for (let xx = 0; xx < 288; xx++) {
          if (d[(y * 288 + xx) * 4 + 3] > 20) {
            const r = Math.hypot(xx - 143.5, y - 143.5);
            if (r > max) max = r;
          }
        }
      }
    }
    if (max > 0) reach = max;
  } catch (err) { /* keep the square-corner default */ }
  if (item) reachCache.set(item.f, reach);
  return reach;
}

/* ── the placeholder avatar: a soft gradient with a face ── */
function placeholder(size) {
  const c = document.createElement('canvas');
  c.width = c.height = size;
  const x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, size, size);
  g.addColorStop(0, '#8b5cf6');
  g.addColorStop(1, '#22d3ee');
  x.fillStyle = g;
  x.fillRect(0, 0, size, size);
  x.fillStyle = 'rgba(255,255,255,.92)';
  x.beginPath(); x.arc(size * .37, size * .40, size * .055, 0, Math.PI * 2); x.fill();
  x.beginPath(); x.arc(size * .63, size * .40, size * .055, 0, Math.PI * 2); x.fill();
  x.lineWidth = size * .045; x.strokeStyle = 'rgba(255,255,255,.92)'; x.lineCap = 'round';
  x.beginPath(); x.arc(size * .5, size * .52, size * .18, .18 * Math.PI, .82 * Math.PI); x.stroke();
  return c;
}
let placeholderImg = null;
function placeholderImage() {
  if (!placeholderImg) {
    placeholderImg = new Image();
    placeholderImg.src = placeholder(576).toDataURL('image/png');
  }
  return placeholderImg;
}

/* ── animated avatars: a GIF is decoded to frames, composed, and re-encoded ── */
function decodeGif(buffer) {
  const reader = new GifReader(new Uint8Array(buffer));
  const w = reader.width, h = reader.height;
  const scale = Math.min(1, 512 / Math.max(w, h));
  const cw = Math.max(1, Math.round(w * scale)), ch = Math.max(1, Math.round(h * scale));
  const base = new Uint8ClampedArray(w * h * 4);
  const frames = [];
  let lastRect = null, lastDisposal = 0, saved = null;

  const clearRect = rect => {
    for (let y = rect.y; y < rect.y + rect.h; y++) {
      for (let x = rect.x; x < rect.x + rect.w; x++) {
        const i = (y * w + x) * 4;
        base[i] = base[i + 1] = base[i + 2] = base[i + 3] = 0;
      }
    }
  };

  for (let i = 0; i < reader.numFrames(); i++) {
    const info = reader.frameInfo(i);
    if (i > 0) {
      if (lastDisposal === 2 && lastRect) clearRect(lastRect);
      else if (lastDisposal === 3 && saved) base.set(saved);
    }
    if (info.disposal === 3) saved = base.slice();

    const tmp = new Uint8ClampedArray(w * h * 4);
    reader.decodeAndBlitFrameRGBA(i, tmp);
    for (let y = info.y; y < info.y + info.height; y++) {
      const start = (y * w + info.x) * 4;
      const len = info.width * 4;
      base.set(tmp.subarray(start, start + len), start);
    }

    // a 1000px gif would be 4 MB of pixels per frame; the avatar is drawn at 240, so
    // anything past 512 is shrunk on the way in
    const c = document.createElement('canvas');
    c.width = cw; c.height = ch;
    const cx = c.getContext('2d');
    if (scale < 1) {
      const full = document.createElement('canvas');
      full.width = w; full.height = h;
      full.getContext('2d').putImageData(new ImageData(base.slice(), w, h), 0, 0);
      cx.imageSmoothingQuality = 'high';
      cx.drawImage(full, 0, 0, cw, ch);
    } else {
      cx.putImageData(new ImageData(base.slice(), w, h), 0, 0);
    }
    frames.push({ canvas: c, delay: Math.max(20, (info.delay || 10) * 10) });   // omggif gives hundredths

    lastRect = { x: info.x, y: info.y, w: info.width, h: info.height };
    lastDisposal = info.disposal;
  }
  return { w: cw, h: ch, frames };
}

/* a very long gif is thinned to MAX_FRAMES, keeping the delays of the frames it drops */
function thinFrames(gif) {
  if (!gif || gif.frames.length <= MAX_FRAMES) return gif;
  const step = Math.ceil(gif.frames.length / MAX_FRAMES);
  const frames = [];
  for (let i = 0; i < gif.frames.length; i += step) {
    let delay = 0;
    for (let j = i; j < Math.min(i + step, gif.frames.length); j++) delay += gif.frames[j].delay;
    frames.push({ canvas: gif.frames[i].canvas, delay });
  }
  return { w: gif.w, h: gif.h, frames };
}

/* ── drawing ──
   Both halves can be animated: the avatar (a GIF the user uploaded) and the
   decoration (an animated GIF from assets/deco-anim). Frame `k` of each is drawn
   together, so the preview and the download stay in step. */
function avatarSource(k) {
  if (state.gif) {
    const f = state.gif.frames[k % state.gif.frames.length];
    return { img: f.canvas, w: state.gif.w, h: state.gif.h };
  }
  const img = state.avatar || placeholderImage();
  const w = img.naturalWidth || img.width, h = img.naturalHeight || img.height;
  if (!w || !h) return null;
  return { img, w, h };
}

function decoSource(k) {
  const d = state.deco;
  if (!d) return null;
  if (d.anim && d.anim.frames.length) return d.anim.frames[k % d.anim.frames.length].canvas;
  if (d.img && d.img.complete && d.img.naturalWidth) return d.img;
  return null;
}

function draw(size, k = 0) {
  const s = avatarSource(k);
  if (!s) return null;
  const c = document.createElement('canvas');
  c.width = c.height = size;
  const x = c.getContext('2d');

  // Discord crops an uploaded avatar to the circle inside the square, so anything in
  // the corners is lost. With `fit` on, the whole composition is scaled down by 1/√2
  // first: the decoration's square corners then sit exactly on that circle and nothing
  // is cut. Off, the art fills the square and the corners go.
  const reach = state.deco ? decoReach(state.deco, state.deco) : 0;
  const auto = reach ? Math.min(1, (size / 2) / (reach * (size / 288) * state.scale)) : 1;
  const inner = size * (1 - (1 - auto) * (state.fitPct / 100));

  // The avatar sits in a smaller circle than the canvas and the decoration fills
  // the canvas - 240 of 288, the way Discord lays them out. That leaves room for
  // the decoration to ring the avatar instead of being buried under it.
  const box = inner * AVATAR_RATIO;
  x.save();
  x.beginPath();
  x.arc(size / 2, size / 2, box / 2, 0, Math.PI * 2);
  x.clip();
  const base = Math.max(box / s.w, box / s.h) * state.zoom;
  const w = s.w * base, h = s.h * base;
  x.imageSmoothingQuality = 'high';
  x.drawImage(s.img, (size - w) / 2, (size - h) / 2, w, h);
  x.restore();

  const deco = decoSource(k);
  if (deco) {
    const d = inner * state.scale;
    const off = (size - d) / 2;
    x.imageSmoothingQuality = 'high';
    x.drawImage(deco, off, off, d, d);
  }

  // Off by default: decorations are drawn over a 240 avatar on a 288 canvas and are
  // meant to reach past the circle (shy_in_love's hearts sit in the corners). Clipping
  // them makes the art look cut, so this is only a switch for anyone who wants a
  // plain round picture.
  if (state.round) {
    x.globalCompositeOperation = 'destination-in';
    x.beginPath();
    x.arc(size / 2, size / 2, size / 2, 0, Math.PI * 2);
    x.fill();
    x.globalCompositeOperation = 'source-over';
  }
  return c;
}

function render(k = 0) {
  state.frame = k;
  const out = draw(canvas.width, k);
  if (!out) return;
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.drawImage(out, 0, 0);
  if (state.fitPct > 0) {
    // where Discord will cut the picture when it becomes a profile picture
    ctx.save();
    ctx.strokeStyle = 'rgba(196,181,253,.55)';
    ctx.setLineDash([12, 14]);
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.arc(canvas.width / 2, canvas.height / 2, canvas.width / 2 - 3, 0, Math.PI * 2);
    ctx.stroke();
    ctx.restore();
  }
}

/* how many frames the pair has, and how long frame k lasts */
function frameCount() {
  const a = state.gif ? state.gif.frames.length : 1;
  const d = state.deco && state.deco.anim ? state.deco.anim.frames.length : 1;
  return Math.max(a, d);
}
function animating() { return frameCount() > 1; }
function frameDelay(k) {
  if (state.deco && state.deco.anim) {
    const f = state.deco.anim.frames[k % state.deco.anim.frames.length];
    return f.delay;
  }
  if (state.gif) return state.gif.frames[k % state.gif.frames.length].delay;
  return 80;
}

/* the preview plays what the download will be */
let animTimer = null;
function stopAnim() {
  if (animTimer) { clearTimeout(animTimer); animTimer = null; }
}
function startAnim() {
  stopAnim();
  if (!animating()) { render(0); return; }
  let k = 0;
  const step = () => {
    render(k);
    const wait = frameDelay(k);
    k++;
    animTimer = setTimeout(step, wait);
  };
  step();
}
function refreshAnim() {                 // a frame count or a decoration changed
  if (animating()) startAnim();
  else { stopAnim(); render(0); }
  const dl = document.getElementById('download');
  dl.textContent = animating() ? 'Download GIF' : 'Download PNG';
  document.getElementById('gifnote').hidden = !animating();
}

/* ── the grid ── */
function tile(item, i) {
  const b = document.createElement('button');
  b.className = 'tile';
  b.type = 'button';
  b.title = item.n;
  b.dataset.name = item.n.toLowerCase();
  if (state.deco && state.deco.f === item.f) b.classList.add('on');
  const img = document.createElement('img');
  img.loading = 'lazy';
  img.decoding = 'async';
  img.alt = item.n;
  img.src = 'assets/deco/' + item.f;
  b.appendChild(img);
  const label = document.createElement('span');
  label.className = 'name';
  label.textContent = item.n;
  b.appendChild(label);
  if (item.a) {
    const dot = document.createElement('span');
    dot.className = 'anim';
    dot.title = 'animated';
    dot.textContent = '▶';
    b.appendChild(dot);
  }
  b.addEventListener('click', () => pick(item, b));
  return b;
}

/* ── the animated version of a decoration ──
   Two sources, in order of quality:
     1. the original 288px, 60-131 frame animated WebP, decoded with ImageDecoder
        (Chrome/Edge 94+, Firefox 133+, Safari 27.3+) - this is what makes the
        download look like the source art instead of a 12-frame thumbnail
     2. the small local 12-frame GIF in assets/deco-anim, for browsers without
        ImageDecoder or when the fetch fails
   Both are only fetched when the decoration is picked. */
// the APNG is the original art and replaces each frame cleanly; the .webp copy of
// the same decoration blends every frame onto the last, which leaves a trail
const UPSTREAM = 'https://raw.githubusercontent.com/willard-yuan/discord-decoration/main/public/decorations/';
const UPSTREAM_EXT = '.png';
const animCache = new Map();

function canDecodeWebp() {
  return typeof ImageDecoder !== 'undefined'
    && (!ImageDecoder.isTypeSupported || ImageDecoder.isTypeSupported('image/png'));
}

async function decodeWebpFrames(buffer) {
  const decoder = new ImageDecoder({ data: buffer, type: 'image/png' });
  await decoder.tracks.ready;
  await decoder.completed;
  const track = decoder.tracks.selectedTrack;
  const count = track && track.frameCount ? track.frameCount : 1;
  const frames = [];
  for (let i = 0; i < count; i++) {
    const { image } = await decoder.decode({ frameIndex: i });
    const c = document.createElement('canvas');
    c.width = image.displayWidth;
    c.height = image.displayHeight;
    c.getContext('2d').drawImage(image, 0, 0);
    frames.push({ canvas: c, delay: Math.max(20, Math.round((image.duration || 33000) / 1000)) });
    image.close();
  }
  decoder.close();
  return frames.length > 1 ? { w: frames[0].canvas.width, h: frames[0].canvas.height, frames } : null;
}

async function loadDecoAnim(item) {
  const key = item.f;
  if (animCache.has(key)) return animCache.get(key);
  const job = (async () => {
    if (canDecodeWebp()) {
      try {
        const resp = await fetch(UPSTREAM + item.f.replace('.webp', UPSTREAM_EXT));
        if (resp.ok) {
          const full = await decodeWebpFrames(await resp.arrayBuffer());
          if (full) return full;
        }
      } catch (err) {
        console.warn('full size decoration unavailable, using the small copy', err);
      }
    }
    try {
      const resp = await fetch('assets/deco-anim/' + item.f.replace('.webp', '.gif'));
      if (!resp.ok) return null;
      const gif = decodeGif(await resp.arrayBuffer());
      return gif && gif.frames.length > 1 ? gif : null;
    } catch (err) {
      return null;
    }
  })();
  animCache.set(key, job);
  // a decoded 131-frame decoration is ~40 MB of canvas, so keep only the last two
  if (animCache.size > 2) animCache.delete(animCache.keys().next().value);
  return job;
}

function pick(item, el) {
  state.deco = { n: item.n, f: item.f, img: null, anim: null };
  if (item.img && item.img.complete && item.img.naturalWidth) {
    state.deco.img = item.img;
    render();
  } else {
    const im = new Image();
    im.onload = () => { item.img = im; if (state.deco && state.deco.f === item.f) { state.deco.img = im; render(); } };
    im.src = 'assets/deco/' + item.f;
    state.deco.img = im;
  }
  refreshAnim();
  if (item.a) {
    loadDecoAnim(item).then(gif => {
      if (!gif || !state.deco || state.deco.f !== item.f) return;
      state.deco.anim = gif;
      refreshAnim();
    });
  }
  grid.querySelectorAll('.tile.on').forEach(t => t.classList.remove('on'));
  if (el) el.classList.add('on');
  const url = new URL(location);
  url.hash = item.f.replace('.webp', '');
  history.replaceState(null, '', url);
}

let tiles = [];
function buildGrid() {
  grid.innerHTML = '';
  tiles = DECO.map((item, i) => {
    item.img = item.img || null;
    return tile(item, i);
  });
  tiles.forEach(t => grid.appendChild(t));
  shown.textContent = DECO.length + ' decorations';
}

function filter() {
  const term = q.value.trim().toLowerCase();
  let n = 0;
  for (const t of tiles) {
    const hit = !term || t.dataset.name.includes(term);
    t.hidden = !hit;
    if (hit) n++;
  }
  shown.textContent = term ? n + ' of ' + DECO.length + ' decorations' : DECO.length + ' decorations';
  empty.hidden = n !== 0;
}

/* ── avatar upload ── */
const IMAGE_EXT = /\\.(png|jpe?g|webp|gif|bmp|avif)$/i;
const MAX_FRAMES = 180;          // a 400-frame gif is a few hundred MB of canvases on a phone
async function setAvatar(file) {
  if (!file) return;
  // Android's picker often hands over a gif with an empty file.type, so the name counts
  // too - checking the type alone silently dropped the upload
  const name = file.name || '';
  const isGif = file.type === 'image/gif' || /[.]gif$/i.test(name);
  if (!(file.type || '').startsWith('image/') && !IMAGE_EXT.test(name)) return;
  stopAnim();
  state.gif = null;
  state.avatar = null;
  if (isGif && window.GifReader) {
    try {
      const gif = thinFrames(decodeGif(await file.arrayBuffer()));
      if (gif && gif.frames.length > 1) {
        state.gif = gif;
        refreshAnim();
        return;
      }
    } catch (err) {
      console.warn('could not read that gif, falling back to a still frame', err);
    }
  }
  const img = new Image();
  img.onload = () => {
    state.avatar = img;
    refreshAnim();
  };
  img.src = URL.createObjectURL(file);
}

document.getElementById('upload').addEventListener('click', () => document.getElementById('file').click());
document.getElementById('file').addEventListener('change', e => {
  setAvatar(e.target.files[0]);
  e.target.value = '';              // so picking the same file again still fires change
});
const preview = document.getElementById('preview');
preview.addEventListener('click', () => document.getElementById('file').click());
preview.addEventListener('dragover', e => { e.preventDefault(); preview.classList.add('drag'); });
preview.addEventListener('dragleave', () => preview.classList.remove('drag'));
preview.addEventListener('drop', e => {
  e.preventDefault();
  preview.classList.remove('drag');
  setAvatar(e.dataTransfer.files[0]);
});
window.addEventListener('paste', e => {
  const item = [...(e.clipboardData?.items || [])].find(i => i.type.startsWith('image/'));
  if (item) setAvatar(item.getAsFile());
});

/* ── controls ── */
dsize.addEventListener('input', () => {
  state.scale = dsize.value / 100;
  document.getElementById('dsOut').textContent = dsize.value + '%';
  render();
});
document.getElementById('fit').addEventListener('input', e => {
  state.fitPct = Number(e.target.value);
  document.getElementById('fitOut').textContent = e.target.value + '%';
  render(0);
  if (animating()) startAnim();
});
document.getElementById('round').addEventListener('change', e => {
  state.round = e.target.checked;
  render(0);
  if (animating()) startAnim();
});
azoom.addEventListener('input', () => {
  state.zoom = azoom.value / 100;
  document.getElementById('azOut').textContent = (azoom.value / 100).toFixed(2) + '×';
  render();
});
document.getElementById('clear').addEventListener('click', () => {
  state.deco = null;
  grid.querySelectorAll('.tile.on').forEach(t => t.classList.remove('on'));
  refreshAnim();
});
document.getElementById('random').addEventListener('click', () => {
  const i = Math.floor(Math.random() * tiles.length);
  const t = tiles[i];
  t.scrollIntoView({block: 'center', behavior: 'smooth'});
  pick(DECO[i], t);
});
function avatarName(ext) {
  return 'avatar' + (state.deco ? '-' + state.deco.f.replace('.webp', '') : '') + '.' + ext;
}
function saveBlob(blob, name) {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = name;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 4000);
}

/* every frame is composed, quantised and written back as a GIF */
async function exportGif() {
  const size = 288;
  const enc = gifenc.GIFEncoder();
  const total = frameCount();
  const btn = document.getElementById('download');
  const label = btn.textContent;
  btn.disabled = true;
  try {
    for (let k = 0; k < total; k++) {
      const out = draw(size, k);
      const rgba = out.getContext('2d').getImageData(0, 0, size, size).data;
      // The quantiser is free to drop the fully transparent colour, and a GIF frame with
      // no transparent index is written as a solid rectangle - the previous frame then
      // shows through the soft edges and the animation smears into a trail. So index 0
      // is reserved for "nothing here" and everything else is shifted up by one.
      const palette = gifenc.quantize(rgba, 254, { format: 'rgb444' });
      const index = gifenc.applyPalette(rgba, palette, 'rgb444');
      for (let i = 0, p = 0; i < index.length; i++, p += 4) {
        index[i] = rgba[p + 3] < 128 ? 0 : index[i] + 1;
      }
      enc.writeFrame(index, size, size, {
        palette: [[0, 0, 0], ...palette], delay: frameDelay(k), first: k === 0, repeat: 0,
        transparent: true, transparentIndex: 0,
        // 2 = clear the frame back to background before the next one is drawn
        dispose: 2,
      });
      if (total > 20 && k % 4 === 0) {
        btn.textContent = 'Rendering ' + (k + 1) + '/' + total + '…';
        await new Promise(r => setTimeout(r, 0));       // let the page repaint
      }
    }
    enc.finish();
    saveBlob(new Blob([enc.bytes()], { type: 'image/gif' }), avatarName('gif'));
  } finally {
    btn.disabled = false;
    btn.textContent = label;
  }
}

document.getElementById('download').addEventListener('click', () => {
  if (animating()) return exportGif();
  const out = draw(288);          // 1:1 with the decoration source
  if (!out) return;
  out.toBlob(blob => saveBlob(blob, avatarName('png')), 'image/png');
});

/* A JPEG cannot carry transparency, so the picture is laid on the page's own dark
   instead of coming out black. It saves the frame the preview is showing. */
function exportJpg() {
  const out = draw(288, state.frame || 0);
  if (!out) return;
  const flat = document.createElement('canvas');
  flat.width = flat.height = out.width;
  const fx = flat.getContext('2d');
  fx.fillStyle = '#14111f';
  fx.fillRect(0, 0, flat.width, flat.height);
  fx.drawImage(out, 0, 0);
  flat.toBlob(blob => saveBlob(blob, avatarName('jpg')), 'image/jpeg', 0.92);
}
document.getElementById('downloadJpg').addEventListener('click', exportJpg);

/* ── search ── */
q.addEventListener('input', () => { searchBox.classList.toggle('has', !!q.value); filter(); });
document.getElementById('qx').addEventListener('click', () => {
  q.value = ''; searchBox.classList.remove('has'); filter(); q.focus();
});

/* ── start ── */
buildGrid();
filter();
document.getElementById('count').textContent = DECO.length + ' decorations · free · no account';
placeholderImage().addEventListener('load', render);
render();

// deep link: #astral_aura
const hash = location.hash.slice(1);
if (hash) {
  const i = DECO.findIndex(d => d.f === hash + '.webp');
  if (i >= 0) pick(DECO[i], tiles[i]);
}
</script>
</body>
</html>
"""

out = HTML.replace("__MANIFEST__", manifest).replace("__BUILD__", "2026-12-31a")
with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
    fh.write(out)
print("index.html", round(len(out) / 1024), "KB,", len(items), "decorations")
