"""Generate the noon illustration starter SVG component library.

Generates per-brand SVG files with colors baked into the fill attributes,
so the SVGs render correctly in any viewer/converter.

Output: /Users/tmundhra/Desktop/Desktop - IT-HGQKPHQT2H/Tamanna/outputs/noon-illustration-system/components/<brand>/*.svg
"""

import os
import shutil

OUT_DIR = "/Users/tmundhra/Desktop/Desktop - IT-HGQKPHQT2H/Tamanna/outputs/noon-illustration-system/components"

os.makedirs(OUT_DIR, exist_ok=True)

# Brand color ramps
BRANDS = {
    "noon":      {"t2":"#FFF2A8","t1":"#FFE066","b":"#FFCD00","s1":"#E8A500","s2":"#B27800",
                  "logo_text":"noon", "logo_text_color":"#1A1A1A", "logo_bg":"#FFFFFF"},
    "noon-food": {"t2":"#FFE5EE","t1":"#FFB3C9","b":"#F47CA0","s1":"#E94679","s2":"#B71F4F",
                  "logo_text":"noon", "logo_text_color":"#1A1A1A", "logo_bg":"#FFFFFF"},
    "minutes":   {"t2":"#FFD4B8","t1":"#FFB088","b":"#F47C5A","s1":"#D54B33","s2":"#8B2A1F",
                  "logo_text":"MINUTES", "logo_text_color":"#FFFFFF", "logo_bg":"#E63223"},
    "supermall": {"t2":"#D6D6F5","t1":"#9999E5","b":"#4B4BCC","s1":"#2E2E99","s2":"#1A1A66",
                  "logo_text":"supermall", "logo_text_color":"#FFD700", "logo_bg":"#4B4BCC"},
    "nownow":    {"t2":"#FFE0B5","t1":"#FFB870","b":"#FF8533","s1":"#E0651A","s2":"#8C3D0F",
                  "logo_text":"nowNow", "logo_text_color":"#FFFFFF", "logo_bg":"#1A1A1A"},
}

WHITE = "#FFFFFF"
INK = "#1A1A1A"


def hatch_defs(s2):
    """Diagonal hatching pattern using shade_2 color."""
    return f'''<defs>
  <pattern id="hatch" patternUnits="userSpaceOnUse" width="8" height="8" patternTransform="rotate(-45)">
    <line x1="0" y1="0" x2="0" y2="8" stroke="{s2}" stroke-width="2"/>
  </pattern>
</defs>'''


