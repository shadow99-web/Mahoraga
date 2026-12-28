# Avatar Decorations

A small page for making decorated Discord avatars: pick a decoration, drop in your
picture, download the result. It runs entirely in the browser — the image never leaves
the page, there is no server, no account and no build step.

## Use it

Open `index.html` (or the GitHub Pages URL).

**How it is laid out** — the avatar sits in a circle 240 px across on a 288 px canvas and
the decoration fills the whole canvas, the way Discord draws them, so the decoration
rings the avatar instead of being buried under it. Everything is then clipped to the
circle: some decorations carry a glow that reaches the square corners (crimson hood's
lightning does), and without the clip the result looks like a square. Untick **Round the
corners off** to see the full art.

1. Click the circle to upload an avatar, drop an image on it, or paste one (`Ctrl+V`).
2. Pick a decoration from the grid — search by name, or hit **Random**.
3. Nudge **Decoration size** and **Avatar zoom** if the framing is not right.
4. **Download** — PNG for a still avatar, **animated GIF** when the avatar is a GIF.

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

621 of the 637 decorations animate (the other 16 are genuinely still).

**Full quality** — when you pick an animated decoration the page fetches the original
288×288, 60–131-frame animated WebP from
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
