"""ARPIT.OS — generates every panel of the profile as an SVG with text outlined,
so the typography is identical for every visitor. Run: python3 tools/os.py"""
import os, sys, io, base64, json, re, math
sys.path.insert(0, os.path.dirname(__file__))
import kit
from kit import text as T, measure as M
from fontTools.ttLib import TTFont
from PIL import Image

kit.FONTS["din"] = TTFont(kit.S + "DIN Condensed Bold.ttf")
kit.FONTS["mono"] = TTFont("/System/Library/Fonts/SFNSMono.ttf")
kit.FONTS["sans"] = TTFont("/System/Library/Fonts/SFNS.ttf")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SH = os.path.join(ROOT, "shots"); OUT = os.path.join(ROOT, "assets", "os"); os.makedirs(OUT, exist_ok=True)
BG, PANEL, LINE, OR, WW, GR, DIM = "#0F0F10", "#161618", "#2A2A2E", "#FF6A1A", "#F3EDE4", "#8C8782", "#4E4B48"
W = 1000

def img(path, x, y, w, h, crop=None, maxw=720, q=72, extra=""):
    im = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", im.size, (0, 0, 0, 255)); bg.alpha_composite(im); im = bg.convert("RGB")
    if crop: im = im.crop(crop)
    s = min(1, maxw / im.width); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True)
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMin slice" href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" {extra}/>'

