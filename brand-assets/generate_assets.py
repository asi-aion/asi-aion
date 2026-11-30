from pathlib import Path
from itertools import count
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont


ROOT = Path(__file__).parent
PLUM = "#32062E"
RICH_PLUM = "#4A0A3F"
MAGENTA = "#4D0850"
INK = "#100D12"
WHITE = "#FFFFFF"
FONT_FILES = {
    400: Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
    700: Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
}
FONTS = {weight: TTFont(path) for weight, path in FONT_FILES.items()}
TEXT_IDS = count(1)


MARKS = {
    "aether": {
        "name": "AETHER",
        "tagline": "Infrastructure for Intelligence.",
        "description": (
            "AETHER's open hexagonal framework connects six distributed "
            "nodes through a shared structural core."
        ),
        "symbol": """
  <g id="aether-network" fill="none" stroke="var(--primary)" stroke-width="4"
     stroke-linecap="round" stroke-linejoin="round">
    <path d="M60 12 101.6 36v48L60 108 18.4 84V36Z"/>
    <path d="M60 12v28m41.6-4L77 50m24.6 34L77 70M60 108V80M18.4 84 43 70M18.4 36 43 50"/>
    <path d="m60 40 17 10v20L60 80 43 70V50Z" stroke="var(--secondary)"/>
  </g>
  <g id="aether-nodes" stroke="none">
    <path d="m60 5 6 7-6 7-6-7Zm47 27 8 4v8l-8 4-7-8Zm0 44 8 4v8l-8 4-7-8ZM60 101l6 7-6 7-6-7Zm-47-25 7 8-7 8-8-4v-8Zm0-44 8 4v8l-8 4-8-4v-8Z"
          fill="var(--accent)"/>
    <circle cx="60" cy="60" r="5" fill="var(--primary)"/>
  </g>""",
    },
    "aion": {
        "name": "AION",
        "tagline": "Engineered to Think.",
        "description": (
            "AION's faceted engine core draws three precise processing paths "
            "into a concentrated computational center."
        ),
        "symbol": """
  <g id="aion-engine" fill="none" stroke="var(--primary)" stroke-width="4"
     stroke-linecap="round" stroke-linejoin="round">
    <path d="M60 9 103 34v52l-43 25L17 86V34Z"/>
    <path d="M17 34h17l13 17m56-17H86L73 51M103 86H84L72 72M17 86h19l12-14M60 111V87"/>
    <path d="m48 51 12-7 12 7v18l-12 7-12-7Z" fill="var(--secondary)" stroke="var(--secondary)"/>
    <path d="m54 60 6-4 6 4v5l-6 4-6-4Z" fill="var(--accent)" stroke="var(--accent)" stroke-width="2"/>
  </g>
  <g id="aion-inputs" fill="var(--accent)" stroke="none">
    <path d="m13 29 5 3v6l-5 3-5-3v-6Zm94 0 5 3v6l-5 3-5-3v-6Zm0 47 5 3v6l-5 3-5-3v-6ZM60 105l5 3v6l-5 3-5-3v-6Z"/>
  </g>""",
    },
}


def colors(mode):
    if mode == "white":
        return {"primary": WHITE, "secondary": WHITE, "accent": WHITE}
    if mode == "black":
        return {"primary": "#000000", "secondary": "#000000", "accent": "#000000"}
    if mode == "monochrome":
        return {"primary": PLUM, "secondary": PLUM, "accent": PLUM}
    return {"primary": PLUM, "secondary": RICH_PLUM, "accent": MAGENTA}


def symbol(mark, palette, compact=False):
    colorset = colors(palette)
    artwork = MARKS[mark]["symbol"]
    for role, value in colorset.items():
        artwork = artwork.replace(f"var(--{role})", value)
    artwork = f'<g id="{mark}-symbol">{artwork}</g>'
    return artwork.replace('stroke-width="4"', 'stroke-width="6"') if compact else artwork


def outlined_text(text, x, y, font_size, fill, weight=400, spacing=0, anchor="start"):
    font = FONTS[weight]
    glyph_set = font.getGlyphSet()
    cmap = font.getBestCmap()
    metrics = font["hmtx"].metrics
    scale = font_size / font["head"].unitsPerEm
    advance = sum(metrics[cmap[ord(char)]][0] * scale for char in text)
    advance += max(0, len(text) - 1) * spacing
    if anchor == "middle":
        x -= advance / 2
    elif anchor == "end":
        x -= advance

    paths = []
    for char in text:
        glyph_name = cmap[ord(char)]
        glyph = glyph_set[glyph_name]
        pen = SVGPathPen(glyph_set)
        glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        path_data = pen.getCommands()
        if path_data:
            paths.append(f'<path d="{path_data}"/>')
        x += metrics[glyph_name][0] * scale + spacing
    return (
        f'<g id="outlined-text-{next(TEXT_IDS)}" fill="{fill}" stroke="none">'
        + "".join(paths)
        + "</g>"
    )


def wordmark(mark, x, y, scale=1, palette="color", include_tagline=True):
    colorset = colors(palette)
    name = MARKS[mark]["name"]
    tagline = MARKS[mark]["tagline"]
    contents = [
        outlined_text("ARYBIT", x, y, 13 * scale, colorset["primary"], 700, 3.1 * scale),
        outlined_text(name, x, y + 60 * scale, 57 * scale, colorset["primary"], 700, 4.4 * scale),
    ]
    if include_tagline:
        contents.append(
            outlined_text(tagline, x, y + 87 * scale, 13 * scale, colorset["primary"], 400, 0.3 * scale)
        )
    return f'<g id="{mark}-wordmark">{"".join(contents)}</g>'


