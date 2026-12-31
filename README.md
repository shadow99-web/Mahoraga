# Avatar Decorations

A small page for making decorated Discord avatars: pick a decoration, drop in your
picture, download the result. It runs entirely in the browser — the image never leaves
the page, there is no server, no account and no build step.

## Use it

Open `index.html` (or the GitHub Pages URL).

**Fitting Discord's circle** — Discord crops an uploaded avatar to the circle inside the
square, so anything in the corners is thrown away. The **Fit inside Discord's circle**
slider decides how much of the decoration to pull back inside that circle:

- **100%** — the composition is scaled just enough that its furthest pixel sits on the
  circle. Nothing is cut, but the avatar is at its smallest.
- **0%** — fills the square, like the art is drawn; the avatar is at full size and the
  tips of the decoration are trimmed by the crop.
- **50%** (default) — halfway: the avatar stays big, only the tips are trimmed.

The scale is measured per decoration (how far its art actually reaches from the centre),
not a blanket number, so a hood that stays near the circle barely shrinks at all. The
dashed ring in the preview is where Discord will crop. Measured on *Crystal Elk*: 0% →
3,483 px outside the circle, 50% → 962, 100% → 0.

**How it is laid out** — the avatar sits in a circle 240 px across on a 288 px canvas and
the decoration fills the whole canvas, the way Discord draws them (and the way the
reference site's ffmpeg filter does it). The decoration is **not** clipped: its art is
meant to reach past the avatar circle — shy_in_love's hearts sit in the corners, the
crimson hood's lightning fills the square. Tick **Round the corners off** if you want a
plain circular crop instead.

1. Click the circle to upload an avatar, drop an image on it, or paste one (`Ctrl+V`).
2. Pick a decoration from the grid — search by name, or hit **Random**.
3. Nudge **Decoration size** and **Avatar zoom** if the framing is not right.
4. **Download** — PNG for a still avatar, **animated GIF** when the avatar is a GIF, and
   **JPG** beside it: a still JPEG of the frame the preview is showing (a JPEG has no
   transparency, so it is laid on the page's dark `#14111f` instead of coming out black).

### Animated avatars and decorations

Both halves can move, and either one is enough to make the download a GIF:

- **Animated avatar** — upload a GIF and the preview plays it; the download is a GIF too.
- **Animated decoration** — most of the 637 decorations animate. The tile carries a small
  ▶ mark; pick it and the preview moves. A still photo + an animated decoration
  downloads as an animated GIF.
- **Both animated** — the two frame sets are paired frame by frame (shorter one loops),
  each step lasting as long as that decoration frame does.

Every frame is composited at 288×288, quantised and re-encoded with the original delays.
Frames are decoded with proper disposal handling, so GIFs that use partial frames or
transparency come out right instead of smearing.

A GIF upload is accepted by its **name as well as its type** — Android's picker hands a
gif over with an empty `file.type`, and checking the type alone silently dropped it.
Two caps keep a phone happy: a frame is shrunk to 512px on the way in (the avatar is
drawn at 240, so nothing is lost), and a gif with more than 180 frames is thinned,
folding the delays of the dropped frames into the ones kept.

Two things the GIF writer has to get right, or the animation trails:
- **a transparent index is reserved by hand** (index 0) — gifenc's quantiser is free to
  drop the fully transparent colour, and a frame with no transparent index is written as
  a solid rectangle;
- **every frame is written with disposal 2** — GIF transparency means "keep what was
  there", so without clearing, the soft edges of frame N let frame N-1 show through and
  the motion smears into a trail of every position it passed through.

621 of the 637 decorations animate (the other 16 are genuinely still).

**Full quality** — when you pick an animated decoration the page fetches the original
288×288, 60–131-frame **APNG** (the `.png` — the `.webp` copy in that repo blends each
frame onto the last, which leaves a trail of everything that moved) from
[willard-yuan/discord-decoration](https://github.com/willard-yuan/discord-decoration)
and decodes every frame with `ImageDecoder` (Chrome/Edge 94+, Firefox 133+, Safari
27.3+). The preview plays all of them and the download keeps all of them — a 120-frame
decoration gives a 120-frame GIF, not a 12-frame approximation.

**Fallback** — browsers without `ImageDecoder`, or a failed fetch, use the small local
copy in `assets/deco-anim/<name>.gif`: 128px, 12 frames, 63 colours plus a transparent
index, 33 MB in total. Only fetched when picked, so the grid stays light.

The Drive pack held only the first frame of each decoration.

Two small MIT libraries do the GIF work, vendored in `assets/vendor/`:
[omggif](https://github.com/deanm/omggif) (decode) and
[gifenc](https://github.com/mattdesl/gifenc) (quantise + encode). No CDN at runtime.

The chosen decoration is in the URL (`#astral_aura`), so a link can point at one.

## What's in here

| | |
|---|---|
| `index.html` | The whole app — HTML, CSS and JS in one file, manifest inlined |
| `assets/vendor/` | `omggif.js` and `gifenc.js` — GIF decode and encode, 42 KB together |
| `assets/deco/*.webp` | 637 decorations, 288×288 WebP (~10 MB in total) |
| `assets/deco-anim/*.gif` | fallback animations: the 621 moving ones, 128×128 GIF, 12 frames |
| `assets/deco.json` | The manifest: display name → file |
| `build.py` | Rebuilds `index.html` from the manifest (`python3 build.py`) |

## Publishing

GitHub Pages, `main` / root:

```
git add -A && git commit -m "site" && git push
```

Then Settings → Pages → Deploy from branch → `main` → `/ (root)`.

## Notes

- The decorations are Discord's own Nitro avatar decorations. They are here because you
  collected them; publishing this page publicly redistributes Discord's artwork, so keep
  that in mind before sharing the link.
- The PNG is 288×288 because that is the size of the source art — going bigger only
  upscales it.