def svg_open(viewbox="0 0 400 400"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" width="400" height="400">'


def svg_close():
    return '</svg>'


# -----------------------------------------------------------------------------
# COMPONENT BUILDERS
# Each takes a brand dict and returns a complete SVG string.
# -----------------------------------------------------------------------------

def package_box(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="360" rx="140" ry="14" fill="{s2}" opacity="0.25"/>
  <polygon points="320,140 380,170 380,330 320,360" fill="{s1}"/>
  <polygon points="320,140 380,170 380,330 320,360" fill="url(#hatch)" opacity="0.55"/>
  <polygon points="80,110 200,60 320,110 200,160" fill="{t1}"/>
  <polygon points="80,110 320,110 320,360 80,360" fill="{b}"/>
  <rect x="80" y="220" width="240" height="22" fill="{s1}"/>
  <rect x="80" y="220" width="240" height="3" fill="{t1}"/>
  <rect x="130" y="135" width="140" height="70" fill="{B["logo_bg"]}" rx="4"/>
  <text x="200" y="180" font-family="Helvetica, Arial, sans-serif" font-weight="900"
        font-size="30" text-anchor="middle" fill="{B["logo_text_color"]}">{B["logo_text"]}</text>
  <polygon points="80,110 200,60 320,110 200,160" fill="{t2}" opacity="0.35"/>
'''
    return svg_open() + hatch_defs(s2) + body + svg_close()


def paper_bag(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="370" rx="130" ry="12" fill="{s2}" opacity="0.25"/>
  <path d="M 90 140 L 310 140 L 320 360 L 80 360 Z" fill="{b}"/>
  <path d="M 250 140 L 310 140 L 320 360 L 260 360 Z" fill="{s1}"/>
  <path d="M 250 140 L 310 140 L 320 360 L 260 360 Z" fill="url(#hatch)" opacity="0.45"/>
  <rect x="90" y="140" width="220" height="14" fill="{t1}"/>
  <path d="M 130 140 Q 130 90 170 90 Q 210 90 210 140" stroke="{s1}" stroke-width="8" fill="none" stroke-linecap="round"/>
  <path d="M 200 140 Q 200 90 240 90 Q 280 90 280 140" stroke="{s1}" stroke-width="8" fill="none" stroke-linecap="round"/>
  <rect x="130" y="210" width="140" height="80" fill="{B["logo_bg"]}" rx="6"/>
  <text x="200" y="260" font-family="Helvetica, Arial, sans-serif" font-weight="900"
        font-size="22" text-anchor="middle" fill="{B["logo_text_color"]}">{B["logo_text"]}</text>
  <line x1="200" y1="155" x2="205" y2="358" stroke="{s1}" stroke-width="2" opacity="0.4"/>
'''
    return svg_open() + hatch_defs(s2) + body + svg_close()


def bottle(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="370" rx="60" ry="8" fill="{s2}" opacity="0.3"/>
  <path d="M 160 130 Q 160 110 175 105 L 175 80 Q 175 70 200 70 Q 225 70 225 80 L 225 105 Q 240 110 240 130 L 240 350 Q 240 365 225 365 L 175 365 Q 160 365 160 350 Z" fill="{b}"/>
  <path d="M 220 130 L 240 130 L 240 350 Q 240 365 225 365 L 215 365 Z" fill="{s1}"/>
  <rect x="175" y="60" width="50" height="20" fill="{s2}" rx="3"/>
  <rect x="175" y="60" width="50" height="6" fill="{INK}" rx="3"/>
  <rect x="170" y="160" width="8" height="160" fill="{t2}" rx="4" opacity="0.85"/>
  <rect x="160" y="200" width="80" height="80" fill="{WHITE}"/>
  <rect x="160" y="200" width="80" height="14" fill="{s1}"/>
  <rect x="160" y="266" width="80" height="14" fill="{s1}"/>
'''
    return svg_open() + body + svg_close()


def donut(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="320" rx="120" ry="14" fill="{s2}" opacity="0.25"/>
  <circle cx="200" cy="220" r="120" fill="{s1}"/>
  <circle cx="200" cy="210" r="120" fill="{b}"/>
  <path d="M 80 210 Q 80 250 110 250 Q 130 250 140 230 L 140 210 Z" fill="{t1}"/>
  <path d="M 320 210 Q 320 240 290 240 Q 270 240 260 220 L 260 210 Z" fill="{t1}"/>
  <path d="M 140 110 Q 200 90 260 110 L 260 130 Q 230 120 200 120 Q 170 120 140 130 Z" fill="{t1}"/>
  <circle cx="200" cy="210" r="35" fill="{s2}"/>
  <circle cx="200" cy="205" r="35" fill="{s1}"/>
  <rect x="155" y="145" width="6" height="14" fill="{WHITE}" rx="2" transform="rotate(20 158 152)"/>
  <rect x="245" y="155" width="6" height="14" fill="{WHITE}" rx="2" transform="rotate(-30 248 162)"/>
  <rect x="170" y="265" width="6" height="14" fill="{WHITE}" rx="2" transform="rotate(45 173 272)"/>
  <rect x="240" y="255" width="6" height="14" fill="{WHITE}" rx="2" transform="rotate(-15 243 262)"/>
  <rect x="125" y="200" width="6" height="14" fill="{WHITE}" rx="2" transform="rotate(70 128 207)"/>
  <rect x="270" y="195" width="6" height="14" fill="{WHITE}" rx="2" transform="rotate(60 273 202)"/>
'''
    return svg_open() + body + svg_close()


def sneaker(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="320" rx="160" ry="10" fill="{s2}" opacity="0.25"/>
  <path d="M 50 280 L 350 270 Q 360 305 340 310 L 60 310 Q 45 305 50 280 Z" fill="{s2}"/>
  <path d="M 50 270 L 350 260 Q 358 280 340 285 L 60 290 Q 45 285 50 270 Z" fill="{WHITE}"/>
  <path d="M 90 270 Q 75 220 100 180 Q 130 140 200 145 Q 280 150 320 200 Q 345 230 350 270 Z" fill="{b}"/>
  <path d="M 280 200 Q 320 215 340 250 Q 345 265 320 270 L 270 270 Q 250 250 260 220 Z" fill="{s1}"/>
  <path d="M 120 200 Q 130 175 160 165 Q 200 160 230 175 Q 240 200 230 240 L 130 245 Z" fill="{t1}"/>
  <line x1="150" y1="195" x2="220" y2="195" stroke="{WHITE}" stroke-width="4"/>
  <line x1="145" y1="215" x2="225" y2="210" stroke="{WHITE}" stroke-width="4"/>
  <line x1="140" y1="235" x2="225" y2="225" stroke="{WHITE}" stroke-width="4"/>
  <path d="M 250 250 Q 230 220 255 200 L 280 200 Q 270 230 290 250 Z" fill="{WHITE}"/>
  <path d="M 75 245 L 105 245 L 105 270 L 75 270 Z" fill="url(#hatch)" opacity="0.6"/>
'''
    return svg_open() + hatch_defs(s2) + body + svg_close()


def headphones(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="360" rx="140" ry="12" fill="{s2}" opacity="0.25"/>
  <path d="M 100 220 Q 100 80 200 80 Q 300 80 300 220" fill="none" stroke="{s1}" stroke-width="22" stroke-linecap="round"/>
  <path d="M 100 220 Q 100 80 200 80 Q 300 80 300 220" fill="none" stroke="{b}" stroke-width="14" stroke-linecap="round"/>
  <ellipse cx="95" cy="240" rx="65" ry="80" fill="{s1}"/>
  <ellipse cx="95" cy="235" rx="55" ry="70" fill="{b}"/>
  <ellipse cx="95" cy="235" rx="35" ry="50" fill="{s2}"/>
  <ellipse cx="80" cy="215" rx="10" ry="20" fill="{t1}" opacity="0.7"/>
  <ellipse cx="305" cy="240" rx="65" ry="80" fill="{s1}"/>
  <ellipse cx="305" cy="235" rx="55" ry="70" fill="{b}"/>
  <ellipse cx="305" cy="235" rx="35" ry="50" fill="{s2}"/>
  <ellipse cx="290" cy="215" rx="10" ry="20" fill="{t1}" opacity="0.7"/>
  <circle cx="95" cy="235" r="12" fill="{WHITE}"/>
  <circle cx="305" cy="235" r="12" fill="{WHITE}"/>
'''
    return svg_open() + body + svg_close()


def building(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="378" rx="180" ry="8" fill="{s2}" opacity="0.2"/>
  <rect x="280" y="80" width="60" height="290" fill="{s1}"/>
  <rect x="280" y="80" width="60" height="290" fill="url(#hatch)" opacity="0.5"/>
  <rect x="80" y="80" width="200" height="290" fill="{b}"/>
  <rect x="80" y="80" width="260" height="20" fill="{t1}"/>
  <rect x="80" y="170" width="260" height="8" fill="{s1}"/>
  <rect x="80" y="250" width="260" height="8" fill="{s1}"/>
  <rect x="100" y="115" width="50" height="40" fill="{WHITE}"/>
  <rect x="160" y="115" width="50" height="40" fill="{WHITE}"/>
  <rect x="220" y="115" width="50" height="40" fill="{WHITE}"/>
  <polygon points="100,115 130,115 100,135" fill="{t2}"/>
  <polygon points="160,115 190,115 160,135" fill="{t2}"/>
  <polygon points="220,115 250,115 220,135" fill="{t2}"/>
  <rect x="95" y="190" width="170" height="50" fill="{t1}"/>
  <rect x="95" y="190" width="170" height="6" fill="{s1}"/>
  <line x1="115" y1="200" x2="115" y2="240" stroke="{WHITE}" stroke-width="3"/>
  <line x1="145" y1="200" x2="145" y2="240" stroke="{WHITE}" stroke-width="3"/>
  <line x1="175" y1="200" x2="175" y2="240" stroke="{WHITE}" stroke-width="3"/>
  <line x1="205" y1="200" x2="205" y2="240" stroke="{WHITE}" stroke-width="3"/>
  <line x1="235" y1="200" x2="235" y2="240" stroke="{WHITE}" stroke-width="3"/>
  <rect x="100" y="280" width="80" height="80" fill="{WHITE}"/>
  <rect x="100" y="280" width="80" height="14" fill="{s1}"/>
  <rect x="200" y="280" width="60" height="90" fill="{s1}"/>
  <rect x="208" y="290" width="20" height="80" fill="{s2}"/>
  <rect x="232" y="290" width="20" height="80" fill="{s2}"/>
  <circle cx="120" cy="290" r="3" fill="{t2}"/>
  <circle cx="140" cy="290" r="3" fill="{t2}"/>
  <circle cx="160" cy="290" r="3" fill="{t2}"/>
'''
    return svg_open() + hatch_defs(s2) + body + svg_close()


def palm_tree(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="378" rx="60" ry="6" fill="{s2}" opacity="0.25"/>
  <path d="M 190 370 Q 180 280 195 200 Q 200 150 205 100" stroke="{s1}" stroke-width="22" fill="none" stroke-linecap="round"/>
  <path d="M 190 370 Q 180 280 195 200 Q 200 150 205 100" stroke="{b}" stroke-width="12" fill="none" stroke-linecap="round"/>
  <line x1="180" y1="320" x2="200" y2="320" stroke="{s2}" stroke-width="3"/>
  <line x1="183" y1="270" x2="200" y2="270" stroke="{s2}" stroke-width="3"/>
  <line x1="190" y1="220" x2="205" y2="220" stroke="{s2}" stroke-width="3"/>
  <line x1="195" y1="170" x2="208" y2="170" stroke="{s2}" stroke-width="3"/>
  <path d="M 200 100 Q 130 80 70 100 Q 100 110 200 110 Z" fill="{s1}"/>
  <path d="M 200 100 Q 270 80 330 100 Q 300 110 200 110 Z" fill="{b}"/>
  <path d="M 200 100 Q 110 110 50 150 Q 90 145 195 115 Z" fill="{b}"/>
  <path d="M 200 100 Q 290 110 350 150 Q 310 145 205 115 Z" fill="{s1}"/>
  <path d="M 200 100 Q 200 60 200 30 Q 215 70 215 110 Z" fill="{t1}"/>
  <line x1="195" y1="105" x2="80" y2="100" stroke="{t1}" stroke-width="2" opacity="0.7"/>
  <line x1="205" y1="105" x2="320" y2="100" stroke="{t1}" stroke-width="2" opacity="0.7"/>
  <circle cx="195" cy="115" r="9" fill="{s2}"/>
  <circle cx="210" cy="120" r="9" fill="{s2}"/>
'''
    return svg_open() + body + svg_close()


def smartphone(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="370" rx="80" ry="6" fill="{s2}" opacity="0.25"/>
  <rect x="135" y="60" width="135" height="305" rx="22" fill="{s1}"/>
  <rect x="125" y="55" width="135" height="305" rx="22" fill="{b}"/>
  <rect x="140" y="80" width="105" height="255" rx="6" fill="{s2}"/>
  <polygon points="140,80 245,80 245,110 140,180" fill="{s1}" opacity="0.6"/>
  <circle cx="192" cy="73" r="4" fill="{INK}"/>
  <rect x="215" y="80" width="35" height="45" rx="8" fill="{s2}"/>
  <circle cx="225" cy="92" r="6" fill="{INK}"/>
  <circle cx="240" cy="92" r="6" fill="{INK}"/>
  <circle cx="225" cy="108" r="6" fill="{INK}"/>
  <circle cx="240" cy="108" r="6" fill="{INK}"/>
  <rect x="123" y="130" width="4" height="35" fill="{s2}"/>
  <rect x="125" y="55" width="5" height="305" rx="2" fill="{t1}" opacity="0.8"/>
'''
    return svg_open() + body + svg_close()


def apple(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="345" rx="90" ry="8" fill="{s2}" opacity="0.3"/>
  <path d="M 200 130 Q 130 130 110 220 Q 100 320 200 335 Q 300 320 290 220 Q 270 130 200 130 Z" fill="{b}"/>
  <path d="M 250 145 Q 290 165 290 220 Q 300 320 200 335 Q 240 320 250 220 Q 240 165 250 145 Z" fill="{s1}"/>
  <ellipse cx="160" cy="180" rx="22" ry="40" fill="{t2}" opacity="0.85"/>
  <ellipse cx="155" cy="170" rx="10" ry="20" fill="{WHITE}" opacity="0.9"/>
  <path d="M 200 130 Q 205 105 220 95" stroke="{s2}" stroke-width="8" fill="none" stroke-linecap="round"/>
  <path d="M 220 100 Q 250 85 270 105 Q 250 125 220 110 Z" fill="{s1}"/>
  <path d="M 222 105 Q 245 95 265 108" stroke="{s2}" stroke-width="2" fill="none"/>
'''
    return svg_open() + body + svg_close()


def pizza_slice(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="345" rx="120" ry="8" fill="{s2}" opacity="0.3"/>
  <path d="M 200 80 L 80 320 L 320 320 Z" fill="{b}"/>
  <path d="M 80 320 L 320 320 L 305 340 L 95 340 Z" fill="{s1}"/>
  <path d="M 80 320 L 320 320 L 305 340 L 95 340 Z" fill="url(#hatch)" opacity="0.4"/>
  <path d="M 90 305 Q 110 295 130 305 Q 160 295 180 305 Q 210 295 240 305 Q 270 295 290 305 Q 310 295 320 320 L 80 320 Z" fill="{t1}"/>
  <circle cx="160" cy="240" r="20" fill="{s2}"/>
  <circle cx="155" cy="235" r="18" fill="{s1}"/>
  <circle cx="240" cy="240" r="20" fill="{s2}"/>
  <circle cx="235" cy="235" r="18" fill="{s1}"/>
  <circle cx="200" cy="180" r="16" fill="{s2}"/>
  <circle cx="195" cy="175" r="14" fill="{s1}"/>
  <circle cx="195" cy="290" r="14" fill="{s2}"/>
  <circle cx="190" cy="285" r="12" fill="{s1}"/>
  <path d="M 200 80 L 130 220 Q 160 215 175 175 Z" fill="{t2}" opacity="0.4"/>
'''
    return svg_open() + hatch_defs(s2) + body + svg_close()


def cupcake(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="370" rx="100" ry="8" fill="{s2}" opacity="0.3"/>
  <path d="M 110 230 L 290 230 L 270 360 L 130 360 Z" fill="{s1}"/>
  <line x1="135" y1="240" x2="142" y2="355" stroke="{s2}" stroke-width="3"/>
  <line x1="170" y1="240" x2="172" y2="355" stroke="{s2}" stroke-width="3"/>
  <line x1="200" y1="240" x2="200" y2="358" stroke="{s2}" stroke-width="3"/>
  <line x1="230" y1="240" x2="228" y2="355" stroke="{s2}" stroke-width="3"/>
  <line x1="265" y1="240" x2="258" y2="355" stroke="{s2}" stroke-width="3"/>
  <rect x="105" y="220" width="190" height="20" fill="{s2}"/>
  <path d="M 120 230 Q 150 130 200 130 Q 250 130 280 230 Z" fill="{b}"/>
  <path d="M 140 200 Q 165 150 200 150 Q 235 150 260 200 Q 240 215 200 215 Q 160 215 140 200 Z" fill="{t1}"/>
  <path d="M 165 175 Q 180 145 200 145 Q 220 145 235 175 Q 220 188 200 188 Q 180 188 165 175 Z" fill="{t2}"/>
  <circle cx="200" cy="135" r="14" fill="{s2}"/>
  <circle cx="195" cy="130" r="14" fill="{s1}"/>
  <ellipse cx="190" cy="125" rx="4" ry="6" fill="{WHITE}"/>
  <path d="M 200 122 Q 215 100 230 95" stroke="{s2}" stroke-width="3" fill="none"/>
'''
    return svg_open() + body + svg_close()


def sunglasses(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="320" rx="160" ry="8" fill="{s2}" opacity="0.25"/>
  <rect x="180" y="180" width="40" height="14" fill="{s1}"/>
  <ellipse cx="120" cy="200" rx="80" ry="55" fill="{s2}"/>
  <ellipse cx="120" cy="200" rx="70" ry="46" fill="{s1}"/>
  <ellipse cx="120" cy="200" rx="62" ry="40" fill="{b}"/>
  <ellipse cx="280" cy="200" rx="80" ry="55" fill="{s2}"/>
  <ellipse cx="280" cy="200" rx="70" ry="46" fill="{s1}"/>
  <ellipse cx="280" cy="200" rx="62" ry="40" fill="{b}"/>
  <ellipse cx="100" cy="185" rx="20" ry="14" fill="{t2}" opacity="0.85"/>
  <ellipse cx="260" cy="185" rx="20" ry="14" fill="{t2}" opacity="0.85"/>
  <ellipse cx="95" cy="180" rx="8" ry="6" fill="{WHITE}"/>
  <ellipse cx="255" cy="180" rx="8" ry="6" fill="{WHITE}"/>
  <path d="M 200 200 L 360 175" stroke="{s1}" stroke-width="10" stroke-linecap="round"/>
  <path d="M 200 200 L 40 175" stroke="{s1}" stroke-width="10" stroke-linecap="round"/>
'''
    return svg_open() + body + svg_close()


def perfume(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="370" rx="80" ry="8" fill="{s2}" opacity="0.3"/>
  <rect x="180" y="50" width="40" height="40" fill="{s2}" rx="3"/>
  <rect x="180" y="50" width="40" height="10" fill="{INK}" rx="3"/>
  <rect x="190" y="90" width="20" height="14" fill="{s1}"/>
  <rect x="170" y="104" width="60" height="22" fill="{s1}"/>
  <path d="M 130 130 L 270 130 L 280 360 L 120 360 Z" fill="{b}"/>
  <path d="M 230 130 L 270 130 L 280 360 L 240 360 Z" fill="{s1}"/>
  <rect x="135" y="150" width="14" height="180" fill="{t2}" opacity="0.85"/>
  <rect x="150" y="220" width="100" height="80" fill="{WHITE}"/>
  <rect x="150" y="220" width="100" height="6" fill="{s1}"/>
  <rect x="150" y="294" width="100" height="6" fill="{s1}"/>
  <text x="200" y="265" font-family="Helvetica, Arial, sans-serif" font-weight="700"
        font-size="20" text-anchor="middle" fill="{INK}">SCENT</text>
'''
    return svg_open() + body + svg_close()


def bread(B):
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="200" cy="320" rx="170" ry="10" fill="{s2}" opacity="0.25"/>
  <path d="M 50 240 Q 50 180 110 180 L 290 180 Q 350 180 350 240 Q 350 290 290 290 L 110 290 Q 50 290 50 240 Z" fill="{b}"/>
  <path d="M 50 250 Q 50 290 110 290 L 290 290 Q 350 290 350 250 Q 320 285 200 285 Q 80 285 50 250 Z" fill="{s1}"/>
  <path d="M 80 200 Q 130 188 200 188 Q 270 188 320 200 Q 270 195 200 195 Q 130 195 80 200 Z" fill="{t1}"/>
  <path d="M 90 220 Q 100 240 90 260" stroke="{s2}" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M 150 215 Q 160 240 150 265" stroke="{s2}" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M 210 215 Q 220 240 210 265" stroke="{s2}" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M 270 215 Q 280 240 270 265" stroke="{s2}" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M 320 220 Q 330 240 320 260" stroke="{s2}" stroke-width="5" fill="none" stroke-linecap="round"/>
  <ellipse cx="60" cy="240" rx="10" ry="35" fill="{t2}" opacity="0.7"/>
'''
    return svg_open() + body + svg_close()


# -----------------------------------------------------------------------------
# Hero composition: combines several components in classic noon style
# -----------------------------------------------------------------------------

def hero_composition(B):
    """A signature composition: bag/box hero with surrounding products.
    This demonstrates the 'hero + supporting items' rule from the style guide."""
    t2, t1, b, s1, s2 = B["t2"], B["t1"], B["b"], B["s1"], B["s2"]
    body = f'''
  <ellipse cx="300" cy="500" rx="280" ry="20" fill="{s2}" opacity="0.2"/>
  <!-- Background back item: bottle (peeking behind on right) -->
  <g transform="translate(350,80) scale(0.5)">
    <path d="M 160 130 Q 160 110 175 105 L 175 80 Q 175 70 200 70 Q 225 70 225 80 L 225 105 Q 240 110 240 130 L 240 350 Q 240 365 225 365 L 175 365 Q 160 365 160 350 Z" fill="{b}"/>
    <path d="M 220 130 L 240 130 L 240 350 Q 240 365 225 365 L 215 365 Z" fill="{s1}"/>
    <rect x="175" y="60" width="50" height="20" fill="{s2}" rx="3"/>
    <rect x="160" y="200" width="80" height="60" fill="{WHITE}"/>
  </g>
  <!-- Background back item: building (peeking behind on far left) -->
  <g transform="translate(-30,150) scale(0.45)">
    <rect x="80" y="80" width="200" height="290" fill="{s1}"/>
    <rect x="100" y="115" width="50" height="40" fill="{WHITE}"/>
    <rect x="160" y="115" width="50" height="40" fill="{WHITE}"/>
    <rect x="220" y="115" width="50" height="40" fill="{WHITE}"/>
  </g>
  <!-- HERO: paper bag center -->
  <g transform="translate(120,120)">
    <path d="M 90 140 L 310 140 L 320 360 L 80 360 Z" fill="{b}"/>
    <path d="M 250 140 L 310 140 L 320 360 L 260 360 Z" fill="{s1}"/>
    <path d="M 250 140 L 310 140 L 320 360 L 260 360 Z" fill="url(#hatch)" opacity="0.45"/>
    <rect x="90" y="140" width="220" height="14" fill="{t1}"/>
    <path d="M 130 140 Q 130 90 170 90 Q 210 90 210 140" stroke="{s1}" stroke-width="8" fill="none" stroke-linecap="round"/>
    <path d="M 200 140 Q 200 90 240 90 Q 280 90 280 140" stroke="{s1}" stroke-width="8" fill="none" stroke-linecap="round"/>
    <rect x="130" y="210" width="140" height="80" fill="{B["logo_bg"]}" rx="6"/>
    <text x="200" y="260" font-family="Helvetica, Arial, sans-serif" font-weight="900"
          font-size="22" text-anchor="middle" fill="{B["logo_text_color"]}">{B["logo_text"]}</text>
  </g>
  <!-- Front-left item: apple/produce -->
  <g transform="translate(-20,330) scale(0.5)">
    <path d="M 200 130 Q 130 130 110 220 Q 100 320 200 335 Q 300 320 290 220 Q 270 130 200 130 Z" fill="{b}"/>
    <path d="M 250 145 Q 290 165 290 220 Q 300 320 200 335 Q 240 320 250 220 Q 240 165 250 145 Z" fill="{s1}"/>
    <ellipse cx="160" cy="180" rx="22" ry="40" fill="{t2}" opacity="0.85"/>
    <path d="M 200 130 Q 205 105 220 95" stroke="{s2}" stroke-width="8" fill="none" stroke-linecap="round"/>
    <path d="M 220 100 Q 250 85 270 105 Q 250 125 220 110 Z" fill="{s1}"/>
  </g>
  <!-- Front-right item: bottle small -->
  <g transform="translate(440,300) scale(0.45)">
    <path d="M 160 130 Q 160 110 175 105 L 175 80 Q 175 70 200 70 Q 225 70 225 80 L 225 105 Q 240 110 240 130 L 240 350 Q 240 365 225 365 L 175 365 Q 160 365 160 350 Z" fill="{b}"/>
    <path d="M 220 130 L 240 130 L 240 350 Q 240 365 225 365 L 215 365 Z" fill="{s1}"/>
    <rect x="175" y="60" width="50" height="20" fill="{s2}" rx="3"/>
    <rect x="160" y="200" width="80" height="80" fill="{WHITE}"/>
  </g>
'''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 540" width="600" height="540">{hatch_defs(s2)}{body}</svg>'


COMPONENTS = {
    "package-box": package_box,
    "paper-bag": paper_bag,
    "bottle": bottle,
    "donut": donut,
    "sneaker": sneaker,
    "headphones": headphones,
    "building": building,
    "palm-tree": palm_tree,
    "smartphone": smartphone,
    "apple": apple,
    "pizza-slice": pizza_slice,
    "cupcake": cupcake,
    "sunglasses": sunglasses,
    "perfume": perfume,
    "bread": bread,
    "hero-composition": hero_composition,
}

if __name__ == "__main__":
    total = 0
    for brand_name, theme in BRANDS.items():
        bdir = f"{OUT_DIR}/{brand_name}"
        os.makedirs(bdir, exist_ok=True)
        for comp_name, fn in COMPONENTS.items():
            svg = fn(theme)
            with open(f"{bdir}/{comp_name}.svg", "w") as f:
                f.write(svg)
            total += 1
    print(f"Generated {total} themed SVG files ({len(COMPONENTS)} components × {len(BRANDS)} brands)")