def svg(mark, title, description, viewbox, width, height, contents):
    contents = "\n".join(line.rstrip() for line in contents.splitlines())
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" version="1.1"
     width="{width}" height="{height}" viewBox="{viewbox}">
  <title>{escape(title)}</title>
  <desc>{escape(description)}</desc>
{contents}
</svg>
'''


def save(mark, filename, title, contents, viewbox="0 0 500 150", width=1000, height=300):
    destination = ROOT / mark / filename
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        svg(mark, title, MARKS[mark]["description"], viewbox, width, height, contents),
        encoding="utf-8",
    )


for mark, data in MARKS.items():
    folder = ROOT / mark
    folder.mkdir(parents=True, exist_ok=True)
    save(mark, f"{mark}-symbol.svg", f"ARYBIT {data['name']} symbol",
         symbol(mark, "color"), "0 0 120 120", 240, 240)
    save(mark, f"{mark}-icon.svg", f"ARYBIT {data['name']} app icon",
         symbol(mark, "color", compact=True), "0 0 120 120", 64, 64)

    primary = symbol(mark, "color") + wordmark(mark, 150, 45, 1, "color")
    save(mark, f"{mark}-logo-primary.svg", f"ARYBIT {data['name']} primary logo",
         primary, width=1000, height=300)
    horizontal = symbol(mark, "color") + wordmark(
        mark, 150, 45, 1, "color", include_tagline=False
    )
    save(mark, f"{mark}-logo-horizontal.svg", f"ARYBIT {data['name']} horizontal logo",
         horizontal)
    vertical = f"""
<g transform="translate(190 12)">{symbol(mark, "color")}</g>
<g id="{mark}-vertical-wordmark">
  {outlined_text("ARYBIT", 250, 167, 12, PLUM, 700, 3, "middle")}
  {outlined_text(data['name'], 250, 224, 53, PLUM, 700, 4, "middle")}
  {outlined_text(data['tagline'], 250, 251, 13, PLUM, 400, 0.3, "middle")}
</g>"""
    save(mark, f"{mark}-logo-vertical.svg", f"ARYBIT {data['name']} vertical logo",
         vertical, "0 0 500 280", 500, 280)
    save(mark, f"{mark}-wordmark.svg", f"ARYBIT {data['name']} wordmark",
         wordmark(mark, 24, 42, 1.25, "color", include_tagline=False),
         "0 0 420 125", 840, 250)

    for mode in ("white", "black", "monochrome"):
        artwork = symbol(mark, mode) + wordmark(mark, 150, 45, 1, mode)
        save(mark, f"{mark}-{mode}.svg", f"ARYBIT {data['name']} {mode} logo",
             artwork)


comparison = f'''<g id="comparison-sheet">
  <rect x="0" y="0" width="1200" height="680" fill="#FFFFFF"/>
  {outlined_text("ARYBIT SUPER INTELLIGENCE", 600, 62, 16, INK, 700, 4, "middle")}
  {outlined_text("MATTER → ENERGY → INTELLIGENCE → PROSPERITY", 600, 94, 12, PLUM, 400, 2, "middle")}
  <path d="M600 130v470" stroke="#E8E2E8" stroke-width="1"/>
  <g transform="translate(70 175) scale(1.05)">
    {symbol("aether", "color")}
    {wordmark("aether", 155, 44, 1.12, "color")}
  </g>
  <g transform="translate(670 175) scale(1.05)">
    {symbol("aion", "color")}
    {wordmark("aion", 155, 44, 1.12, "color")}
  </g>
  {outlined_text("INTELLIGENCE INFRASTRUCTURE", 310, 405, 11, INK, 400, 2, "middle")}
  {outlined_text("INTELLIGENCE ENGINE", 910, 405, 11, INK, 400, 2, "middle")}
  <path d="M140 440h340M740 440h340" stroke="#E8E2E8" stroke-width="1"/>
  {outlined_text("Infrastructure for Intelligence.", 310, 482, 18, RICH_PLUM, 700, 0, "middle")}
  {outlined_text("Engineered to Think.", 910, 482, 18, RICH_PLUM, 700, 0, "middle")}
  {outlined_text("OPEN SYSTEM  ·  CONNECTED NODES  ·  SHARED STRUCTURE", 310, 542, 12, INK, 400, 0, "middle")}
  {outlined_text("FOCUSED COMPUTE  ·  INWARD PATHS  ·  ENGINE CORE", 910, 542, 12, INK, 400, 0, "middle")}
  {outlined_text("AETHER CONNECTS THE ECOSYSTEM  /  AION POWERS ITS INTELLIGENCE", 600, 630, 11, "#756C76", 400, 1.5, "middle")}
</g>'''
comparison_path = ROOT / "documentation" / "brand-comparison.svg"
comparison_path.parent.mkdir(parents=True, exist_ok=True)
comparison_path.write_text(
    svg("comparison", "ARYBIT AETHER and AION identity comparison",
        "A side-by-side comparison of the AETHER infrastructure identity and AION engine identity.",
        "0 0 1200 680", 1200, 680, comparison),
    encoding="utf-8",
)
