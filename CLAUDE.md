# noon Illustration System — Build Brief for Claude Code

You are rebuilding an internal tool that lets noon's design team scale a single illustration style across 5 marketplace brands. Read this file end to end, then execute the steps in **How to build** below.

---

## What this tool is

A self-contained, browser-based asset library + style guide for noon's monochrome illustration system. One illustration style, five brand color ramps, swap-on-click previews, downloadable SVG/PNG.

**The five marketplaces and their brand colors:**

| Brand     | Hue    | Base hex   |
| --------- | ------ | ---------- |
| noon      | yellow | `#FFCD00`  |
| noon food | pink   | `#E91E63`  |
| minutes   | red    | `#E53935`  |
| supermall | blue   | `#1E88E5`  |
| nownow    | orange | `#FB8C00`  |

Each brand has a 5-tone monochromatic ramp: `tint_2`, `tint_1`, `base`, `shade_1`, `shade_2`. Source of truth is `palettes/palettes.json`.

## What ships

```
noon-illustration-system/
├── CLAUDE.md                          ← you are here (build instructions)
├── index.html                         ← the tool (self-contained, ~145KB)
├── style-fundamentals.md              ← 9-section style guide
├── noon-illustration-style-guide.docx ← Word version for design leads
├── palettes/
│   └── palettes.json                  ← master color system
├── prompts/
│   └── prompt-templates.md            ← AI prompt library (5 templates)
├── components/                        ← 16 SVGs × 5 brands = 80 files
│   ├── package-box.svg                ← brand-agnostic master (uses CSS vars)
│   ├── ... (15 more masters)
│   ├── noon/                          ← brand-baked variants
│   ├── noon-food/
│   ├── minutes/
│   ├── supermall/
│   └── nownow/
├── png/                               ← same structure, PNG renders
└── scripts/
    ├── generate_svgs.py               ← regenerates 80 SVGs from palettes.json
    ├── generate_pngs.py               ← SVG → PNG via cairosvg
    └── build_html.py                  ← inlines all SVGs into index.html
```

## Component list (16)

`package-box`, `paper-bag`, `bottle`, `donut`, `sneaker`, `headphones`, `building`, `palm-tree`, `smartphone`, `apple`, `pizza-slice`, `cupcake`, `sunglasses`, `perfume`, `bread`, `hero-composition`

## Style fundamentals (do not violate)

1. **Monochrome only** — one brand ramp per illustration, no mixing brands.
2. **3-plane shading** — light plane (tint_1), mid plane (base), shadow plane (shade_1). Highlights = tint_2, deep shadows = shade_2.
3. **45° diagonal hatching** for texture, never crosshatching.
4. **Hero + supporting items** composition rule: 1 dominant subject, 2–4 smaller supporters at ~40% scale.
5. **Rounded geometric shapes** — corner radius 8–16px, no sharp corners except for intentional accents.
6. **No outlines** — shapes are defined by tonal contrast, not strokes.
7. **Flat backgrounds** — usually `tint_2` or white. No gradients in backgrounds.
8. **Logo-safe area** — bottom-right reserved, 16px padding minimum.

Full spec: `style-fundamentals.md`.

---

## How to build (Claude Code, run these in order)

### 0. Prereqs

```bash
python3 --version    # 3.10+
pip install cairosvg --break-system-packages
```

### 1. Generate the 80 brand-baked SVGs

```bash
cd scripts
python3 generate_svgs.py
```

This reads `palettes/palettes.json` and writes `components/<brand>/*.svg` for all 5 brands × 16 components. It bakes hex colors directly into `fill="..."` attributes (don't use CSS vars — cairosvg renders them as black silhouettes).

### 2. Render PNGs

```bash
python3 generate_pngs.py
```

Outputs to `png/<brand>/*.png` at 1024×1024.

### 3. Build the standalone HTML tool

```bash
python3 build_html.py
```

Inlines every SVG as a JavaScript string in a single `index.html` so the tool works from `file://` with no server, no relative-path failures, and downloads work via Blob + `URL.createObjectURL`.

### 4. Smoke test

Open `index.html` in any browser. You should see:

- Brand switcher (5 pills, top of page)
- Live palette swatches that update on brand change
- 16-component grid that re-themes on switch
- Style fundamentals accordion
- Do / Don't gallery
- Prompt templates with auto-fill (current brand name, current palette hex)

## Acceptance criteria

- [ ] `index.html` opens from `file://` with no console errors
- [ ] All 5 brand switches re-theme the grid instantly
- [ ] SVG download produces a valid file (open in browser → renders)
- [ ] PNG download works (uses canvas, not server)
- [ ] Style guide `.docx` opens cleanly in Word/Pages
- [ ] No external CDN/network calls at runtime — everything inlined

---

## Gotchas

- **cairosvg + CSS variables**: `var(--base)` renders as black. Bake hex into `fill=`.
- **Mount filesystem**: don't `shutil.rmtree`. Use `os.makedirs(exist_ok=True)`.
- **PNG paths in HTML**: don't reference `png/...` from `index.html` — `file://` browsers block cross-folder loads inconsistently. Inline SVG strings + render to PNG via canvas on download.
- **Filename hygiene**: keep component slugs lowercase-kebab. The HTML tool keys off filenames.

---

## To extend

- **Add a component**: add a new function to `generate_svgs.py` following the existing pattern (use `B["t1"]`, `B["b"]`, `B["s1"]` etc.), add its slug to the components list, rerun all three scripts.
- **Add a brand**: add a new entry to `BRANDS` in `generate_svgs.py` with t2/t1/b/s1/s2 hex, plus `logo_text`, `logo_text_color`, `logo_bg`. Add the brand to `palettes.json`. Rerun.
- **Edit shading**: 3-plane logic lives in each per-component function. Keep tint_1 / base / shade_1 as the three primary planes.

---

_Built for tamanna · noon design team. Source of truth = this folder._
