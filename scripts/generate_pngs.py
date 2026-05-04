"""Convert all SVG components to PNG previews."""
import os
import cairosvg

SVG_DIR = "/Users/tmundhra/Desktop/Desktop - IT-HGQKPHQT2H/Tamanna/outputs/noon-illustration-system/components"
PNG_DIR = "/Users/tmundhra/Desktop/Desktop - IT-HGQKPHQT2H/Tamanna/outputs/noon-illustration-system/png"

count = 0
errors = []
for root, dirs, files in os.walk(SVG_DIR):
    rel = os.path.relpath(root, SVG_DIR)
    target_dir = PNG_DIR if rel == "." else os.path.join(PNG_DIR, rel)
    os.makedirs(target_dir, exist_ok=True)
    for f in files:
        if f.endswith(".svg"):
            src = os.path.join(root, f)
            dst = os.path.join(target_dir, f.replace(".svg", ".png"))
            try:
                cairosvg.svg2png(url=src, write_to=dst, output_width=400, output_height=400)
                count += 1
            except Exception as e:
                errors.append((src, str(e)))

print(f"Converted {count} SVG → PNG")
if errors:
    print(f"Errors ({len(errors)}):")
    for s, e in errors[:5]:
        print(f"  {s}: {e}")
