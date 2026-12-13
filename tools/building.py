"""THE BUILDING THAT NEVER CLOSES — draws the building once, then cuts plates from it.
Run: python3 tools/building.py  (needs macOS system fonts + shots/ screenshots)"""
import os, sys, base64, io
sys.path.insert(0, os.path.dirname(__file__))
import kit
from kit import text as T, measure
from fontTools.ttLib import TTCollection
from PIL import Image

S = kit.S
kit.FONTS["bask"] = TTCollection(S + "Baskerville.ttc").fonts[0]
kit.FONTS["bask-sb"] = TTCollection(S + "Baskerville.ttc").fonts[4]
kit.FONTS["bask-sbi"] = TTCollection(S + "Baskerville.ttc").fonts[5]
kit.FONTS["sans"] = TTCollection(S + "Futura.ttc").fonts[0]
kit.FONTS["sans-b"] = TTCollection(S + "Futura.ttc").fonts[2]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SH = os.path.join(ROOT, "shots"); OUT = os.path.join(ROOT, "assets", "readme")
os.makedirs(OUT, exist_ok=True)

P, P2, WALL, BR, TC, FG, BL, YL, DK, BASE, SKIN = "#F1E6CF", "#F8F0DF", "#E9D7B4", "#3B2A20", "#C0643E", "#4F6B4A", "#7A93A8", "#F2C14E", "#2B211B", "#4A3A2E", "#E7C39C"
W, H = 1000, 1820
ROOF, F2, F1, G0, B0, B1 = 470, 470, 760, 1060, 1380, 1660   # slab tops
X0, X1 = 170, 800

def img(path, x, y, w, h, crop=None, maxw=640, q=70, fit="slice"):
    im = Image.open(path).convert("RGB")
    if crop: im = im.crop(crop)
    s = min(1, maxw / im.width); im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True)
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid {fit}" href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"/>'

