"""Build a fully self-contained index.html with all 80 SVGs inlined.

Reads all per-brand SVG files, embeds them as a JavaScript data object,
and writes a standalone HTML file that doesn't depend on any external resources.
"""

import os
import json
import re

SYS_DIR = "/Users/tmundhra/Desktop/Desktop - IT-HGQKPHQT2H/Tamanna/outputs/noon-illustration-system"
COMP_DIR = f"{SYS_DIR}/components"
OUT_HTML = f"{SYS_DIR}/index.html"

BRANDS = ["noon", "noon-food", "minutes", "supermall", "nownow"]
COMPONENTS = [
    "package-box","paper-bag","bottle","donut","sneaker","headphones",
    "building","palm-tree","smartphone","apple","pizza-slice","cupcake",
    "sunglasses","perfume","bread","hero-composition"
]

# Read all SVGs
svg_data = {}
for brand in BRANDS:
    svg_data[brand] = {}
    for comp in COMPONENTS:
        path = f"{COMP_DIR}/{brand}/{comp}.svg"
        with open(path, "r") as f:
            svg = f.read()
        # Strip XML declaration and any leading whitespace
        svg = re.sub(r"^\s*<\?xml[^>]*\?>\s*", "", svg)
        svg_data[brand][comp] = svg

svg_json = json.dumps(svg_data)

HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>noon Illustration System</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  :root {
    --bg: #FAFAFA; --card: #FFFFFF; --border: #E8E8E8;
    --ink: #1A1A1A; --muted: #6B6B6B;
    --brand-base: #FFCD00;
  }
  body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
    background: var(--bg); color: var(--ink); line-height: 1.5; padding-bottom: 80px;
  }
  header {
    background: rgba(255,255,255,0.95); border-bottom: 1px solid var(--border);
    padding: 32px 48px 24px; position: sticky; top: 0; z-index: 100; backdrop-filter: blur(10px);
  }
  .title { font-size: 28px; font-weight: 800; letter-spacing: -0.5px; }
  .subtitle { font-size: 14px; color: var(--muted); margin-top: 4px; }
  .brand-switcher { display: flex; gap: 8px; margin-top: 20px; flex-wrap: wrap; }
  .brand-btn {
    padding: 10px 18px; border: 2px solid var(--border); border-radius: 999px;
    background: var(--card); cursor: pointer; font-weight: 600; font-size: 14px;
    transition: all 0.18s ease; display: flex; align-items: center; gap: 8px;
  }
  .brand-btn:hover { border-color: var(--ink); }
  .brand-btn.active { background: var(--brand-base); border-color: var(--brand-base); color: var(--ink); }
  .brand-dot { width: 14px; height: 14px; border-radius: 50%; display: inline-block; }
  main { max-width: 1280px; margin: 32px auto; padding: 0 48px; }
  section { background: var(--card); border-radius: 16px; padding: 32px; margin-bottom: 24px; border: 1px solid var(--border); }
  h2 { font-size: 22px; font-weight: 800; letter-spacing: -0.3px; margin-bottom: 4px; }
  .section-desc { color: var(--muted); font-size: 14px; margin-bottom: 24px; }
  .palette { display: grid; grid-template-columns: repeat(5, 1fr); gap: 16px; }
  .swatch {
    border-radius: 12px; padding: 16px; cursor: pointer; position: relative;
    border: 1px solid rgba(0,0,0,0.05); transition: transform 0.15s ease;
    aspect-ratio: 1; display: flex; flex-direction: column; justify-content: flex-end;
  }
  .swatch:hover { transform: translateY(-2px); }
  .swatch-name { font-size: 11px; font-weight: 700; opacity: 0.85; text-transform: uppercase; letter-spacing: 0.5px; }
  .swatch-hex { font-size: 14px; font-weight: 700; font-family: 'SF Mono', monospace; margin-top: 2px; }
  .swatch[data-light="dark"] .swatch-name, .swatch[data-light="dark"] .swatch-hex { color: white; }
  .copy-toast {
    position: fixed; bottom: 32px; left: 50%; transform: translateX(-50%);
    background: var(--ink); color: white; padding: 12px 20px; border-radius: 8px;
    font-size: 14px; font-weight: 600; opacity: 0; pointer-events: none;
    transition: opacity 0.2s ease; z-index: 999;
  }
  .copy-toast.show { opacity: 1; }
  .components-grid {
    display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 16px;
  }
  .comp-card {
    border: 1px solid var(--border); border-radius: 12px; padding: 12px;
    background: var(--bg); cursor: pointer; transition: all 0.15s ease; text-align: center;
  }
  .comp-card:hover { border-color: var(--ink); transform: translateY(-2px); }
  .comp-svg-wrap {
    width: 100%; height: 140px; display: flex; align-items: center; justify-content: center;
  }
  .comp-svg-wrap svg { max-width: 100%; max-height: 100%; }
  .comp-name { font-size: 12px; font-weight: 600; margin-top: 8px; color: var(--muted); text-transform: capitalize; }
  .modal-backdrop {
    position: fixed; inset: 0; background: rgba(0,0,0,0.5); display: none;
    align-items: center; justify-content: center; z-index: 200; padding: 24px;
  }
  .modal-backdrop.open { display: flex; }
  .modal {
    background: var(--card); border-radius: 16px; padding: 32px; max-width: 600px;
    width: 100%; max-height: 90vh; overflow-y: auto; position: relative;
  }
  .modal-svg-wrap {
    width: 100%; max-width: 400px; margin: 0 auto 20px; display: flex; justify-content: center;
  }
  .modal-svg-wrap svg { max-width: 100%; height: auto; }
  .modal-title { font-size: 20px; font-weight: 800; text-align: center; text-transform: capitalize; }
  .modal-meta { text-align: center; color: var(--muted); font-size: 14px; margin-top: 4px; }
  .modal-actions { display: flex; gap: 12px; margin-top: 24px; justify-content: center; }
  .btn {
    padding: 10px 20px; border: 1px solid var(--border); border-radius: 8px;
    background: var(--card); cursor: pointer; font-weight: 600; font-size: 14px;
    text-decoration: none; color: var(--ink); transition: all 0.15s ease;
  }
  .btn:hover { background: var(--bg); }
  .btn-primary { background: var(--ink); color: white; border-color: var(--ink); }
  .btn-primary:hover { background: #333; }
  .modal-close {
    position: absolute; top: 16px; right: 16px; background: transparent; border: none;
    font-size: 24px; cursor: pointer; color: var(--muted);
  }
  .accordion details {
    border: 1px solid var(--border); border-radius: 8px; margin-bottom: 8px; background: var(--bg);
  }
  .accordion summary {
    cursor: pointer; padding: 14px 18px; font-weight: 600; font-size: 14px;
    list-style: none; display: flex; justify-content: space-between; align-items: center;
  }
  .accordion summary::-webkit-details-marker { display: none; }
  .accordion summary::after { content: '+'; font-size: 20px; transition: transform 0.2s ease; }
  .accordion details[open] summary::after { transform: rotate(45deg); }
  .accordion-body { padding: 0 18px 18px; font-size: 14px; line-height: 1.6; color: var(--muted); }
  .accordion-body strong { color: var(--ink); }
  .accordion-body ul { padding-left: 20px; margin-top: 8px; }
  .accordion-body li { margin-bottom: 4px; }
  .prompt-block {
    background: var(--ink); color: #E8E8E8; padding: 20px; border-radius: 8px;
    font-family: 'SF Mono', Monaco, monospace; font-size: 12px; line-height: 1.6;
    white-space: pre-wrap; margin-top: 12px; position: relative;
  }
  .prompt-copy {
    position: absolute; top: 12px; right: 12px; padding: 6px 12px;
    background: rgba(255,255,255,0.1); color: white; border: none; border-radius: 4px;
    cursor: pointer; font-size: 12px; font-weight: 600;
  }
  .prompt-copy:hover { background: rgba(255,255,255,0.2); }
  .do-dont { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
  .do, .dont { padding: 16px; border-radius: 12px; }
  .do { background: #EBFAEE; border: 1px solid #95DDA8; }
  .dont { background: #FCEEEE; border: 1px solid #F0A0A0; }
  .do h4, .dont h4 { font-size: 14px; margin-bottom: 8px; font-weight: 800; }
  .do h4 { color: #1A6B33; } .dont h4 { color: #7A1A1A; }
  .do ul, .dont ul { padding-left: 18px; font-size: 13px; }
  .do li, .dont li { margin-bottom: 4px; }
  @media (max-width: 720px) {
    header, main { padding-left: 20px; padding-right: 20px; }
    .palette { grid-template-columns: repeat(3, 1fr); }
    .do-dont { grid-template-columns: 1fr; }
  }
</style>
</head>
<body>

<header>
  <div class="title">noon Illustration System</div>
  <div class="subtitle">Style fundamentals, asset library, and prompt templates for scaling on-brand illustrations across all marketplaces</div>
  <div class="brand-switcher" id="brandSwitcher"></div>
</header>

<main>
  <section>
    <h2 id="paletteTitle">Color Palette</h2>
    <p class="section-desc">Click any swatch to copy its hex code. Each marketplace uses a 5-tone monochromatic ramp built around its signature hue.</p>
    <div class="palette" id="palette"></div>
  </section>

  <section>
    <h2>Component Library</h2>
    <p class="section-desc">Click any component to view full-size and download as SVG (editable) or PNG (preview). All components are pre-themed for the selected marketplace.</p>
    <div class="components-grid" id="componentsGrid"></div>
  </section>

  <section>
    <h2>Style Fundamentals</h2>
    <p class="section-desc">The rules that make an illustration "noon". Every team member should know these by heart.</p>
    <div class="accordion">
      <details open>
        <summary>1. Monochromatic per Marketplace</summary>
        <div class="accordion-body">Every illustration uses <strong>one brand hue rendered across a 5-tone tonal ramp</strong>, plus white and ink black. Never mix marketplace hues in the same illustration. The only allowed cross-color exceptions are: white, ink black, and the marketplace's logo accent color.</div>
      </details>
      <details>
        <summary>2. Shape Language</summary>
        <div class="accordion-body"><ul>
          <li><strong>Geometric, slightly rounded.</strong> Reduce forms to rectangles, circles, ellipses, and rounded triangles.</li>
          <li><strong>Flat with constructed depth.</strong> Depth comes from stacked flat planes in different ramp tones.</li>
          <li><strong>Strong silhouettes.</strong> Every object should be readable as a black silhouette before shading is applied.</li>
          <li><strong>No outlines.</strong> Edges are defined by tonal contrast between adjacent shapes.</li>
        </ul></div>
      </details>
      <details>
        <summary>3. Shading & Light</summary>
        <div class="accordion-body"><ul>
          <li><strong>Single light source</strong> from upper-left.</li>
          <li><strong>3-plane model:</strong> light = tint_1, base = base, shadow = shade_1.</li>
          <li><strong>Specular highlights</strong> are sharp geometric shapes, never soft blurs.</li>
          <li><strong>Cast shadows</strong> are minimal soft ellipses in shade_2.</li>
        </ul></div>
      </details>
      <details>
        <summary>4. Texture & Pattern</summary>
        <div class="accordion-body"><strong>Diagonal hatching at 45°</strong> in shade_2 is the signature texture, used on side panels, packaging, and architectural shadow planes. No noise, grain, or painterly textures.</div>
      </details>
      <details>
        <summary>5. Composition</summary>
        <div class="accordion-body"><ul>
          <li><strong>Hero + supporting items.</strong> One clear hero with 3–6 supporting items.</li>
          <li><strong>Overlapping stack.</strong> Items overlap to create depth — never floating in isolation.</li>
          <li><strong>Tight crops.</strong> Composition fills the frame edge-to-edge.</li>
          <li><strong>Balanced asymmetry.</strong> Roughly triangular/pyramid silhouette.</li>
          <li><strong>Front + 3/4 perspective.</strong> Avoid extreme angles or dutch tilts.</li>
        </ul></div>
      </details>
      <details>
        <summary>6. Logos & Branding</summary>
        <div class="accordion-body">Logos are <strong>always centered on the hero packaging</strong>, sitting inside a contrasting plate.</div>
      </details>
    </div>
  </section>

  <section>
    <h2>On-Brand vs Off-Brand</h2>
    <p class="section-desc">Quick visual check before shipping any illustration.</p>
    <div class="do-dont">
      <div class="do">
        <h4>DO</h4>
        <ul>
          <li>Use a single marketplace hue (plus neutrals)</li>
          <li>Use all 5 tones of the ramp</li>
          <li>Place a hero element at the center</li>
          <li>Overlap supporting items with the hero</li>
          <li>Apply 45° diagonal hatching on at least one side plane</li>
          <li>Place the logo on a contrasting plate</li>
          <li>Pass the silhouette test (recognizable in pure black)</li>
          <li>Export both SVG and PNG</li>
        </ul>
      </div>
      <div class="dont">
        <h4>DON'T</h4>
        <ul>
          <li>Mix multiple hue families in one illustration</li>
          <li>Use soft airbrush gradients or photorealism</li>
          <li>Add blurred drop shadows</li>
          <li>Use cartoon stroke outlines</li>
          <li>Add hand-drawn wobbly lines</li>
          <li>Use complex backgrounds (skies, scenes)</li>
          <li>Tilt or dutch-angle the composition</li>
          <li>Float items with no overlap or grouping</li>
        </ul>
      </div>
    </div>
  </section>

  <section>
    <h2>Prompt Templates</h2>
    <p class="section-desc">Copy-paste briefs for any new illustration. Templates auto-fill with the currently selected marketplace's color ramp.</p>
    <div class="accordion" id="promptsAccordion"></div>
  </section>
</main>

<div class="modal-backdrop" id="modal" onclick="closeModal(event)">
  <div class="modal" onclick="event.stopPropagation()">
    <button class="modal-close" onclick="closeModal()">×</button>
    <div class="modal-svg-wrap" id="modalSvgWrap"></div>
    <div class="modal-title" id="modalTitle"></div>
    <div class="modal-meta" id="modalMeta"></div>
    <div class="modal-actions">
      <button class="btn btn-primary" onclick="downloadCurrent('svg')">Download SVG</button>
      <button class="btn" onclick="downloadCurrent('png')">Download PNG</button>
    </div>
  </div>
</div>

<div class="copy-toast" id="toast">Copied to clipboard</div>

<script>
const BRANDS = {
  "noon":      { label:"noon", tagline:"General marketplace — yellow",
                 t2:"#FFF2A8", t1:"#FFE066", base:"#FFCD00", s1:"#E8A500", s2:"#B27800", dot:"#FFCD00" },
  "noon-food": { label:"noon food", tagline:"Food delivery — pink",
                 t2:"#FFE5EE", t1:"#FFB3C9", base:"#F47CA0", s1:"#E94679", s2:"#B71F4F", dot:"#F47CA0" },
  "minutes":   { label:"Minutes", tagline:"Quick commerce — coral red",
                 t2:"#FFD4B8", t1:"#FFB088", base:"#F47C5A", s1:"#D54B33", s2:"#8B2A1F", dot:"#F47C5A" },
  "supermall": { label:"supermall", tagline:"Premium lifestyle — indigo",
                 t2:"#D6D6F5", t1:"#9999E5", base:"#4B4BCC", s1:"#2E2E99", s2:"#1A1A66", dot:"#4B4BCC" },
  "nownow":    { label:"nowNow", tagline:"Convenience essentials — orange",
                 t2:"#FFE0B5", t1:"#FFB870", base:"#FF8533", s1:"#E0651A", s2:"#8C3D0F", dot:"#FF8533" }
};

const COMPONENTS = ["package-box","paper-bag","bottle","donut","sneaker","headphones","building","palm-tree","smartphone","apple","pizza-slice","cupcake","sunglasses","perfume","bread","hero-composition"];

const PALETTE_LABELS = [
  ["t2","Tint 2 — Highlight","light"],
  ["t1","Tint 1 — Light plane","light"],
  ["base","Base","light"],
  ["s1","Shade 1 — Shadow","dark"],
  ["s2","Shade 2 — Deepest","dark"]
];

// All 80 SVGs inlined as a JS object: SVG_DATA[brand][component] = "<svg>...</svg>"
const SVG_DATA = ''' + svg_json + ''';

let currentBrand = "noon";
let currentComp = null;

function $(id){ return document.getElementById(id); }

function showToast(msg){
  const t = $("toast"); t.textContent = msg; t.classList.add("show");
  setTimeout(()=> t.classList.remove("show"), 1500);
}
function copyText(text, label){
  if (navigator.clipboard && window.isSecureContext) {
    navigator.clipboard.writeText(text).then(()=> showToast((label||"Copied") + ": " + text));
  } else {
    const ta = document.createElement("textarea");
    ta.value = text; document.body.appendChild(ta); ta.select();
    document.execCommand("copy"); ta.remove();
    showToast("Copied: " + text);
  }
}

function renderBrandSwitcher(){
  const sw = $("brandSwitcher"); sw.innerHTML = "";
  Object.entries(BRANDS).forEach(([key, b])=>{
    const btn = document.createElement("button");
    btn.className = "brand-btn" + (key === currentBrand ? " active" : "");
    btn.style.setProperty("--brand-base", b.base);
    btn.innerHTML = '<span class="brand-dot" style="background:' + b.dot + '"></span>' + b.label;
    btn.onclick = ()=> { currentBrand = key; renderAll(); };
    sw.appendChild(btn);
  });
}

function renderPalette(){
  const b = BRANDS[currentBrand];
  $("paletteTitle").textContent = "Color Palette — " + b.label;
  const p = $("palette"); p.innerHTML = "";
  PALETTE_LABELS.forEach(([key, name, light])=>{
    const hex = b[key];
    const sw = document.createElement("div");
    sw.className = "swatch"; sw.style.background = hex; sw.dataset.light = light;
    sw.innerHTML = '<div class="swatch-name">' + name + '</div><div class="swatch-hex">' + hex.toUpperCase() + '</div>';
    sw.onclick = ()=> copyText(hex, "Hex");
    p.appendChild(sw);
  });
}

function renderComponents(){
  const grid = $("componentsGrid"); grid.innerHTML = "";
  COMPONENTS.forEach(name=>{
    const card = document.createElement("div");
    card.className = "comp-card";
    const svg = SVG_DATA[currentBrand][name] || "";
    card.innerHTML = '<div class="comp-svg-wrap">' + svg + '</div><div class="comp-name">' + name.replace(/-/g," ") + '</div>';
    card.onclick = ()=> openModal(name);
    grid.appendChild(card);
  });
}

function openModal(name){
  currentComp = name;
  const svg = SVG_DATA[currentBrand][name] || "";
  $("modalSvgWrap").innerHTML = svg;
  $("modalTitle").textContent = name.replace(/-/g," ");
  $("modalMeta").textContent = BRANDS[currentBrand].label + " · " + BRANDS[currentBrand].tagline;
  $("modal").classList.add("open");
}
function closeModal(e){
  if (e && e.target.id !== "modal" && e.target.className !== "modal-close") return;
  $("modal").classList.remove("open");
}

function downloadBlob(content, filename, type){
  const blob = new Blob([content], { type });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url; a.download = filename;
  document.body.appendChild(a); a.click();
  setTimeout(()=>{ document.body.removeChild(a); URL.revokeObjectURL(url); }, 100);
}

function downloadCurrent(format){
  if (!currentComp) return;
  const svgStr = SVG_DATA[currentBrand][currentComp];
  const fname = currentBrand + "-" + currentComp;
  if (format === "svg") {
    downloadBlob('<?xml version="1.0" encoding="UTF-8"?>\\n' + svgStr, fname + ".svg", "image/svg+xml");
  } else {
    // Render SVG to PNG via canvas
    const wrapper = document.createElement("div");
    wrapper.innerHTML = svgStr;
    const svgEl = wrapper.querySelector("svg");
    // Read intended size from viewBox
    const vb = (svgEl.getAttribute("viewBox") || "0 0 400 400").split(/\\s+/).map(Number);
    const w = vb[2] || 400, h = vb[3] || 400;
    const SCALE = 2; // 2x for retina
    const cw = w * SCALE, ch = h * SCALE;
    const xml = new XMLSerializer().serializeToString(svgEl);
    const blob = new Blob([xml], { type: "image/svg+xml;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const img = new Image();
    img.onload = function(){
      const canvas = document.createElement("canvas");
      canvas.width = cw; canvas.height = ch;
      const ctx = canvas.getContext("2d");
      ctx.drawImage(img, 0, 0, cw, ch);
      URL.revokeObjectURL(url);
      canvas.toBlob(b => {
        const purl = URL.createObjectURL(b);
        const a = document.createElement("a");
        a.href = purl; a.download = fname + ".png";
        document.body.appendChild(a); a.click();
        setTimeout(()=>{ document.body.removeChild(a); URL.revokeObjectURL(purl); }, 100);
      }, "image/png");
    };
    img.src = url;
  }
}

const PROMPT_TEMPLATES = [
  {
    name: "Single Hero Asset",
    desc: "One product/object centered. Use for app cards, banner thumbs, simple feature graphics.",
    body: (b)=> `Flat vector illustration in the noon house style.
Style: monochromatic, geometric flat shapes with constructed depth from stacked tonal planes, single upper-left light source, 45° diagonal hatching on side panels, sharp specular highlights, no outlines, strong silhouette.

Marketplace: ${b.label}
Color ramp (use exclusively):
  Tint 2 (highlight):  ${b.t2}
  Tint 1 (light):      ${b.t1}
  Base:                ${b.base}
  Shade 1 (shadow):    ${b.s1}
  Shade 2 (deepest):   ${b.s2}
Plus white (#FFFFFF) and ink black (#1A1A1A) for the logo only.

Subject: A single [OBJECT] shown in 3/4 view, centered in the frame, with a soft shadow ellipse beneath. The [OBJECT] displays the ${b.label} logo on its label plate.

Composition: object fills 75% of the frame, centered, transparent background.
Output: SVG and PNG at 1024×1024.`
  },
  {
    name: "Hero + Supporting Items Scene",
    desc: "Signature noon composition — a packaging hero with overlapping product items around it.",
    body: (b)=> `Flat vector illustration in the noon house style.
Style: monochromatic, geometric flat shapes, 3-plane shading (light/base/shadow), 45° diagonal hatching texture on side panels, sharp specular highlights on glossy surfaces, no outlines, strong silhouettes, soft cast shadow ellipses.

Marketplace: ${b.label}
Color ramp:
  ${b.t2} | ${b.t1} | ${b.base} | ${b.s1} | ${b.s2}

Hero element (front, center): [PACKAGE/BAG/BOX] with the ${b.label} logo prominently displayed on its label plate.

Supporting elements (3–6 items overlapping the hero, peeking from behind or sitting in front):
  - [ITEM 1]
  - [ITEM 2]
  - [ITEM 3]

Composition: tight crop, items fill the frame, balanced asymmetric pyramid silhouette, items overlap to create depth (none floating in isolation). Background: transparent.

Output: SVG (editable, layered per object) and PNG at 1200×900.`
  },
  {
    name: "Storefront / Location",
    desc: "Architecture brief — a building or storefront with surrounding scenery.",
    body: (b)=> `Flat vector illustration in the noon house style.
Style: monochromatic geometric architecture, front-facing or slight 3/4 perspective, 3-plane shading, 45° diagonal hatching on shadowed side wall, white windows with diagonal tint highlights, soft ground shadow.

Marketplace: ${b.label}
Color ramp: ${b.t2} | ${b.t1} | ${b.base} | ${b.s1} | ${b.s2}

Subject: A [STOREFRONT TYPE — modern 3-story building, small boutique, warehouse] for ${b.label}, with [palm trees / signage / awning] flanking it.

Composition: building fills central 60% of frame, vegetation flanks both sides, soft shadow at base. Transparent background.
Output: SVG and PNG at 1600×900.`
  },
  {
    name: "Spot Icon / Small Asset",
    desc: "Simplified illustration for tiny display sizes (64–256px). Reduces to 2–3 tones, no hatching.",
    body: (b)=> `Flat vector spot illustration in the noon house style. Simplified for small display sizes (64–256px).

Style: 2–3 tonal planes only (base + 1 shadow + optional 1 highlight), no hatching at this size, no logo, soft cast shadow ellipse.

Marketplace: ${b.label}
Colors:  base ${b.base}  ·  shadow ${b.s1}  ·  highlight ${b.t1}

Subject: [SINGLE OBJECT] shown 3/4 view, centered.
Output: SVG and PNG at 256×256, 128×128, and 64×64.`
  },
  {
    name: "Empty State / Onboarding",
    desc: "Friendly illustration for empty carts, success messages, or onboarding flows. More breathing room.",
    body: (b)=> `Flat vector illustration in the noon house style for an [empty state / onboarding screen / success message].

Style: monochromatic, friendly, geometric. More whitespace than hero illustrations — give the subject room to breathe. Single light source, 3-plane shading, optional 45° hatching on one accent plane.

Marketplace: ${b.label}
Color ramp: ${b.t2} | ${b.t1} | ${b.base} | ${b.s1} | ${b.s2}

Subject: A scene that represents [CONCEPT — empty cart, order delivered, no orders yet, wishlist saved]. Use 1–3 objects, no text within the illustration.

Composition: object(s) take up central 40–55% of frame, generous breathing room, centered.
Output: SVG and PNG at 800×600, transparent background.`
  },
  {
    name: "Anti-Prompts (negative prompts for AI tools)",
    desc: "Append these to AI generation tools (Midjourney, DALL·E, Stable Diffusion) to keep results on-brand.",
    body: (_)=> `Avoid: outlined cartoon style, hand-drawn wobbly lines, photorealism, 3D render, painterly textures, multiple hue families in one image, soft airbrush gradients, blurred drop shadows, dutch tilt, complex backgrounds, sky gradients, characters or human figures, text labels on products other than the logo plate.`
  }
];

function escAttr(s){ return s.replace(/`/g,"\\\\`").replace(/\\$/g,"\\\\$"); }

function renderPrompts(){
  const b = BRANDS[currentBrand];
  const acc = $("promptsAccordion"); acc.innerHTML = "";
  PROMPT_TEMPLATES.forEach((t, i)=>{
    const det = document.createElement("details");
    if (i === 0) det.open = true;
    const text = t.body(b);
    const summary = document.createElement("summary");
    summary.textContent = t.name;
    const body = document.createElement("div");
    body.className = "accordion-body";
    body.innerHTML = t.desc;
    const block = document.createElement("div");
    block.className = "prompt-block";
    block.textContent = text;
    const cb = document.createElement("button");
    cb.className = "prompt-copy";
    cb.textContent = "Copy";
    cb.onclick = ()=> copyText(text, "Prompt");
    block.appendChild(cb);
    body.appendChild(block);
    det.appendChild(summary); det.appendChild(body);
    acc.appendChild(det);
  });
}

function renderAll(){
  document.documentElement.style.setProperty("--brand-base", BRANDS[currentBrand].base);
  renderBrandSwitcher(); renderPalette(); renderComponents(); renderPrompts();
}

renderAll();
</script>
</body>
</html>
'''

with open(OUT_HTML, "w") as f:
    f.write(HTML)

size_kb = os.path.getsize(OUT_HTML) / 1024
print(f"Wrote standalone HTML: {OUT_HTML} ({size_kb:.1f} KB)")
print(f"Inlined {sum(len(v) for v in svg_data.values())} SVGs")
