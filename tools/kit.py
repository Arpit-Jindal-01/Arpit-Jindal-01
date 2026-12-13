"""Tiny typesetting kit: turns text into SVG outlines so every visitor sees the
same typography (GitHub renders README SVGs as images, so web fonts can't load)."""
import base64, io
from fontTools.ttLib import TTFont, TTCollection
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image, ImageOps

S = "/System/Library/Fonts/Supplemental/"
PAPER, INK, RED, BEIGE = "#EEE9DF", "#181818", "#B74730", "#D1C9B9"

def _ttc(p, i): return TTCollection(p).fonts[i]
FONTS = {
    "didot": _ttc(S + "Didot.ttc", 0),
    "didot-i": _ttc(S + "Didot.ttc", 1),
    "didot-b": _ttc(S + "Didot.ttc", 2),
    "cond": _ttc(S + "Futura.ttc", 3),
    "cond-x": _ttc(S + "Futura.ttc", 4),
    "mono": TTFont(S + "Courier New.ttf"),
    "mono-b": TTFont(S + "Courier New Bold.ttf"),
    "hand": TTFont(S + "Bradley Hand Bold.ttf"),
    "bask-i": _ttc(S + "Baskerville.ttc", 2),
}
FALLBACK = TTFont(S + "Arial Unicode.ttf")
_cache = {}

def _info(f):
    k = id(f)
    if k not in _cache:
        _cache[k] = (f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm, f["hmtx"])
    return _cache[k]

def measure(s, size, font, track=0):
    w = 0
    for ch in s:
        f = FONTS[font] if ord(ch) in _info(FONTS[font])[1] else FALLBACK
        gs, cmap, upm, hmtx = _info(f)
        g = cmap.get(ord(ch))
        w += (hmtx[g][0] * size / upm if g else size * .3) + track
    return w - (track if s else 0)

def text(s, x, y, size, font="didot", fill=INK, anchor="start", track=0, op=1, extra=""):
    w = measure(s, size, font, track)
    if anchor == "middle": x -= w / 2
    elif anchor == "end": x -= w
    parts = []
    cx = x
    for ch in s:
        f = FONTS[font] if ord(ch) in _info(FONTS[font])[1] else FALLBACK
        gs, cmap, upm, hmtx = _info(f)
        g = cmap.get(ord(ch))
        sc = size / upm
        if g:
            pen = SVGPathPen(gs); gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, cx, y))); parts.append(pen.getCommands())
            cx += hmtx[g][0] * sc + track
        else:
            cx += size * .3 + track
    import re
    d = re.sub(r'-?\d+\.\d+', lambda m: ('%.1f' % float(m.group())).rstrip('0').rstrip('.'), ''.join(parts))
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<path d="{d}" fill="{fill}"{o} {extra}/>' if d else ""

def para(lines, x, y, size, font="mono", fill=INK, lead=1.4, **kw):
    return "".join(text(l, x, y + i * size * lead, size, font, fill, **kw) for i, l in enumerate(lines))

def image(path, x, y, w, h, crop=None, gray=False, tint=None, q=72, maxw=1100, extra=""):
    im = Image.open(path).convert("RGBA")
    if crop: im = im.crop(crop)
    bg = Image.new("RGBA", im.size, PAPER); bg.alpha_composite(im); im = bg.convert("RGB")
    if gray:
        im = ImageOps.grayscale(im)
        im = ImageOps.colorize(im, black=INK, white=PAPER) if tint is None else ImageOps.colorize(im, black=tint[0], white=tint[1])
    scale = min(1, maxw / im.width); im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=q, optimize=True)
    b = base64.b64encode(buf.getvalue()).decode()
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{b}" {extra}/>'

def image_png(path, x, y, w, h, extra=""):
    im = Image.open(path).convert("RGBA"); buf = io.BytesIO(); im.save(buf, "PNG", optimize=True)
    b = base64.b64encode(buf.getvalue()).decode()
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{b}" {extra}/>'

def page(w, h, body, title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
<title>{title}</title>
<defs><filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7"/><feColorMatrix values="0 0 0 0 .09 0 0 0 0 .09 0 0 0 0 .09 0 0 0 .09 0"/></filter></defs>
<rect width="{w}" height="{h}" fill="{PAPER}"/>
{body}
<rect width="{w}" height="{h}" filter="url(#grain)" opacity=".55" pointer-events="none"/>
</svg>'''

def rule(x1, y1, x2, y2, c=INK, w=1, dash=None, op=1):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" opacity="{op}"{d}/>'

def regmark(x, y, r=9, c=RED):
    return f'<g stroke="{c}" stroke-width="1" fill="none"><circle cx="{x}" cy="{y}" r="{r*.55}"/><line x1="{x-r}" y1="{y}" x2="{x+r}" y2="{y}"/><line x1="{x}" y1="{y-r}" x2="{x}" y2="{y+r}"/></g>'

def scribble_circle(cx, cy, rx, ry, c=RED, w=2.2, rot=-4):
    # a hand-drawn loop that doesn't quite close
    return (f'<g transform="rotate({rot} {cx} {cy})"><path d="M{cx-rx*.92},{cy-ry*.35} C{cx-rx*.7},{cy-ry*1.12} {cx+rx*1.05},{cy-ry*1.08} {cx+rx},{cy} '
            f'C{cx+rx*.96},{cy+ry*1.1} {cx-rx*1.08},{cy+ry*1.05} {cx-rx*1.02},{cy-ry*.05} C{cx-rx*.98},{cy-ry*.55} {cx-rx*.55},{cy-ry*.98} {cx-rx*.2},{cy-ry*1.06}" '
            f'fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/></g>')

def arrow(path_d, c=RED, w=1.8):
    return (f'<path d="{path_d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#ah)"/>'
            f'<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M1,1 L9,5 L1,9" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/></marker></defs>')
