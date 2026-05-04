# noon Illustration System — Style Fundamentals

A codified set of rules so any designer can produce on-brand illustrations consistently.

---

## 1. The Core Principle: Monochromatic per Marketplace

Every illustration uses **one brand hue rendered across a 5-tone tonal ramp** (lightest highlight → deepest shadow), plus white and a near-black ink for logos.

| Marketplace | Hue family | Base hex |
|---|---|---|
| noon | Yellow | `#FFCD00` |
| noon food | Pink | `#F47CA0` |
| Minutes | Red coral | `#F47C5A` |
| supermall | Indigo blue | `#4B4BCC` |
| nowNow | Orange | `#FF8533` |

**Never mix hues across marketplaces in the same illustration.** A "minutes" scene is entirely in the coral ramp; a "supermall" scene is entirely indigo. The only allowed cross-color exceptions are: white, ink black, and the marketplace's *logo accent color* (e.g. yellow text on supermall blue).

---

## 2. Shape Language

- **Geometric, slightly rounded.** Most forms reduce to rectangles, circles, ellipses, and rounded triangles. Avoid organic noise.
- **Flat with constructed depth.** No skeuomorphic gradients across a whole shape — instead, depth comes from stacked flat planes in different ramp tones.
- **Strong silhouettes.** Every object should be readable as a black silhouette before shading is applied.
- **Confident, simple contours.** No fussy outlines. Edges are defined by tonal contrast between adjacent shapes, not by a stroke.

---

## 3. Shading & Light

- **Single, consistent light source** — typically upper-left, sometimes upper-center.
- **3-plane shading model:**
  - Light plane → `tint_1`
  - Base plane → `base`
  - Shadow plane → `shade_1`
- **Specular highlights** (`tint_2` or `white`) appear as sharp geometric shapes on glossy/curved surfaces — small bands or dots, never soft blurs.
- **Cast shadows** are minimal; objects sit on a dark "ground line" or shadow that is the `shade_2` tone, often as a subtle ellipse.

---

## 4. Texture & Pattern

- **Diagonal hatching** (`shade_2` lines on a `base` field) is the signature texture. Used on:
  - Side panels of bags & packaging
  - The shaded side of buildings
  - Subtle background depth elements
- Hatching is always at a consistent angle (~45° upper-right to lower-left) and consistent line weight.
- **Brick / grid patterns** appear on architecture (windows, balconies).
- No noise, no grain, no painterly textures.

---

## 5. Composition

- **Hero + supporting items.** A scene is built around one clear hero element (the package/bag/storefront) with 3–6 supporting items arranged around it.
- **Overlapping stack.** Items overlap each other to create depth — never floating in isolation. The hero is in front; supporting items recede behind it.
- **Tight crops.** The composition fills the frame edge-to-edge with a small breathing margin. No vast empty backgrounds.
- **Balanced asymmetry.** Items are arranged in a roughly triangular or pyramid silhouette, with weight distributed but not perfectly mirrored.
- **Front + ¾ perspective.** Most objects are shown either dead-on or in a soft 3/4 view. Avoid extreme angles.

---

## 6. Logos & Branding

- Logos are **always centered on the hero packaging** (the box, bag, or label).
- Logo lock-up sits inside a contrasting plate:
  - **noon** → black wordmark on yellow base
  - **noon food** → black + pink wordmark on white plate, mounted on pink package
  - **Minutes** → white wordmark inside a red badge, on coral bag
  - **supermall** → yellow wordmark on blue square, on blue bag
  - **nowNow** → white wordmark inside a black triangle/pentagon, on orange bag

---

## 7. Object Categories per Marketplace

A quick reference for what kinds of items appear in each marketplace's illustrations:

- **noon (general):** boxes, parcels, electronics (headphones, devices), apparel (shoes, accessories), water bottle, lifestyle goods
- **noon food:** prepared food (pizza, donuts, cupcakes, burgers), drink cups, food packaging, takeout boxes
- **Minutes:** groceries (bread, eggs, tomatoes, bananas), paper bags, quick-buy essentials
- **supermall:** premium lifestyle (perfume, sunglasses, smartphones, earbuds, watches, fashion)
- **nowNow:** household + convenience (snacks, soap dispenser, small home items, drinks)

---

## 8. What to Avoid (Off-Brand)

- Multiple hues in one illustration (other than allowed neutrals/logo accents)
- Soft airbrush gradients or photorealistic shading
- Drop shadows with blur
- Outlined/cartoon-style stroke contours
- Hand-drawn wobbly lines
- Decorative patterns that aren't 45° hatching or simple grids
- Tilted/dutch-angle compositions
- Floating items with no overlap or grouping
- Complex backgrounds (skies, gradients, scenes behind the hero stack)

---

## 9. Production Checklist

Before shipping any new illustration, verify:

- [ ] Single marketplace hue used (plus allowed neutrals/accent)
- [ ] All 5 tones of the ramp are represented somewhere
- [ ] Light source is consistent (upper-left default)
- [ ] Hero element is present and centered
- [ ] 3–6 supporting items overlap the hero
- [ ] Diagonal hatching appears on at least one side plane
- [ ] Logo is correctly placed on hero packaging
- [ ] Composition fills the frame
- [ ] Silhouette test passes (recognizable in pure black)
- [ ] Exported as both SVG (editable) and PNG (preview)