def R(x, y, w, h, fill=PANEL, st=LINE, sw=1, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{st}" stroke-width="{sw}" {extra}/>'
def L(x1, y1, x2, y2, c=LINE, w=1, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" {extra}/>'
def t(s, x, y, size=13, font="mono", fill=WW, anchor="start", **k): return T(s, x, y, size, font, fill, anchor, **k)
def ticks(x, y, w):  # a measuring rule
    return "".join(L(x + i * 10, y, x + i * 10, y + (8 if i % 5 == 0 else 4), DIM, 1) for i in range(int(w / 10) + 1))
def corner(x, y, s=14, c=OR, flip=(1, 1)):
    fx, fy = flip
    return f'<path d="M{x},{y + s*fy} L{x},{y} L{x + s*fx},{y}" fill="none" stroke="{c}" stroke-width="1.6"/>'
def frame(x, y, w, h, c=OR):
    return corner(x, y, 14, c, (1, 1)) + corner(x + w, y, 14, c, (-1, 1)) + corner(x, y + h, 14, c, (1, -1)) + corner(x + w, y + h, 14, c, (-1, -1))

STYLE = """<style>
.in{animation:in .5s cubic-bezier(.2,.7,.2,1) backwards}
@keyframes in{from{opacity:0;transform:translateY(6px)}}
.blink{animation:blink 1.1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.pulse{animation:pulse 4s ease-in-out infinite}
@keyframes pulse{50%{opacity:.55}}
.sweep{animation:sweep 7s linear infinite}
@keyframes sweep{from{transform:translateX(-300px)}to{transform:translateX(1300px)}}
.cyc{opacity:0;animation:cyc 12s infinite}
.cyc0{opacity:1;animation:cyc0 12s infinite}
@keyframes cyc0{0%,30%{opacity:1}33%,97%{opacity:0}100%{opacity:1}}
@keyframes cyc{0%,33%{opacity:0}36%,63%{opacity:1}66%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.cyc{opacity:0}.cyc0{opacity:1}}
</style>"""

def svg(h, body, title, desc, glow=(880, 0)):
    gx, gy = glow
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc>{STYLE}
<defs><radialGradient id="glow" cx="{gx/W}" cy="{gy/h}" r=".75"><stop offset="0" stop-color="{OR}" stop-opacity=".22"/><stop offset=".45" stop-color="{OR}" stop-opacity=".04"/><stop offset="1" stop-color="{OR}" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#FFFFFF" stroke-opacity=".035"/></pattern>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .05 0"/></filter>
<linearGradient id="fadeR" x1="0" x2="1"><stop offset="0" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}"/></linearGradient>
<linearGradient id="fadeB" x1="0" x2="0" y1="0" y2="1"><stop offset=".55" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}"/></linearGradient></defs>
<rect width="{W}" height="{h}" rx="14" fill="{BG}"/><rect width="{W}" height="{h}" rx="14" fill="url(#grid)"/><rect width="{W}" height="{h}" rx="14" fill="url(#glow)" class="pulse"/>
{body}<rect width="{W}" height="{h}" rx="14" filter="url(#grain)"/><rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="14" fill="none" stroke="{LINE}"/></svg>'''

def save(n, s):
    s = re.sub(r"(\d+\.\d)\d+", r"\1", s) if False else s
    open(os.path.join(OUT, n), "w").write(s); print(n, os.path.getsize(os.path.join(OUT, n)) // 1024, "KB")

def bar(y, left, right):
    return (t(left, 40, y, 11, "mono", GR, track=1.5) + t(right, W - 40, y, 11, "mono", GR, "end", track=1.5)
            + f'<circle cx="{W-40-M(right,11,"mono",1.5)-14}" cy="{y-4}" r="3.5" fill="{OR}" class="blink"/>' + L(40, y + 14, W - 40, y + 14, LINE))

# ================================================================= 01 BOOT
def boot():
    H = 640; b = [bar(38, "ARPIT.OS  //  PERSONAL ENVIRONMENT", "v26.12  ·  build 0428  ·  NAYA RAIPUR")]
    log = [("0.001", "loading developer profile", "ok"), ("0.214", "connecting to mission control", "ok"),
           ("0.530", "synchronizing project archives", "5 missions"), ("0.812", "loading achievements", "4 insignias"), ("1.004", "environment ready", "")]
    for i, (ts, msg, res) in enumerate(log):
        y = 92 + i * 22; d = .25 + i * .35
        row = t(f"[ {ts} ]", 40, y, 12, "mono", DIM) + t(msg, 140, y, 12, "mono", WW if i == 4 else GR)
        if res:
            x1 = 140 + M(msg, 12, "mono") + 8; x2 = 520 - M(res, 12, "mono") - 10; n = int((x2 - x1) / M(".", 12, "mono"))
            row += t("." * n, x1, y, 12, "mono", DIM) + t(res, 520, y, 12, "mono", OR, "end")
        b.append(f'<g class="in" style="animation-delay:{d}s">{row}</g>')
    b.append(f'<rect x="{140 + M("environment ready", 12, "mono") + 6}" y="{92+4*22-11}" width="8" height="13" fill="{OR}" class="blink"/>')
    # the mark
    big = 236
    b.append(f'<g class="in" style="animation-delay:2s">{t("ARPIT", 34, 440, big, "din", WW)}{t(".OS", 34 + M("ARPIT", big, "din") + 6, 440, big, "din", OR)}</g>')
    b.append(f'<g class="in" style="animation-delay:2.3s">{t("THE DEVELOPER UNIVERSE", 42, 476, 15, "mono", GR, track=7)}</g>')
    # operator panel on the right
    x0 = 610; rows = [("OPERATOR", "Arpit Jindal"), ("ROLE", "Full Stack Developer"), ("BASE", "CSE · IIIT Naya Raipur"),
                      ("INTERESTS", "full stack · web3"), ("", "AI-powered apps · products")]
    pan = [frame(x0 - 20, 74, 370, 180), t("OPERATOR FILE", x0, 98, 11, "mono", OR, track=3)]
    for i, (k, v) in enumerate(rows):
        pan += [t(k, x0, 130 + i * 24, 11, "mono", DIM, track=1.5), t(v, x0 + 96, 130 + i * 24, 14, "sans", WW)]
    b.append(f'<g class="in" style="animation-delay:1.4s">{"".join(pan)}</g>')
    # status line with rotating messages
    st = ["current mission → TrackZa, in active development", "RMS is running at Food Costa right now", "accepting new collaboration requests"]
    y = 560
    b += [L(40, 524, W - 40, 524, LINE), ticks(40, 524, 920), t("STATUS", 40, y, 11, "mono", DIM, track=2), f'<circle cx="118" cy="{y-4}" r="4" fill="{OR}"/>']
    b += [f'<g class="{"cyc0" if i == 0 else "cyc"}" style="animation-delay:{0 if i==0 else (i-1)*4}s">{t(s, 134, y, 14, "mono", WW)}</g>' for i, s in enumerate(st)]
    b += [t("UPTIME  since Aug 2025", W - 40, y, 11, "mono", GR, "end", track=1.5), t("system never sleeps. operator sometimes does.", 40, 600, 11, "mono", DIM)]
    b.append(f'<rect y="0" width="220" height="{H}" fill="url(#fadeR)" opacity=".0"/><rect class="sweep" x="0" y="524" width="160" height="1.4" fill="{OR}"/>')
    save("boot.svg", svg(H, "".join(b), "ARPIT.OS — personal environment",
         "A dark boot screen. Log: loading developer profile, ok; connecting to mission control, ok; synchronizing project archives, 5 missions; loading achievements, 4 insignias; environment ready. Then ARPIT.OS in large letters, subtitled The Developer Universe. Operator file: Arpit Jindal, Full Stack Developer, CSE at IIIT Naya Raipur, interests full stack, web3, AI-powered apps and products. Status: current mission TrackZa."))

# ================================================================= MISSION FILES
def mission_head(num, name, cls, status, sub):
    b = [t(f"MISSION {num}", 40, 48, 12, "mono", OR, track=4), t(cls, W - 40, 48, 11, "mono", GR, "end", track=2), L(40, 62, W - 40, 62, LINE)]
    b += [t(num, 30, 230, 210, "din", "none", extra=f'stroke="{LINE}" stroke-width="1.5"')]
    b += [t(name, 40, 136, 64, "din", WW), t(sub, 42, 166, 15, "sans", GR)]
    b += [R(40, 186, M(status, 11, "mono", 2) + 30, 24, "none", OR, 1), f'<circle cx="54" cy="198" r="3.5" fill="{OR}" class="blink"/>', t(status, 64, 202, 11, "mono", OR, track=2)]
    return "".join(b)

def para(lines, x, y, size=14, font="sans", fill=WW, lead=1.6):
    return "".join(t(l, x, y + i * size * lead, size, font, fill) for i, l in enumerate(lines))

def stack(items, x, y):
    out, cx = [t("STACK", x, y, 10, "mono", DIM, track=2)], x
    cy = y + 22
    for s in items:
        w = M(s, 12, "mono") + 6
        if cx + w > x + 400: cx, cy = x, cy + 20
        out.append(t(s, cx, cy, 12, "mono", WW)); cx += w; out.append(t("/", cx, cy, 12, "mono", OR)); cx += 16
    return "".join(out[:-1])

def m001():
    H = 560
    b = [mission_head("001", "FOOD COSTA MANAGER", "FILE CLASS: CLIENT · REAL WORLD", "DEPLOYED · IN DAILY USE SINCE 13 NOV 2026", "an offline back office for a working restaurant")]
    b += [para(["Daily purchases (kharcha) with an Excel price-list", "import, paid by cash, UPI, card or udhaar. Staff", "attendance and payroll with advances and pending", "balances. Reports as CSV, backup in one click."], 40, 256)]
    b += [para(["Runs offline on the restaurant's own laptop:", "a no-install Windows zip, all data kept on site."], 40, 380, 13, "mono", GR)]
    b += [stack(["React", "Vite", "TypeScript", "Tailwind", "Express", "SQLite"], 40, 460)]
    b += [R(520, 80, 440, 275, "#000", LINE), img(f"{SH}/p/rms-2_kharcha.webp", 520, 80, 440, 275), R(600, 300, 360, 225, "#000", OR, 1.5), img(f"{SH}/p/rms-4_review.png", 600, 300, 360, 225)]
    b += [t("FIG. A — DAILY KHARCHA", 520, 74, 10, "mono", GR, track=1.5), t("FIG. B — CHECK YOUR PURCHASE, ₹614", 600, 545, 10, "mono", GR, track=1.5)]
    save("m001.svg", svg(H, "".join(b), "Mission 001 — Food Costa Manager",
         "Mission 001, Food Costa Manager, deployed and in daily use since 13 November 2026. An offline restaurant management system: daily purchases with Excel price-list import, cash, UPI, card and udhaar payments, staff attendance and payroll, CSV reports and backup. Screenshots of the daily kharcha screen and the purchase review dialog.", (980, 560)))

def m002():
    H = 500
    b = [mission_head("002", "WORDOO", "FILE CLASS: TEAM · EDUCATION", "TEAM PROJECT · ANDROID + WEB", "a reading adventure for children aged five to ten")]
    b += [para(["A gamified, multilingual literacy companion for", "children with reading and writing difficulties.", "A DALI-aligned screening first, then six games,", "speech scored on the phone, English and Hindi,", "and a weekly report for parents."], 40, 256)]
    b += [t("a screening tool — not a diagnosis. it says so.", 40, 420, 12, "mono", OR)]
    b += [stack(["Flutter", "Dart"], 40, 452)]
    for i, (f, x) in enumerate([("still.map.storm.webp", 520), ("char.milo.cheer.webp", 670), ("still.tree.keepers.webp", 820)]):
        y = 90 + (i % 2) * 40
        b += [R(x, y, 140, 300, "#000", OR if i == 1 else LINE, 1.2), img(f"{SH}/{f}", x, y, 140, 300), t(f"0{i+1}", x, y + 320, 10, "mono", GR)]
    b += [t("ART FROM THE GAME ITSELF", 520, 470, 10, "mono", GR, track=1.5)]
    save("m002.svg", svg(H, "".join(b), "Mission 002 — Wordoo",
         "Mission 002, Wordoo, a team project for Android and web. A gamified multilingual literacy screening and practice app for children with reading and writing difficulties, built with Flutter and Dart. Three frames of the game's own painted art, including Milo the fox.", (1000, 120)))

def m003():
    H = 560
    b = [mission_head("003", "SANGAM", "FILE CLASS: CAMPUS · SOCIAL", "LIVE · ANDROID + WEB", "the campus super-app for IIIT Naya Raipur")]
    b += [para(["Anonymous posts and confessions, a meme hub,", "dares with coin prizes and community voting,", "a Question of the Day, matchmaking that opens", "a private chat, and real-time messaging."], 40, 256)]
    b += [para(["Sign-in by @iiitnr.edu.in email only. The Android", "app is a Capacitor shell: every web deploy updates", "every installed phone."], 40, 380, 13, "mono", GR)]
    b += [stack(["React", "Vite", "Capacitor", "Express", "Socket.IO", "Supabase"], 40, 470)]
    for i, (f, lab) in enumerate([("sangam-feed.webp", "FEED"), ("sangam-match.webp", "MATCH"), ("sangam-chat.webp", "CHAT")]):
        x = 520 + i * 150; y = 80 + i * 24
        b += [R(x - 5, y - 5, 140, 290, "#000", OR if i == 1 else LINE, 1.2, 16), f'<clipPath id="ph{i}"><rect x="{x}" y="{y}" width="130" height="280" rx="12"/></clipPath>', img(f"{SH}/p/{f}", x, y, 130, 280, extra=f'clip-path="url(#ph{i})"'), t(lab, x, y + 306, 10, "mono", GR, track=2)]
    save("m003.svg", svg(H, "".join(b), "Mission 003 — Sangam",
         "Mission 003, Sangam, live on Android and web: the campus app for IIIT Naya Raipur with anonymous posts and confessions, memes, dares, a Question of the Day, matchmaking and real-time chat. Three phone screenshots: feed, match and chat.", (980, 0)))

def m004():
    H = 470
    b = [mission_head("004", "TIMELOCK", "FILE CLASS: WEB3 · ON-CHAIN", "STELLAR TESTNET · DEMO OFFLINE", "prediction markets where your answer can't be taken back")]
    b += [para(["Stake on a future outcome and your answer is", "locked on-chain until the unlock time. No", "changing positions. Proportional payouts;", "10 of 10 contract tests passing."], 40, 256)]
    b += [stack(["Rust", "Soroban", "Stellar SDK", "Freighter", "Chart.js"], 40, 410)]
    b += [R(520, 80, 440, 360, "#000", LINE), img(f"{SH}/p/timelock-app.webp", 520, 80, 440, 360, maxw=800), f'<rect x="520" y="80" width="440" height="360" fill="url(#fadeB)"/>']
    b += [t("FIG. — CREATE A PREDICTION (TESTNET VALUES)", 536, 428, 10, "mono", GR, track=1.5)]
    save("m004.svg", svg(H, "".join(b), "Mission 004 — TimeLock",
         "Mission 004, TimeLock, on Stellar testnet: a prediction market built with a Rust Soroban contract where answers stay locked until the unlock time. Screenshot of the Create New Prediction form.", (1000, 470)))

def m005():
    H = 470
    b = [mission_head("005", "PRITHVINET", "FILE CLASS: CIVIC · ACADEMIC PROTOTYPE", "LIVE DEMO · PROTOTYPE", "environmental monitoring for citizens and officers")]
    b += [para(["Four roles — citizen, regional officer, officer,", "head administrator — each see pollution", "indicators by region, and a citizen's report", "is routed to the regional team responsible."], 40, 256)]
    b += [stack(["React", "Vite", "TypeScript", "Recharts", "FastAPI"], 40, 410)]
    b += [R(520, 80, 440, 360, "#000", LINE), img(f"{SH}/p/prithvinet-dashboard.webp", 520, 80, 440, 360, maxw=900), f'<rect x="520" y="80" width="440" height="360" fill="url(#fadeB)"/>']
    b += [t("FIG. — THE DASHBOARD", 536, 428, 10, "mono", GR, track=1.5)]
    save("m005.svg", svg(H, "".join(b), "Mission 005 — PrithviNet",
         "Mission 005, PrithviNet, an academic prototype with a live demo: environmental monitoring with four roles and routed citizen reports. Screenshot of the dashboard.", (0, 470)))

# ================================================================= INVENTORY
def inventory():
    H = 470
    groups = [("LANG", ["C", "C++", "Python", "JavaScript", "TypeScript", "SQL"], "the instruction set"),
              ("INTERFACE", ["HTML", "CSS", "React", "Next.js", "Tailwind"], "what people touch"),
              ("SERVER", ["Node.js", "Express.js", "FastAPI", "Socket.IO"], "what answers back"),
              ("DATA", ["MongoDB", "PostgreSQL", "SQLite", "Supabase"], "where things are kept"),
              ("CHAIN", ["Rust · Soroban", "Midnight Compact"], "experimental drivers"),
              ("TOOLS", ["Git", "GitHub", "Vercel"], "always mounted")]
    b = [bar(38, "SYSTEM INVENTORY  //  LOADED MODULES", "lsmod --human"), t("MODULE GROUP", 40, 86, 10, "mono", DIM, track=2), t("LOADED", 250, 86, 10, "mono", DIM, track=2), t("NOTE", W - 40, 86, 10, "mono", DIM, "end", track=2)]
    for i, (g, mods, note) in enumerate(groups):
        y = 132 + i * 50
        b += [L(40, y + 18, W - 40, y + 18, LINE), t(f"0{i}", 40, y, 11, "mono", OR), t(g, 72, y + 2, 30, "din", WW)]
        cx = 250
        for m in mods:
            b += [t("[", cx, y, 14, "mono", OR), t(m, cx + 12, y, 14, "mono", WW)]; cx += M(m, 14, "mono") + 30; b.append(t("]", cx - 16, y, 14, "mono", OR))
        b.append(t(note, W - 40, y, 11, "mono", GR, "end"))
    b += [t("BUNDLE  mern = mongodb + express + react + node", 40, 446, 12, "mono", OR), t("no percentages were measured.", W - 40, 446, 11, "mono", DIM, "end")]
    save("inventory.svg", svg(H, "".join(b), "System inventory",
         "Loaded modules. Languages: C, C++, Python, JavaScript, TypeScript, SQL. Interface: HTML, CSS, React, Next.js, Tailwind. Server: Node.js, Express.js, FastAPI, Socket.IO. Data: MongoDB, PostgreSQL, SQLite, Supabase. Chain: Rust on Soroban, Midnight Compact. Tools: Git, GitHub, Vercel. Bundle: MERN.", (0, 0)))

# ================================================================= INSIGNIAS
def insignia(cx, cy, shape, icon):
    r = 62; g = []
    if shape == "hex": pts = [(cx + r * math.cos(math.pi / 3 * k + math.pi / 6), cy + r * math.sin(math.pi / 3 * k + math.pi / 6)) for k in range(6)]
    elif shape == "dia": pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
    elif shape == "shield": pts = [(cx - 52, cy - 58), (cx + 52, cy - 58), (cx + 52, cy + 6), (cx, cy + 64), (cx - 52, cy + 6)]
    else: pts = [(cx + r * math.cos(math.pi / 4 * k), cy + r * math.sin(math.pi / 4 * k)) for k in range(8)]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"
    g += [f'<path d="{d}" fill="#1B1B1E" stroke="{OR}" stroke-width="1.6"/>', f'<path d="{d}" fill="none" stroke="{OR}" stroke-opacity=".25" stroke-width="8"/>']
    I = {"deploy": f"M{cx},{cy-26} L{cx+14},{cy+6} L{cx+6},{cy+6} L{cx+6},{cy+24} L{cx-6},{cy+24} L{cx-6},{cy+6} L{cx-14},{cy+6}Z",
         "flag": f"M{cx-14},{cy+26} L{cx-14},{cy-26} M{cx-14},{cy-24} L{cx+18},{cy-16} L{cx-14},{cy-4}",
         "brain": f"M{cx-18},{cy+18} L{cx-18},{cy-6} L{cx},{cy-24} L{cx+18},{cy-6} L{cx+18},{cy+18} M{cx-18},{cy-6} L{cx+18},{cy-6} M{cx},{cy-24} L{cx},{cy+18}",
         "bulb": f"M{cx-12},{cy+10} Q{cx-24},{cy-8} {cx-10},{cy-22} Q{cx},{cy-30} {cx+10},{cy-22} Q{cx+24},{cy-8} {cx+12},{cy+10} Z M{cx-8},{cy+16} L{cx+8},{cy+16} M{cx-5},{cy+22} L{cx+5},{cy+22}"}
    g.append(f'<path d="{I[icon]}" fill="none" stroke="{WW}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>')
    return "".join(g)

def achievements():
    H = 430
    items = [("dia", "deploy", "FIRST DEPLOYMENT", "Food Costa Manager", "delivered to a real client", "13 NOV 2026"),
             ("shield", "flag", "HACKATHON SURVIVOR", "HackBIOS 2K26", "4th of 80 finalist teams", "9–10 OCT 2026"),
             ("hex", "brain", "COMPETITIVE MIND", "Jigyasa, IIM Indore", "top 8 of 500+ teams", "16–18 JAN 2026"),
             ("oct", "bulb", "PRODUCT THINKER", "SIGMOYD", "product, content & design intern", "OCT–DEC 2025")]
    b = [bar(38, "ACHIEVEMENT ARCHIVE  //  INSIGNIAS UNLOCKED", "4 / ∞")]
    for i, (sh, ic, name, src, what, when) in enumerate(items):
        cx = 140 + i * 240
        b += [f'<g class="in" style="animation-delay:{.2 + i*.25}s">', insignia(cx, 170, sh, ic), t(name, cx, 280, 24, "din", WW, "middle"), t(src, cx, 306, 13, "sans", OR, "middle"),
              t(what, cx, 328, 11, "mono", GR, "middle"), t(when, cx, 360, 10, "mono", DIM, "middle", track=2), "</g>"]
    b += [L(40, 388, W - 40, 388, LINE), t("next insignia: locked. requirements unknown. working on it.", 40, 412, 11, "mono", DIM)]
    save("achievements.svg", svg(H, "".join(b), "Achievement archive",
         "Four insignias. First Deployment: Food Costa Manager, delivered to a real client, 13 November 2026. Hackathon Survivor: HackBIOS 2K26, 4th of 80 finalist teams, 9 to 10 October 2026. Competitive Mind: Jigyasa at IIM Indore, top 8 of 500+ teams, January 2026. Product Thinker: SIGMOYD, product, content and design intern, October to December 2025.", (500, 170)))

# ================================================================= TELEMETRY (real snapshot)
def telemetry():
    d = json.load(open(f"{SH}/telemetry.json"))["data"]["user"]; cal = d["contributionsCollection"]["contributionCalendar"]
    H = 330; b = [bar(38, "SYSTEM TELEMETRY  //  SNAPSHOT 13 DEC 2026", "source: GitHub API")]
    weeks = cal["weeks"]; mx = max(dd["contributionCount"] for w in weeks for dd in w["contributionDays"]) or 1
    for i, w in enumerate(weeks):
        for dd in w["contributionDays"]:
            j = __import__("datetime").date.fromisoformat(dd["date"]).isoweekday() % 7
            c = dd["contributionCount"]; op = 0 if c == 0 else .25 + .75 * min(1, c / max(4, mx * .6))
            b.append(f'<rect x="{40 + i*17.4:.1f}" y="{78 + j*17.4:.1f}" width="14" height="14" rx="2" fill="{OR if c else "#1E1E21"}" fill-opacity="{op if c else 1}"/>')
    stats = [(str(cal["totalContributions"]), "contributions, last 12 months"), (str(d["repositories"]["totalCount"]), "public repositories"), ("AUG 2025", "on GitHub since")]
    for i, (v, k) in enumerate(stats):
        x = 40 + i * 230
        b += [t(v, x, 274, 46, "din", WW), t(k, x, 296, 11, "mono", GR)]
    b += [t("LANGUAGE MIX · PUBLIC REPOS", 730, 238, 10, "mono", DIM, track=1.5)]
    langs = [("TypeScript", 6), ("Python", 5), ("HTML", 4), ("JavaScript", 1), ("CSS", 1), ("Shell", 1)]
    x = 730
    for nm, n in langs:
        w = n / 18 * 220; b.append(R(x, 250, w - 2, 8, OR, "none", 0, extra=f'fill-opacity="{.35 + n/10}"')); x += w
    b += [t("TS 6 · PY 5 · HTML 4 · JS · CSS · SH", 730, 278, 11, "mono", GR), t("private repos not counted.", 730, 296, 11, "mono", DIM)]
    save("telemetry.svg", svg(H, "".join(b), "System telemetry",
         f"A contribution heatmap for the last twelve months: {cal['totalContributions']} public contributions, {d['repositories']['totalCount']} public repositories, on GitHub since August 2025. Language mix of public repositories: TypeScript 6, Python 5, HTML 4, JavaScript, CSS and Shell 1 each. Snapshot taken 13 December 2026.", (1000, 330)))

# ================================================================= SHUTDOWN
def shutdown():
    H = 400; b = [bar(38, "SESSION  //  operator@arpit.os", "pid 1 · cannot be killed")]
    b += [f'<g class="in" style="animation-delay:.2s">{t("$ shutdown -h now", 40, 100, 15, "mono", GR)}</g>', f'<g class="in" style="animation-delay:.7s">{t("shutdown: request ignored.", 40, 126, 15, "mono", DIM)}</g>']
    b += [f'<g class="in" style="animation-delay:1.2s">{t("END OF SESSION?", 40, 226, 92, "din", WW)}{t("NOT REALLY.", 40 + M("END OF SESSION? ", 92, "din"), 226, 92, "din", OR)}</g>']
    b += [f'<g class="in" style="animation-delay:1.8s">{t("NEW COLLABORATION REQUESTS:", 40, 290, 22, "mono", WW)}{t("ACCEPTED", 40 + M("NEW COLLABORATION REQUESTS: ", 22, "mono"), 290, 22, "mono", OR)}</g>']
    b += [f'<rect x="{40 + M("NEW COLLABORATION REQUESTS: ACCEPTED", 22, "mono") + 8}" y="272" width="12" height="22" fill="{OR}" class="blink"/>']
    b += [L(40, 330, W - 40, 330, LINE), ticks(40, 330, 920), t("open a channel below ↓", 40, 368, 12, "mono", GR), t("ARPIT.OS v26.12", W - 40, 368, 12, "mono", DIM, "end")]
    save("shutdown.svg", svg(H, "".join(b), "End of session? Not really.",
         "A terminal: shutdown -h now; shutdown: request ignored. Then large text: END OF SESSION? NOT REALLY. New collaboration requests: accepted.", (0, 400)))

for f in (boot, m001, m002, m003, m004, m005, inventory, achievements, telemetry, shutdown): f()