def R(x, y, w, h, fill=P2, st=BR, sw=1.6, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{st}" stroke-width="{sw}" {extra}/>'
def L(x1, y1, x2, y2, c=BR, w=1.6, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>'
def C(x, y, r, fill=P2, st=BR, sw=1.6):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{st}" stroke-width="{sw}"/>'
def Pth(d, fill="none", st=BR, sw=1.6, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{st}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def lbl(s, x, y, size=12, font="mono", fill=BR, anchor="start", **k): return T(s, x, y, size, font, fill, anchor, **k)

# ---------------------------------------------------------------- props
def person(x, y, s=1, shirt=TC, pose="stand", hair=BR, hat=False, flip=False):
    """y = feet. a small storybook figure, ~44px tall at s=1"""
    f = f' transform="translate({x} {y}) scale({-s if flip else s} {s})"'
    g = [f'<g{f}>']
    if pose == "sit":
        g += [Pth("M-4,-14 L-4,-2 L6,-2 L6,6", st=DK, sw=2.6), Pth("M2,-14 L2,-4 L10,-4 L10,6", st=DK, sw=2.6)]
        g += [Pth("M-8,-34 Q-9,-16 -4,-14 L6,-14 Q9,-24 6,-34 Z", fill=shirt, sw=1.2)]
        g += [Pth("M4,-30 Q14,-26 18,-22", st=SKIN, sw=3)]
        hy = -41
    elif pose == "walk":
        g += [Pth("M-1,-16 L-7,0", st=DK, sw=2.8), Pth("M2,-16 L7,0", st=DK, sw=2.8)]
        g += [Pth("M-7,-36 Q-8,-18 -3,-15 L5,-15 Q8,-26 5,-36 Z", fill=shirt, sw=1.2)]
        g += [Pth("M-6,-32 L-11,-20", st=SKIN, sw=3), Pth("M4,-32 L10,-21", st=SKIN, sw=3)]
        hy = -43
    elif pose == "think":
        g += [Pth("M-2,-16 L-3,0", st=DK, sw=2.8), Pth("M3,-16 L4,0", st=DK, sw=2.8)]
        g += [Pth("M-7,-36 Q-8,-18 -3,-15 L5,-15 Q8,-26 5,-36 Z", fill=shirt, sw=1.2)]
        g += [Pth("M4,-32 Q12,-30 3,-43", st=SKIN, sw=3)]
        hy = -43
    else:  # stand, arms out (handing something over)
        g += [Pth("M-2,-16 L-3,0", st=DK, sw=2.8), Pth("M3,-16 L4,0", st=DK, sw=2.8)]
        g += [Pth("M-7,-36 Q-8,-18 -3,-15 L5,-15 Q8,-26 5,-36 Z", fill=shirt, sw=1.2)]
        g += [Pth("M4,-32 L14,-27", st=SKIN, sw=3), Pth("M-6,-32 L-10,-22", st=SKIN, sw=3)]
        hy = -43
    g += [C(0, hy, 6.5, SKIN, BR, 1.1), Pth(f"M-6.5,{hy-1} Q-6,{hy-9} 0,{hy-8} Q7,{hy-8} 6.5,{hy-2} Q2,{hy-5} -6.5,{hy-1}Z", fill=hair, sw=.8)]
    if hat: g += [R(-6, hy - 18, 12, 10, "#fff", BR, 1, 2), Pth(f"M-8,{hy-8} L8,{hy-8}", st=BR, sw=1.4)]
    g += ["</g>"]
    return "".join(g)

def monitor(x, y, w, h, shot=None, crop=None, glow=True):
    g = [R(x - 4, y - 4, w + 8, h + 8, DK, BR, 1.4, 3)]
    g += [img(shot, x, y, w, h, crop) if shot else R(x, y, w, h, BL, "none", 0)]
    g += [R(x + w / 2 - 4, y + h + 4, 8, 8, BR, "none", 0), R(x + w / 2 - 14, y + h + 11, 28, 3, BR, "none", 0, 1)]
    return "".join(g)

def lamp(x, y, l=40, on=True):
    g = [L(x, y, x, y + l, BR, 1.2), Pth(f"M{x-10},{y+l+10} L{x-5},{y+l} L{x+5},{y+l} L{x+10},{y+l+10} Z", fill=FG, sw=1.2)]
    if on: g.insert(0, f'<path d="M{x-9},{y+l+10} L{x-46},{y+l+150} L{x+46},{y+l+150} L{x+9},{y+l+10}Z" fill="{YL}" opacity=".28"/>'); g.append(C(x, y + l + 11, 3, YL, YL, 0))
    return "".join(g)

def books(x, y, cols=(TC, FG, BL, YL, BR, TC), lean=False):
    g = []; cx = x
    for i, c in enumerate(cols):
        h = 22 + (i * 7) % 12; w = 7 + (i * 3) % 4
        g.append(R(cx, y - h, w, h, c, BR, 1)); cx += w + 1
    if lean: g.append(f'<g transform="rotate(18 {cx} {y})">{R(cx, y-26, 7, 26, FG, BR, 1)}</g>')
    return "".join(g)

def plant(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + Pth("M-9,0 L-11,-14 L11,-14 L9,0Z", fill=TC, sw=1.2)
            + "".join(Pth(f"M0,-14 Q{dx*.5},{-24} {dx},{-30 - abs(dx)}", st=FG, sw=2.4) for dx in (-12, -5, 3, 10))
            + "".join(f'<ellipse cx="{dx}" cy="{-30-abs(dx)}" rx="5" ry="3" fill="{FG}" transform="rotate({dx*3} {dx} {-30-abs(dx)})"/>' for dx in (-12, -5, 3, 10)) + "</g>")

def box(x, y, w, h, label=None, size=9, rot=0):
    g = [f'<g transform="rotate({rot} {x+w/2} {y+h})">', R(x, y, w, h, "#C9A877", BR, 1.3), L(x + w / 2, y, x + w / 2, y + h * .35, "#A88B5C", 3), L(x, y + 4, x + w, y + 4, "#A88B5C", .8)]
    if label: g += [R(x + 6, y + h * .45, w - 12, h * .32, P2, BR, .8), lbl(label, x + w / 2, y + h * .45 + h * .32 / 2 + size * .35, size, "mono-b", BR, "middle")]
    g.append("</g>"); return "".join(g)

def gear(cx, cy, r, c=BL, teeth=10):
    import math
    pts = []
    for i in range(teeth * 2):
        a = math.pi * i / teeth; rr = r if i % 2 == 0 else r * .78
        a2 = a + math.pi / teeth
        pts += [f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}", f"{cx + rr*math.cos(a2):.1f},{cy + rr*math.sin(a2):.1f}"]
    return Pth("M" + " L".join(pts) + "Z", fill=c, sw=1.2) + C(cx, cy, r * .28, P2, BR, 1.2)

def window(x, y, w, h, lit=True):
    return (R(x, y, w, h, YL if lit else "#C8D3DA", BR, 1.6) + L(x + w / 2, y, x + w / 2, y + h, BR, 1.2) + L(x, y + h / 2, x + w, y + h / 2, BR, 1.2)
            + R(x - 4, y + h, w + 8, 5, WALL, BR, 1.2))

def card(x, y, s, c=P2, rot=0, size=10):
    w = measure(s, size, "mono-b") + 14
    return f'<g transform="rotate({rot} {x} {y})">' + R(x, y, w, 20, c, BR, 1) + C(x + w / 2, y + 2, 2.4, TC, TC, 0) + lbl(s, x + 7, y + 14, size, "mono-b") + "</g>"

def bubble(x, y, w, h, c=P2):
    return R(x, y, w, h, c, BR, 1.2, 8) + Pth(f"M{x+12},{y+h} L{x+8},{y+h+9} L{x+22},{y+h}", fill=c, sw=1.2)

def hatch(x, y, w, h, c=BR, gap=7, op=.25):
    d = "".join(f"M{x+i},{y} L{x+i-h*.6},{y+h} " for i in range(0, int(w + h * .6), gap))
    return f'<g clip-path="url(#hc{x}{y})" opacity="{op}"><clipPath id="hc{x}{y}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>{Pth(d, st=c, sw=1)}</g>'

# ---------------------------------------------------------------- the building
def building():
    g = []
    # sky details: moon, a few stars, birds — it never closes, so it's always a little bit evening
    g += [C(880, 150, 34, "#F6E3A8", BR, 1.2), C(870, 140, 34, P, "none", 0) if False else "", Pth("M300,120 q8,-8 16,0 q8,-8 16,0", sw=1.3), Pth("M360,170 q6,-6 12,0 q6,-6 12,0", sw=1.2)]
    for sx, sy in [(120, 90), (190, 210), (640, 110), (760, 230), (940, 300), (560, 210)]:
        g.append(Pth(f"M{sx-5},{sy} L{sx+5},{sy} M{sx},{sy-5} L{sx},{sy+5}", st=TC, sw=1.3))
    # ground & earth
    g += [R(0, B0, W, H - B0, "#D9C39C", "none", 0), hatch(0, B0 + 2, W, H - B0 - 2, BR, 11, .18)]
    for i in range(14): g.append(C(40 + (i * 97) % 940, B0 + 60 + (i * 53) % 280, 4 + i % 3, "#BFA37A", BR, .8))
    g.append(L(0, B0, W, B0, BR, 2.4))
    # --- basement (dug into the earth)
    g += [R(X0, B0, X1 - X0, B1 - B0 + 14, BASE, BR, 2.2), R(X0 + 12, B0 + 14, X1 - X0 - 24, B1 - B0 - 14, "#5C4838", "none", 0)]
    # --- main shell
    g += [R(X0, F2, X1 - X0, B0 - F2, WALL, BR, 2.2)]
    # floors' back walls
    for top, bot, col in [(F2, F1, "#EADCC0"), (F1, G0, "#E8D4B0"), (G0, B0, "#EDDFC4")]:
        g.append(R(X0 + 12, top + 14, X1 - X0 - 24, bot - top - 14, col, "none", 0))
    # wallpaper hint on lab, planks on workshop
    g += [hatch(X0 + 12, F2 + 14, X1 - X0 - 24, F1 - F2 - 14, TC, 26, .08)]
    for yy in range(F1 + 40, G0, 34): g.append(L(X0 + 12, yy, X1 - 12, yy, "#CDB58C", 1))
    # slabs
    for yy in (F2, F1, G0, B0):
        g += [R(X0 - 10, yy, X1 - X0 + 20, 14, BR, BR, 1), L(X0 - 10, yy + 4, X1 + 10, yy + 4, "#6B5443", 1)]
    # outer walls
    g += [R(X0, F2, 12, B1 - F2 + 14, "#8A5A3C", BR, 1.6), R(X1 - 12, F2, 12, B1 - F2 + 14, "#8A5A3C", BR, 1.6)]
    for yy in range(F2 + 20, B0, 22):  # bricks on the wall section
        g += [L(X0, yy, X0 + 12, yy, "#6E4630", 1), L(X1 - 12, yy + 11, X1, yy + 11, "#6E4630", 1)]

    # --- ROOF
    g += [R(X0 - 10, ROOF - 26, X1 - X0 + 20, 26, "#8A5A3C", BR, 1.8)]
    for i in range(16): g.append(R(X0 - 10 + i * 40.6, ROOF - 40, 22, 14, "#8A5A3C", BR, 1.4))
    # stair-head hut with door and antenna
    g += [R(610, 340, 120, 104, "#B7C4C9", BR, 1.8), Pth("M600,340 L670,300 L740,340 Z", fill=TC, sw=1.8), R(650, 380, 34, 64, BR, BR, 1.2, 0), C(677, 414, 2, YL, YL, 0)]
    g += [window(700, 362, 20, 22), L(670, 300, 670, 214, BR, 2), Pth("M650,232 L690,232 M656,250 L684,250 M662,268 L678,268", sw=1.6), C(670, 212, 4, TC)]
    g += [Pth("M682,206 q10,-6 0,-16 M690,212 q18,-12 0,-30", st=TC, sw=1.4)]
    # water tank on legs, painted with the year
    g += [L(232, 444, 222, 360, BR, 2), L(298, 444, 308, 360, BR, 2), L(226, 400, 304, 420, BR, 1.2), L(226, 420, 304, 400, BR, 1.2)]
    g += [R(206, 300, 118, 64, BL, BR, 1.8, 10), Pth("M200,302 Q265,262 330,302", fill=FG, sw=1.8)]
    g += [lbl("EST. 2026", 265, 340, 14, "sans-b", P2, "middle", track=2)]
    # telescope + thinking person + unfinished machine + blueprint easel
    g += [f'<g transform="rotate(-28 470 400)">{R(420, 392, 90, 16, TC, BR, 1.6, 4)}{R(500, 389, 14, 22, BR, BR, 1, 2)}</g>', L(462, 412, 446, 444, BR, 2), L(462, 412, 478, 444, BR, 2), L(462, 412, 462, 444, BR, 2)]
    g += [person(540, 444, 1.05, FG, "think")]
    g += [bubble(552, 352, 46, 30), Pth("M565,364 q10,-12 18,0 q0,6 -9,9 l0,4", st=TC, sw=2), C(574, 377, 1.6, TC, TC, 0)]
    g += [gear(352, 420, 20, YL), gear(382, 400, 13, BL), gear(388, 430, 9, TC), R(330, 434, 76, 10, BR, BR, 1), Pth("M408,420 q8,-6 12,4 q4,10 12,2", st=BR, sw=1.4)]
    g += [lbl("v0.0.1?", 368, 460, 9, "mono", P2, "middle")]
    g += [L(760, 444, 770, 372, BR, 1.6), L(790, 444, 780, 372, BR, 1.6), R(748, 360, 56, 46, "#D5E1EA", BR, 1.4), Pth("M754,396 L766,372 L780,388 L798,368", st=BL, sw=1.4), L(752, 402, 798, 402, BL, .8)]
    # rooftop sign
    g += [lbl("ROOFTOP · THE WILD IDEAS", 190, 274, 12, "sans-b", TC, track=2.5)]

    # --- FLOOR 02 · LEARNING LAB
    y0 = F2 + 14
    g += [R(196, y0 + 26, 200, 118, "#3E5A46", BR, 2.4), R(192, y0 + 140, 208, 7, "#8A5A3C", BR, 1.2)]
    g += [lbl("O(n log n)", 214, y0 + 62, 14, "hand", P2), C(330, y0 + 56, 6, "none", P2, 1.2), C(310, y0 + 84, 6, "none", P2, 1.2), C(350, y0 + 84, 6, "none", P2, 1.2)]
    g += [L(326, y0 + 61, 313, y0 + 79, P2, 1), L(334, y0 + 61, 347, y0 + 79, P2, 1), lbl("BFS → queue", 214, y0 + 92, 13, "hand", P2), lbl("SELECT ... JOIN", 214, y0 + 120, 13, "hand", YL), lbl("RLS!", 340, y0 + 126, 15, "hand", TC)]
    g += [lamp(520, y0, 30), R(430, y0 + 186, 220, 10, "#8A5A3C", BR, 1.6), L(442, y0 + 196, 442, F1, BR, 2.2), L(638, y0 + 196, 638, F1, BR, 2.2)]
    g += [monitor(480, y0 + 122, 92, 56)]
    for i in range(5): g.append(L(488, y0 + 132 + i * 9, 488 + 30 + (i * 23) % 50, y0 + 132 + i * 9, P2 if i % 2 else YL, 2))
    g += [books(588, y0 + 186), Pth(f"M440,{y0+184} l26,-4 l2,6 l-26,4z", fill="#fff", sw=1), Pth(f"M452,{y0+182} l22,4 l-1,5 l-22,-4z", fill="#F5E7A8", sw=1)]
    g += [person(452, F1, 1.05, BL, "sit", flip=True)]
    g += [R(668, y0 + 26, 108, 232, "#8A5A3C", BR, 1.8)]
    for k, yy in enumerate((y0 + 80, y0 + 140, y0 + 200, y0 + 250)):
        g += [L(668, yy, 776, yy, BR, 2), books(676, yy, cols=[(TC, FG, BL, YL, BR, TC, FG)[(k + j) % 7] for j in range(6)], lean=k % 2 == 0)]
    g += [card(206, y0 + 168, "FULL STACK", rot=-3), card(306, y0 + 178, "BACKEND", rot=4), card(206, y0 + 204, "AI TOOLS", YL, rot=2), card(300, y0 + 214, "SMART CONTRACTS", rot=-2), card(250, y0 + 240, "DSA", "#D5E1EA", rot=5)]
    g += [plant(758, F1 - 2, .9), lbl("FL 02 · THE LEARNING LABORATORY", 196, y0 + 16, 11, "sans-b", BR, track=2)]

    # --- FLOOR 01 · WORKSHOP (three rooms)
    y0 = F1 + 14
    for xx in (390, 596): g += [R(xx - 5, y0, 10, G0 - y0, "#C9AE85", BR, 1.4), R(xx - 5, G0 - 70, 10, 70, "#D9C39C", BR, 1.2)]
    g += [lbl("FL 01 · THE WORKSHOP", 196, y0 + 16, 11, "sans-b", BR, track=2)]
    # TrackZa: monitor with the real dashboard, a toy train on a loop of track
    g += [monitor(206, y0 + 40, 168, 88, f"{SH}/p/trackza-dashboard.webp"), lbl("TRACKZA", 290, y0 + 160, 18, "bask-sb", BR, "middle")]
    g += [R(200, G0 - 64, 182, 10, "#8A5A3C", BR, 1.4), L(212, G0 - 54, 212, G0, BR, 2), L(370, G0 - 54, 370, G0, BR, 2)]
    g += [f'<ellipse cx="290" cy="{G0-80}" rx="74" ry="12" fill="none" stroke="{BR}" stroke-width="2.6"/>', f'<ellipse cx="290" cy="{G0-80}" rx="74" ry="12" fill="none" stroke="{P2}" stroke-width="1" stroke-dasharray="2 5"/>']
    g += [R(310, G0 - 100, 30, 16, TC, BR, 1.2, 3), R(338, G0 - 106, 16, 22, TC, BR, 1.2, 2), R(286, G0 - 98, 22, 14, YL, BR, 1.2, 2), R(262, G0 - 98, 22, 14, BL, BR, 1.2, 2)]
    g += [C(318, G0 - 83, 3, BR), C(346, G0 - 83, 3, BR), R(340, G0 - 116, 6, 10, BR, BR, 1), C(343, G0 - 124, 4, "#fff", BR, .8)]
    g += [lbl("6 apps → 1 board", 206, y0 + 180, 11, "mono", TC)]
    # Sangam: a phone on a stand showing the real feed, chat bubbles drifting up
    g += [R(452, y0 + 34, 90, 176, DK, BR, 1.6, 12), img(f"{SH}/p/sangam-feed.webp", 458, y0 + 44, 78, 156), Pth(f"M480,{y0+212} L470,{y0+232} L524,{y0+232} L514,{y0+212}", fill="#8A5A3C", sw=1.4)]
    g += [bubble(406, y0 + 52, 40, 22, "#D5E1EA"), bubble(548, y0 + 90, 40, 22, YL), bubble(410, y0 + 128, 34, 20, P2)]
    g += [Pth(f"M416,{y0+63} l20,0 M554,{y0+101} l26,0 M418,{y0+138} l16,0", st=BR, sw=1.4)]
    g += [lbl("SANGAM", 497, y0 + 262, 18, "bask-sb", BR, "middle"), lbl("one campus, one app", 497, y0 + 278, 10, "mono", TC, "middle")]
    g += [person(430, G0, 1, FG, "stand"), person(565, G0, 1, TC, "stand", flip=True)]
    # Arpit OS: a laptop, sticky notes, a kanban board
    g += [R(612, y0 + 30, 168, 112, P2, BR, 1.6)]
    for i, (c, n) in enumerate([(YL, 4), (BL, 3), ("#A9C29A", 2)]):
        g += [lbl(["TODO", "DOING", "DONE"][i], 620 + i * 56, y0 + 46, 9, "sans-b")]
        g += [R(620 + i * 56, y0 + 54 + j * 20, 44, 14, c, BR, .9) for j in range(n)]
    g += [R(624, G0 - 70, 150, 10, "#8A5A3C", BR, 1.4), L(634, G0 - 60, 634, G0, BR, 2), L(764, G0 - 60, 764, G0, BR, 2)]
    g += [Pth(f"M660,{G0-70} L668,{G0-104} L728,{G0-104} L736,{G0-70}Z", fill="#8E9BA3", sw=1.4), R(670, G0 - 102, 56, 30, BL, BR, 1)]
    g += [lbl("ARPIT OS", 696, y0 + 164, 18, "bask-sb", BR, "middle"), lbl("(private · stage 3)", 696, y0 + 178, 10, "mono", TC, "middle")]
    g += [lamp(740, y0, 16, on=False)]

    # --- GROUND · SHIPPED (shop front + gallery)
    y0 = G0 + 14
    g += [lbl("GROUND · THINGS I'VE SHIPPED", 196, y0 + 16, 11, "sans-b", BR, track=2)]
    # Food Costa: a restaurant counter, the RMS laptop, the handover
    g += [R(186, y0 + 28, 290, 50, "#2a2a2a", BR, 1.4), img(f"{SH}/p/rms-logo.png", 196, y0 + 32, 270, 42, fit="meet")]
    g += [R(196, B0 - 86, 210, 86, TC, BR, 1.8), R(190, B0 - 92, 222, 10, "#8A5A3C", BR, 1.6)]
    for xx in range(206, 404, 28): g.append(L(xx, B0 - 80, xx, B0 - 4, "#A35231", 1.2))
    g += [Pth(f"M236,{B0-92} L242,{B0-146} L340,{B0-146} L346,{B0-92}Z", fill="#8E9BA3", sw=1.6), img(f"{SH}/p/rms-2_kharcha.webp", 246, y0 + 158, 90, 54)]
    g += [R(246, y0 + 158, 90, 54, "none", BR, 1.2), R(350, B0 - 112, 18, 20, "#fff", BR, 1), lbl("₹614", 352, B0 - 98, 7, "mono-b")]
    g += [person(430, B0, 1.1, "#fff", "stand", hat=True, flip=True)]
    g += [R(186, y0 + 94, 120, 54, P2, BR, 1.2), lbl("RMS · in daily use", 194, y0 + 112, 10, "mono-b", TC), lbl("since 13 Nov 2026", 194, y0 + 126, 10, "mono"), lbl("first client ✓", 194, y0 + 140, 10, "mono")]
    g += [lbl("FOOD COSTA", 380, y0 + 130, 20, "bask-sb", BR, "middle")]
    # the door
    g += [R(482, y0 + 70, 86, B0 - y0 - 70, "#8A5A3C", BR, 1.8), Pth(f"M482,{y0+110} Q525,{y0+40} 568,{y0+110}", fill="#8A5A3C", sw=1.8)]
    g += [Pth(f"M492,{B0} L492,{y0+112} Q525,{y0+56} 558,{y0+112} L558,{B0}Z", fill=YL, sw=1.6)]
    g += [Pth(f"M492,{B0} L492,{y0+112} L516,{y0+104} L516,{B0+6}Z", fill="#6E4630", sw=1.6), C(510, y0 + 210, 2.4, YL, BR, .8)]
    g += [R(498, y0 + 134, 52, 20, P2, BR, 1, 2), lbl("OPEN", 524, y0 + 148, 11, "sans-b", TC, "middle", track=1.5), L(510, y0 + 120, 504, y0 + 134, BR, .8), L(538, y0 + 120, 544, y0 + 134, BR, .8)]
    g += [lbl("since", 537, y0 + 172, 9, "mono", BR, "middle"), lbl("2026", 537, y0 + 184, 9, "mono-b", BR, "middle")]
    # gallery: three vitrines
    for i, (nm, sub, art) in enumerate([("PRITHVINET", "academic prototype", "globe"), ("WORDOO", "team · Flutter", "book"), ("TIMELOCK", "Stellar testnet", "glass")]):
        cx = 614 + i * 62
        g += [R(cx - 26, B0 - 60, 52, 60, "#8A5A3C", BR, 1.4), R(cx - 24, B0 - 118, 48, 58, "#DDE8EC", BR, 1.4, 2), Pth(f"M{cx-16},{B0-110} L{cx-8},{B0-118}", st="#fff", sw=2)]
        if art == "globe": g += [C(cx, B0 - 88, 14, BL), Pth(f"M{cx-14},{B0-88} Q{cx},{B0-80} {cx+14},{B0-88} M{cx},{B0-102} Q{cx-8},{B0-88} {cx},{B0-74}", st=FG, sw=1.4)]
        if art == "book": g += [Pth(f"M{cx-16},{B0-80} L{cx},{B0-76} L{cx+16},{B0-80} L{cx+16},{B0-100} L{cx},{B0-96} L{cx-16},{B0-100}Z", fill="#fff", sw=1.2), L(cx, B0 - 96, cx, B0 - 76, BR, 1), Pth(f"M{cx-6},{B0-102} l3,-8 l3,6 l3,-6 l3,8", fill=TC, sw=1)]
        if art == "glass": g += [Pth(f"M{cx-10},{B0-104} L{cx+10},{B0-104} L{cx},{B0-89} L{cx+10},{B0-74} L{cx-10},{B0-74} L{cx},{B0-89}Z", fill=P2, sw=1.4), Pth(f"M{cx-6},{B0-77} L{cx+6},{B0-77} L{cx},{B0-84}Z", fill=YL, sw=.8)]
        g += [lbl(nm, cx, B0 - 30, 7, "sans-b", P2, "middle")]
    g += [lbl("the gallery of finished things", 616 - 24, y0 + 60, 10, "mono", TC)]
    g += [window(624, y0 + 84, 36, 44), window(696, y0 + 84, 36, 44, False), window(748, y0 + 84, 28, 44)]
    # mailbox outside the door
    g += [L(468, B0, 468, B0 - 34, BR, 2.4), R(455, B0 - 54, 26, 22, TC, BR, 1.6, 5), Pth(f"M460,{B0-52} l8,-8 l8,8", fill="#fff", sw=1), R(479, B0 - 60, 3, 12, YL, BR, .6)]

    # --- BASEMENT
    y0 = B0 + 14
    g += [lbl("BASEMENT · THE FAILED EXPERIMENTS", 196, y0 + 18, 11, "sans-b", YL, track=2)]
    g += [L(620, y0, 620, y0 + 40, P2, 1), C(620, y0 + 46, 7, YL, BR, 1), f'<circle cx="620" cy="{y0+46}" r="70" fill="{YL}" opacity=".12"/>']
    g += [box(196, B1 - 70, 84, 70, "VERSION 0.1", 10), box(206, B1 - 120, 64, 50, "v0.0", 9, rot=-4), box(292, B1 - 54, 96, 54, "Portfolio/", 10), box(560, B1 - 66, 104, 66, "ArpitJindal/", 10, rot=2)]
    g += [lbl("(empty since day 1)", 340, B1 - 62, 9, "mono", P2, "middle")]
    # the machine that never worked
    g += [R(420, B1 - 96, 100, 96, "#8E9BA3", BR, 1.8, 4), R(432, B1 - 84, 50, 32, DK, BR, 1.2), lbl("404", 457, B1 - 62, 14, "mono-b", TC, "middle")]
    g += [C(500, B1 - 72, 7, TC), C(500, B1 - 50, 7, YL), Pth(f"M430,B1-20".replace("B1", str(B1)) + f" l20,0 M456,{B1-20} l12,0", st=BR, sw=2), Pth(f"M520,{B1-80} q24,-10 20,-30 q-4,-14 14,-18", st=BR, sw=1.6)]
    g += [lbl("timelock demo, gh-pages", 470, B1 - 104, 9, "mono", P2, "middle")]
    g += [f'<g transform="rotate(-8 700 {B1-90})">{R(680, B1-120, 90, 60, "#D5E1EA", BR, 1.2)}{Pth(f"M688,{B1-104} L740,{B1-104} M688,{B1-92} L760,{B1-92} M688,{B1-80} L720,{B1-80}", st=BL, sw=1.4)}{Pth(f"M690,{B1-112} L760,{B1-66} M760,{B1-112} L690,{B1-66}", st=TC, sw=2.4)}</g>']
    g += [Pth(f"M{X1-12},{y0} q-30,20 -60,0 M{X1-12},{y0} q-18,34 -44,30 M{X1-12},{y0} l-32,24", st=P2, sw=.7)]
    g += [Pth(f"M{X0+12},{y0+30} q20,10 40,0", st=P2, sw=.7)]
    g += [f'<g transform="translate(640 {B1})">{Pth("M0,0 q4,-12 14,-10 q8,2 10,10z", fill="#8E9BA3", sw=1)}{C(20, -8, 1.2, DK, DK, 0)}{Pth("M0,-2 q-10,4 -16,-4", sw=1)}</g>']

    # --- the outside staircase (left), with travellers
    sx = 64
    pts = [(B0, 0), (G0, 1), (F1, 0), (F2, 1)]
    d = ""
    for (ya, side), yb in zip(pts, [G0, F1, F2, ROOF - 40]):
        xa, xb = (sx, X0 - 14) if side == 0 else (X0 - 14, sx)
        d += f"M{xa},{ya} L{xb},{yb + (14 if yb != ROOF - 40 else 0)} "
        steps = 12
        for k in range(steps + 1):
            t = k / steps; xx = xa + (xb - xa) * t; yy = ya + (yb - ya) * t
            g.append(L(xx - 6, yy, xx + 6, yy, BR, 1.2))
    g += [Pth(d, st=BR, sw=2.2)]
    for yy in (G0, F1, F2): g += [R(sx - 10, yy, X0 - sx - 4, 8, BR, BR, 1), R(X0 - 24, yy - 34, 10, 34, "#8A5A3C", BR, 1)]
    for yy in (G0, F1, F2): g += [L(sx - 10, yy, sx - 10, yy - 28, BR, 1.4), L(sx - 10, yy - 28, X0 - 20, yy - 28, BR, 1.4)]
    g += [person(104, G0 + 150, .9, TC, "walk"), person(126, F1 + 158, .9, BL, "walk", flip=True), person(110, F2 + 100, .9, YL, "walk")]
    # --- the extension under construction (right)
    ex0, ex1 = X1 + 10, 972
    g += [R(ex0, F1 + 120, ex1 - ex0, B0 - F1 - 120, "#E3CFAA", BR, 1.4, extra='stroke-dasharray="6 5"')]
    for yy in range(G0 + 60, B0, 18):
        for xx in range(ex0 + (0 if (yy // 18) % 2 else 14), ex1 - 20, 28): g.append(R(xx, yy, 26, 16, "#B5704A", BR, .8))
    for xx in (ex0 + 20, ex0 + 90, ex1 - 10): g.append(L(xx, B0, xx, F1 + 100, BR, 1.6))
    for yy in (F1 + 130, G0 + 20, G0 + 160): g += [L(ex0 + 10, yy, ex1, yy, BR, 1.6), R(ex0 + 10, yy - 6, ex1 - ex0 - 10, 6, "#C9A877", BR, 1)]
    g += [Pth(f"M{ex0+20},{F1+130} L{ex0+90},{G0+20} M{ex0+90},{F1+130} L{ex0+20},{G0+20}", st=BR, sw=1)]
    g += [L(940, B0, 940, 360, BR, 2.6), L(820, 372, 980, 372, BR, 2.6)]
    for k in range(10): g.append(L(940 - 6, B0 - 40 - k * 100, 940 + 6, B0 - 90 - k * 100, BR, 1) if B0 - 90 - k * 100 > 372 else "")
    g += [L(842, 372, 842, F1 + 40, BR, 1), R(826, F1 + 40, 32, 24, YL, BR, 1.4), lbl("NEXT", 842, F1 + 57, 9, "sans-b", BR, "middle")]
    g += [R(ex0 + 6, B0 - 58, 140, 46, P2, BR, 1.4), lbl("EXTENSION", ex0 + 76, B0 - 38, 11, "sans-b", TC, "middle", track=1.5), lbl("under construction", ex0 + 76, B0 - 22, 9, "mono", BR, "middle")]
    g += [person(888, F1 + 130, .85, YL, "stand", hat=False), R(883, F1 + 80, 10, 6, YL, BR, 1, 3)]
    # --- dimension lines and annotations (right margin, top)
    for ya, yb, t in [(F2, F1, "FL 02"), (F1, G0, "FL 01"), (G0, B0, "GROUND"), (B0, B1 + 14, "B1")]:
        g += [L(26, ya + 4, 26, yb - 4, TC, 1), L(20, ya, 32, ya, TC, 1), L(20, yb, 32, yb, TC, 1), f'<g transform="translate(20 {(ya+yb)/2}) rotate(-90)">{lbl(t, 0, 0, 10, "mono-b", TC, "middle")}</g>']
    # title block
    g += [R(40, 30, 300, 74, P2, BR, 1.2), lbl("THE BUILDING", 56, 62, 24, "bask-sb"), lbl("THAT NEVER CLOSES", 56, 90, 17, "bask-sbi", TC), lbl("cutaway · not to scale · ink on paper", 44, 124, 10, "mono")]
    g += [lbl("drawn for A. Jindal, IIIT Naya Raipur — sheet 1 of 7", W - 40, H - 30, 10, "mono", BR, "end"), lbl("there is always another floor.", 40, H - 30, 18, "hand", TC)]
    return "".join(g)

DEFS = f'''<defs>
<filter id="rough" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="2.6"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="9"/><feColorMatrix values="0 0 0 0 .23 0 0 0 0 .16 0 0 0 0 .12 0 0 0 .1 0"/></filter>
</defs>'''

def svg(w, h, vb, body, title, desc):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}" role="img" aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc>
{DEFS}<rect x="-2000" y="-2000" width="6000" height="6000" fill="{P}"/>{body}<rect x="-2000" y="-2000" width="6000" height="6000" filter="url(#grain)" opacity=".6"/></svg>'''

def save(name, s):
    open(os.path.join(OUT, name), "w").write(s); print(name, os.path.getsize(os.path.join(OUT, name)) // 1024, "KB")

BODY = f'<g filter="url(#rough)">{building()}</g>'
save("building.svg", svg(W, H, f"0 0 {W} {H}", BODY, "The Building That Never Closes",
     "A storybook cutaway of a narrow brick building. Rooftop: a telescope, gears of an unfinished machine and a person thinking. Floor 2: a learning laboratory with a chalkboard, a desk and bookshelves. Floor 1: workshops for TrackZa, Sangam and Arpit OS. Ground: the Food Costa restaurant system being handed over, the front door, and a gallery of finished projects. Basement: dusty boxes marked version 0.1 and a machine showing 404. An outside staircase with small figures climbs the left side; an extension is under construction on the right."))

# ---------------------------------------------------------------- plates: cut from the same drawing
def plate(name, vb, title, kicker, note, desc, extra="", h=None):
    x, y, w, hh = vb
    sc = 1000 / w; H2 = int(hh * sc) + 150
    head = (f'<rect width="1000" height="150" fill="{P}"/>' + T(kicker, 40, 52, 12, "sans-b", TC, track=3) + T(title, 40, 108, 46, "bask-sb", BR)
            + T(note, 960, 108, 22, "hand", TC, "end") + f'<line x1="40" y1="128" x2="960" y2="128" stroke="{BR}" stroke-width="1"/>')
    body = f'<g transform="translate(0 150) scale({sc}) translate({-x} {-y})">{BODY}{extra}</g><rect x="0" y="150" width="1000" height="{H2-150}" fill="none" stroke="{BR}" stroke-width="2"/>'
    save(name, svg(1000, H2, f"0 0 1000 {H2}", f'<clipPath id="cl"><rect x="0" y="150" width="1000" height="{H2-150}"/></clipPath>{head}<g clip-path="url(#cl)">{body}</g>', title, desc))

plate("floor-roof.svg", (150, 190, 700, 290), "The Wild Ideas", "ROOFTOP", "mind the antenna.",
      "The rooftop: a water tank painted EST. 2026, a half-built machine of gears labelled v0.0.1?, a telescope, a person thinking with a question mark, and the stair-head hut with an antenna.")
plate("floor-02.svg", (170, 470, 640, 300), "The Learning Laboratory", "FLOOR 02", "the light stays on.",
      "Floor 2: a green chalkboard with O(n log n), a small graph and SELECT ... JOIN; cards pinned for full stack, backend, AI tools, smart contracts and DSA; a person at a desk under a lamp; tall bookshelves.")
plate("floor-01.svg", (170, 760, 640, 314), "The Workshop", "FLOOR 01", "work in progress.",
      "Floor 1: three workshops. TrackZa with its real dashboard on a monitor and a toy train on a track; Sangam with its real feed on a phone and chat bubbles; Arpit OS with a kanban board and a laptop.")
plate("floor-ground.svg", (170, 1060, 640, 334), "Things I've Shipped", "GROUND FLOOR", "handed over.",
      "Ground floor: the Food Costa restaurant counter with the real RMS purchase screen on a laptop and a chef receiving it; the lit front door with an OPEN sign; a gallery of glass cases for PrithviNet, Wordoo and TimeLock; a mailbox.")
plate("floor-basement.svg", (170, 1380, 640, 300), "The Failed Experiments", "BASEMENT", "mostly illustrative.",
      "Basement: a single bulb over dusty boxes marked VERSION 0.1, v0.0, Portfolio/ and ArpitJindal/, a grey machine showing 404 for the old TimeLock demo, a crossed-out blueprint, cobwebs and a mouse.")

# ---------------------------------------------------------------- the entrance (its own drawing, close up)
def entrance():
    g = [R(0, 560, 1000, 140, "#D9C39C", "none", 0), L(0, 560, 1000, 560, BR, 2.4), hatch(0, 562, 1000, 138, BR, 11, .15)]
    g += [R(120, 60, 760, 500, "#8A5A3C", BR, 2.4)]
    for yy in range(74, 560, 20):
        off = 0 if (yy // 20) % 2 else 30
        for xx in range(120 + off, 880, 60): g.append(R(xx, yy, 58, 18, "#9A6646", "#6E4630", .8))
    g += [R(150, 80, 700, 110, DK, BR, 2), R(160, 90, 680, 90, "none", YL, 1.2)]
    g += [T("ARPIT JINDAL", 500, 158, 64, "bask-sb", YL, "middle", track=6)]
    g += [R(120, 190, 760, 16, "#6E4630", BR, 1.6)]
    g += [Pth("M410,560 L410,330 Q500,220 590,330 L590,560", fill="#6E4630", sw=2.4), Pth("M424,560 L424,336 Q500,246 576,336 L576,560Z", fill=YL, sw=2)]
    g += [f'<path d="M424,560 L340,700 L660,700 L576,560Z" fill="{YL}" opacity=".35"/>']
    g += [Pth("M424,560 L424,336 Q440,300 466,282 L470,574 Z", fill="#8A5A3C", sw=2), C(458, 450, 4, YL, BR, 1)]
    for k in range(4): g.append(L(380 - k * 18, 560 + k * 14 + 14, 620 + k * 18, 560 + k * 14 + 14, BR, 1.6))
    g += [R(430, 580, 140, 22, TC, BR, 1.4, 3), T("COME IN", 500, 596, 12, "sans-b", P2, "middle", track=4)]
    # windows either side, lit
    for x in (190, 690):
        g += [window(x, 250, 120, 150), plant(x + 60, 400, 1.3)]
    g += [person(560, 700 - 70, 1.3, TC, "walk", flip=True)]
    # signs: plaque, OPEN SINCE, note
    g += [R(196, 430, 108, 90, "#C7B07B", BR, 1.6, 4), T("CSE · IIIT", 250, 458, 12, "sans-b", BR, "middle", track=1.5), T("NAYA RAIPUR", 250, 476, 12, "sans-b", BR, "middle", track=1.5), L(212, 488, 288, 488, BR, 1), T("full stack", 250, 504, 10, "mono", BR, "middle")]
    g += [R(692, 430, 116, 90, P2, BR, 1.6, 4), T("OPEN", 750, 462, 22, "bask-sb", TC, "middle"), T("SINCE 2026", 750, 482, 11, "sans-b", BR, "middle", track=2), T("never closes", 750, 504, 10, "mono", BR, "middle")]
    # mailbox with contact letters peeking out
    g += [L(900, 560, 900, 470, BR, 3), R(866, 420, 68, 52, TC, BR, 2, 10), R(880, 410, 40, 14, "#fff", BR, 1.2), Pth("M880,410 l20,10 l20,-10", sw=1), R(932, 404, 4, 30, YL, BR, 1)]
    g += [T("MAIL", 900, 456, 12, "sans-b", P2, "middle", track=2)]
    # lamps
    for x in (366, 634): g += [L(x, 230, x, 270, BR, 2), Pth(f"M{x-14},{270} L{x+14},270 L{x+8},300 L{x-8},300Z", fill=YL, sw=1.6), f'<circle cx="{x}" cy="290" r="40" fill="{YL}" opacity=".18"/>']
    return "".join(g)

body = (f'<g filter="url(#rough)">{entrance()}</g>'
        + T("Full Stack Developer · AI Builder · Web3 Explorer", 500, 236, 17, "sans", P2, "middle", track=1.5)
        + f'<g transform="rotate(-3 40 760)">' + R(40, 720, 330, 112, P2, BR, 1.2) + T("a welcome note —", 56, 750, 16, "hand", TC)
        + T("Some people collect things.", 56, 782, 20, "bask-sbi", BR) + T("I collect problems worth solving.", 56, 810, 20, "bask-sbi", BR) + C(205, 724, 4, TC, TC, 0) + "</g>"
        + T("↓ please take the stairs. every floor is open.", 960, 800, 18, "hand", TC, "end")
        + T("THE BUILDING THAT NEVER CLOSES · sheet 0 · the entrance", 960, 840, 10, "mono", BR, "end"))
save("entrance.svg", svg(1000, 860, "0 0 1000 860", body, "Arpit Jindal — the entrance",
     "A brick facade with a lit arched doorway, a doormat reading COME IN, a sign reading ARPIT JINDAL above it, a plaque reading CSE, IIIT Naya Raipur, a sign reading OPEN SINCE 2026, a red mailbox, and a pinned note: Some people collect things. I collect problems worth solving."))
