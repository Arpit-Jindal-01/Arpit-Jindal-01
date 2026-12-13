import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SH = os.path.join(ROOT, "shots")
OUT = os.path.join(ROOT, "assets")
os.makedirs(OUT, exist_ok=True)
W = 1000

def fit(s, font, maxw, track=0):
    return maxw / measure(s, 100, font, track / 1) * 100

def rail(y, left, mid, right):
    return (text(left, 50, y, 12, "mono", INK) + text(mid, W / 2, y, 12, "cond", INK, "middle", 2.4)
            + text(right, W - 50, y, 12, "mono", INK, "end") + rule(50, y + 14, W - 50, y + 14, INK, .8))

def save(name, h, body, title):
    with open(os.path.join(OUT, name), "w") as f: f.write(page(W, h, body, title))
    print(name, os.path.getsize(os.path.join(OUT, name)) // 1024, "KB")

# ------------------------------------------------------------------ 00 COVER
def cover():
    H = 1320; b = []
    ghost = ["createdb trackza && createdb trackza_test", "npm run db:migrate", "cd Frontend && npm run build && npx cap sync android",
             "stake(prediction_id, user, choice, amount, token)", "MAIL_POLLER=off", "flutter run -d chrome", "uvicorn main:app --reload",
             "git commit -m \"it works, don't touch it\"", "./gradlew assembleRelease", "SELECT * FROM orders WHERE train_no = 20941;",
             "npx cap sync android", "createdb trackza", "resolve(admin, prediction_id, winner_choice)", "npm test"]
    g = "".join(text(l, 0, 0, 30, "mono", BEIGE, extra=f'transform="translate({-40 + (i * 137) % 260} {140 + i * 88}) rotate(-7)"') for i, l in enumerate(ghost))
    b.append(f'<g opacity=".42">{g}</g>')
    b.append(rail(42, "DOC. AJ—001", "THE PALIMPSEST · AN ARCHIVE OF WORK IN PROGRESS", "ED. 13 · XII · 2026"))
    s1 = 170
    b.append(text("I MAKE", 50, 245, s1, "didot"))
    b.append(text("THINGS", W - 50, 395, s1, "didot", anchor="end"))
    s3 = fit("THAT DIDN’T", "didot", 900)
    b.append(text("THAT", 50, 550, s3, "didot"))
    xd = 50 + measure("THAT ", s3, "didot")
    b.append(text("DIDN’T", xd, 550, s3, "didot", RED))
    b.append(text("EXIST", 50, 700, s1, "didot"))
    sy = fit("YESTERDAY.", "didot-i", 900)
    b.append(text("YESTERDAY.", 50, 850, sy, "didot-i"))
    b.append(scribble_circle(xd + measure("DIDN’T", s3, "didot") / 2, 500, measure("DIDN’T", s3, "didot") / 2 + 26, 78, rot=-3))
    b.append(text("the important word.", 590, 445, 30, "hand", RED, extra='transform="rotate(-6 590 445)"'))
    b.append(text("¹", W - 62, 640, 30, "didot", RED))
    b.append(rule(50, 905, W - 50, 905, INK, .8))
    b.append(text("And then I try to make them better.", 50, 965, 44, "didot-i"))
    ub = 50 + measure("And then I try to make them ", 44, "didot-i")
    b.append(f'<path d="M{ub},982 C{ub+60},976 {ub+130},988 {ub+measure("better.",44,"didot-i")+8},977" fill="none" stroke="{RED}" stroke-width="2.4" stroke-linecap="round"/>')
    # name block
    b.append(text("ARPIT", 50, 1110, 92, "cond-x"))
    b.append(text("JINDAL", 50, 1196, 92, "cond-x"))
    b.append(text("CSE STUDENT — IIIT NAYA RAIPUR", 52, 1236, 15, "cond", INK, track=3))
    b.append(text("full stack developer / ai builder / web3 explorer", 52, 1262, 15, "mono", RED))
    b.append(rule(520, 1040, 520, 1262, INK, .6))
    b.append(para(["Student by enrolment, builder by habit.", "I write software for train kitchens, campus", "feeds, children learning to read and the", "occasional blockchain. Most of it began as",
                   "a problem somebody complained about", "within earshot of me."], 548, 1062, 21, "bask-i", lead=1.42))
    b.append(text("¹ the important word, and the reason for everything that follows.", 548, 1268, 11, "mono", INK, op=.8))
    b.append(text("FIG. 0 — SELF-PORTRAIT AS A TO-DO LIST", 0, 0, 11, "cond", INK, track=3, extra=f'transform="translate({W-20} 300) rotate(90)"'))
    for x, y in [(22, 22), (W - 22, 22), (22, H - 22), (W - 22, H - 22)]: b.append(regmark(x, y))
    save("00-cover.svg", H, "".join(b), "I make things that didn't exist yesterday. Arpit Jindal.")

# ------------------------------------------------------------------ 01 TRACKZA
def trackza():
    H = 1080; b = []
    b.append(rail(42, "ARTIFACT 01 / 04", "ORDER MANAGEMENT · NEXT.JS · POSTGRESQL", "AJ—001 · p. 2"))
    b.append(text("01", W - 40, 330, 330, "didot", "none", "end", extra=f'stroke="{BEIGE}" stroke-width="2"'))
    # full hero, duotone, bleeding off the left edge
    b.append(image(f"{SH}/trackza.png", -60, 92, 700, 438, gray=True))
    # the board, in colour, laid over it
    b.append(f'<rect x="458" y="300" width="500" height="294" fill="{INK}"/>')
    b.append(image(f"{SH}/trackza.png", 466, 308, 484, 278, crop=(736, 232, 1340, 632)))
    b.append(text("FIG. 1a  the landing page, desaturated", 50, 560, 11, "mono", INK))
    b.append(text("FIG. 1b  the board itself, as it should be: in colour", 466, 614, 11, "mono", INK))
    b.append(arrow("M330,690 C390,700 420,650 470,600"))
    b.append(text("six apps, six inboxes —", 120, 700, 30, "hand", RED, extra='transform="rotate(-3 120 700)"'))
    b.append(text("one kitchen board.", 150, 736, 30, "hand", RED, extra='transform="rotate(-3 150 736)"'))
    b.append(text("TrackZa", 46, 880, 150, "didot"))
    b.append(text("for kitchens that feed trains.", 52, 930, 28, "didot-i"))
    b.append(rule(600, 790, 600, 1010, INK, .6))
    notes = ["Zoop, RailRestro, Yatri Restro,", "RajBhog Khana, HomeBytes and", "Gofoodieonline each email their", "orders. TrackZa reads the Gmail", "inbox every 30 seconds, read-only,", "and turns every email into one", "standard order, train by train."]
    b.append(para(notes, 624, 808, 15, "mono", INK, lead=1.5))
    b.append(text("restaurants isolated by Postgres row-level security", 624, 990, 12, "mono", RED))
    b.append(text("— NOT by hoping the frontend behaves.", 624, 1008, 12, "mono", RED))
    b.append(regmark(22, 22)); b.append(regmark(W - 22, H - 22))
    save("01-trackza.svg", H, "".join(b), "Artifact 01: TrackZa")

# ------------------------------------------------------------------ 02 SANGAM
def sangam():
    H = 1120; b = []
    b.append(rail(42, "ARTIFACT 02 / 04", "CAMPUS SUPER APP · REACT · SOCKET.IO · SUPABASE", "AJ—001 · p. 3"))
    b.append(text("Sangam", 0, 0, 260, "didot", extra=f'transform="translate(250 1080) rotate(-90)"'))
    b.append(text("(n.) a meeting point.", 0, 0, 26, "didot-i", RED, extra='transform="translate(290 1080) rotate(-90)"'))
    # phone, tall and narrow
    b.append(f'<rect x="352" y="104" width="300" height="640" rx="34" fill="{INK}"/>')
    b.append(image(f"{SH}/sangamshared.png", 364, 116, 276, 616, crop=(26, 0, 390, 844), extra='clip-path="url(#ph)"'))
    b.append('<defs><clipPath id="ph"><rect x="364" y="116" width="276" height="616" rx="24"/></clipPath></defs>')
    b.append(scribble_circle(505, 355, 140, 34, rot=-2))
    b.append(arrow("M690,505 C720,450 690,370 655,360"))
    b.append(text("college emails only.", 680, 540, 28, "hand", RED, extra='transform="rotate(-4 680 540)"'))
    b.append(text("the bouncer at the door.", 690, 574, 22, "hand", RED, extra='transform="rotate(-4 690 574)"'))
    b.append(text("FIG. 2  sign-in, live build", 364, 768, 11, "mono"))
    idx = [("i", "feed", "public or anonymous"), ("ii", "memes", "full-screen reels"), ("iii", "dares", "coin prize · proof · community vote"),
           ("iv", "matchmaking", "mutual swipe opens a chat"), ("v", "chat", "real time, voice notes, read receipts"), ("vi", "question of the day", "one poll, whole campus")]
    y = 130
    b.append(text("CONTENTS", 700, y - 10, 12, "cond", INK, track=3)); b.append(rule(700, y, 960, y, INK, .8))
    for n, t, d in idx:
        y += 52
        b.append(text(n, 700, y, 14, "didot-i", RED)); b.append(text(t, 732, y, 26, "didot")); b.append(text(d, 732, y + 18, 11, "mono", INK, op=.8))
    b.append(rule(352, 820, 960, 820, INK, .8))
    b.append(para(["One app for IIIT Naya Raipur. The Android app is a thin", "Capacitor shell around the website, so every web deploy", "updates every installed phone on its next launch."], 352, 858, 17, "mono", lead=1.55))
    b.append(text("v1.9.0 · 5.3 MB · Android 7.0+", 352, 960, 15, "mono-b", RED))
    b.append(image(f"{SH}/sangam-dl.png", 640, 940, 320, 120, crop=(496, 600, 944, 812), gray=True))
    b.append(text("FIG. 2b  the download page", 640, 1080, 11, "mono"))
    b.append(regmark(W - 22, 22)); b.append(regmark(22, H - 22))
    save("02-sangam.svg", H, "".join(b), "Artifact 02: Sangam")

# ------------------------------------------------------------------ 03 WORDOO (contact sheet)
def wordoo():
    H = 900; b = []
    b.append(rail(42, "ARTIFACT 03 / 04", "LITERACY COMPANION · FLUTTER · CO-BUILT", "AJ—001 · p. 4"))
    b.append(text("Wordoo", 50, 200, 140, "didot"))
    b.append(text("a reading adventure for children aged five to ten", 56, 245, 24, "didot-i"))
    # contact sheet strip
    b.append(f'<rect x="0" y="300" width="{W}" height="330" fill="{INK}"/>')
    for i in range(34): b.append(f'<rect x="{12 + i*29.5}" y="310" width="14" height="10" rx="2" fill="{PAPER}" opacity=".85"/><rect x="{12 + i*29.5}" y="610" width="14" height="10" rx="2" fill="{PAPER}" opacity=".85"/>')
    frames = [("still.map.storm.webp", 30, 330, 290, 270, True), ("char.milo.cheer.webp", 345, 330, 290, 270, False), ("still.tree.keepers.webp", 660, 330, 310, 270, True)]
    for i, (f, x, y, w, h, g) in enumerate(frames):
        b.append(image(f"{SH}/{f}", x, y, w, h, gray=g))
        b.append(text(f"{14+i}A", x + 4, y - 0 + h + 16, 10, "mono-b", "#e3b341"))
    b.append(scribble_circle(490, 465, 165, 150, rot=4))
    b.append(text("this one.", 700, 690, 34, "hand", RED, extra='transform="rotate(-5 700 690)"'))
    b.append(arrow("M690,676 C640,660 620,640 600,622"))
    b.append(text("FIG. 3  contact sheet, the project’s own painted art", 30, 656, 11, "mono", INK))
    b.append(para(["A DALI-aligned reading screening, then play.", "Speech is scored on the phone; English and", "Hindi; six playable games; a weekly report", "for parents. Not a diagnosis — it says so."], 50, 740, 17, "mono", lead=1.55))
    b.append(text("Milo the fox. Not my drawing; my code.", 600, 820, 13, "mono", RED))
    b.append(text("Built with a team; I’m one of the hands.", 600, 840, 13, "mono", RED))
    save("03-wordoo.svg", H, "".join(b), "Artifact 03: Wordoo")

# ------------------------------------------------------------------ 04 PRITHVINET (no screenshots: a drawing)
def prithvi():
    H = 880; b = []
    b.append(rail(42, "ARTIFACT 04 / 04", "ENVIRONMENTAL INTELLIGENCE · REACT · FASTAPI", "AJ—001 · p. 5"))
    b.append(text("Prithvi", 50, 210, 150, "didot")); b.append(text("Net", 50 + measure("Prithvi", 150, "didot"), 210, 150, "didot-i", RED))
    b.append(text("pṛthvī — the earth. a platform for watching it.", 56, 252, 22, "didot-i"))
    # engineering sketch: four roles as a chain of command, drawn on a grid
    gx, gy = 50, 300
    grid = "".join(rule(gx + i*30, gy, gx + i*30, gy + 380, BEIGE, .7) for i in range(31)) + "".join(rule(gx, gy + j*30, gx + 900, gy + j*30, BEIGE, .7) for j in range(13))
    b.append(grid)
    roles = [("CITIZEN", "reports a concern", 110), ("REGIONAL OFFICER", "sees their region", 330), ("OFFICER", "acts on it", 550), ("HEAD ADMINISTRATOR", "sees everything", 770)]
    for i, (r, d, x) in enumerate(roles):
        y = 600 - i * 80
        b.append(f'<rect x="{x-80}" y="{y-34}" width="190" height="58" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>')
        b.append(text(r, x + 15, y - 6, 15, "cond", INK, "middle", 1.5)); b.append(text(d, x + 15, y + 14, 12, "mono", INK, "middle"))
        if i < 3: b.append(arrow(f"M{x+112},{y-10} L{x+138},{y-62}", INK, 1.2))
    b.append(text("SO₂", 120, 380, 54, "didot", RED)); b.append(text("O₂", 240, 380, 54, "didot", RED))
    b.append(text("indicators on the dashboard", 120, 405, 12, "mono", RED))
    b.append(text("FIG. 4  drawn, not screenshotted: there is no live deployment to photograph.", 50, 708, 11, "mono"))
    b.append(para(["Citizens, regional officers, officers and a head", "administrator each get their own view of pollution", "indicators, a regional map and reports, with a slot", "for forecasts once a model and real data are wired in."], 50, 760, 16, "mono", lead=1.55))
    b.append(text("an honest prototype.", 640, 800, 32, "hand", RED, extra='transform="rotate(-4 640 800)"'))
    b.append(text("the README says so too.", 660, 836, 22, "hand", RED, extra='transform="rotate(-4 660 836)"'))
    save("04-prithvinet.svg", H, "".join(b), "Artifact 04: PrithviNet")

# ------------------------------------------------------------------ 05 CATALOGUE OF LESSER WORKS
def catalogue():
    H = 820; b = []
    b.append(rail(42, "APPENDIX A", "CATALOGUE OF LESSER WORKS", "AJ—001 · p. 6"))
    b.append(text("Also in the", 50, 150, 64, "didot-i")); b.append(text("drawer.", 50 + measure("Also in the ", 64, "didot-i"), 150, 64, "didot", RED))
    rows = [("A.1", "TimeLock Predictions", "Rust · Stellar Soroban", "prediction market where a stake can’t be taken back. 10 / 10 contract tests."),
            ("A.2", "Midnight NFT Auction", "Compact · React", "sealed bids, zero-knowledge design. A prototype, and labelled one."),
            ("A.3", "ConfidentialKYC", "Compact · Midnight", "prove who you are without handing over who you are."),
            ("A.4", "Enterprise GenAI Data Copilot", "FastAPI · Next.js", "ask a database a question in plain English."),
            ("A.5", "Land Monitoring & Drone Survey", "FastAPI · PyTorch", "satellite imagery for industrial land."),
            ("A.6", "AI Interview Simulator", "Python", "asks role-based questions, scores, explains the score."),
            ("A.7", "eSim Tool Manager", "Python", "installs Ngspice, KiCad & co. FOSSEE screening task."),
            ("A.8", "Voice Changer", "React · Web Audio API", "your voice, live, slightly wrong on purpose.")]
    y = 220
    for n, t, s, d in rows:
        b.append(rule(50, y - 30, W - 50, y - 30, INK, .5))
        b.append(text(n, 50, y, 13, "mono-b", RED)); b.append(text(t, 110, y + 2, 28, "didot"))
        b.append(text(s.upper(), W - 50, y - 4, 11, "cond", INK, "end", 2)); b.append(text(d, 110, y + 24, 12, "mono", INK, op=.85))
        y += 72
    b.append(rule(50, y - 30, W - 50, y - 30, INK, .5))
    b.append(text("not every experiment becomes a product. that’s rather the point.", 50, y + 6, 26, "hand", RED))
    save("05-catalogue.svg", H, "".join(b), "Appendix A: catalogue of lesser works")

# ------------------------------------------------------------------ 06 EXPERIMENTS: typographic index
def experiments():
    H = 760; b = []
    b.append(rail(42, "APPENDIX B", "INDEX OF MATERIALS & METHODS", "AJ—001 · p. 7"))
    cols = [("IN DAILY USE", ["TypeScript", "React", "Next.js", "Node · Express", "PostgreSQL", "Supabase", "Tailwind", "Python · FastAPI"], "didot", 34),
            ("BEING LEARNT, LOUDLY", ["Row-level security", "Socket.IO", "Capacitor", "Flutter · Dart", "Drizzle ORM", "PyTorch"], "didot-i", 30),
            ("ON THE BENCH", ["Rust · Soroban", "Compact · Midnight", "zero-knowledge proofs", "Web Audio API", "IMAP & mail parsing", "LLM pipelines"], "mono", 17)]
    xs = [50, 380, 700]
    for (h, items, f, s), x in zip(cols, xs):
        b.append(text(h, x, 120, 12, "cond", RED, track=3)); b.append(rule(x, 132, x + 260, 132, INK, .8))
        for i, it in enumerate(items):
            b.append(text(it, x, 180 + i * (s * 1.75), s, f))
    b.append(text("No percentages. Nobody is 87% good at Postgres.", 50, 680, 30, "hand", RED, extra='transform="rotate(-2 50 680)"'))
    b.append(text("Index compiled from the repositories themselves, not from optimism.", 50, 730, 12, "mono"))
    save("06-index.svg", H, "".join(b), "Appendix B: index of materials and methods")

# ------------------------------------------------------------------ 07 ACHIEVEMENTS
def record():
    H = 620; b = []
    b.append(rail(42, "APPENDIX C", "RECORD OF PROCEEDINGS", "AJ—001 · p. 8"))
    b.append(text("4", 50, 330, 260, "didot", RED)); b.append(text("/80", 50 + measure("4", 260, "didot"), 330, 80, "didot"))
    b.append(text("HackBIOS 2K26", 60, 440, 34, "didot-i")); b.append(text("FOURTH OF 80 FINALIST TEAMS", 62, 468, 13, "cond", INK, track=3))
    b.append(rule(500, 110, 500, 500, INK, .6))
    b.append(text("top", 540, 180, 40, "didot-i")); b.append(text("8", 610, 330, 260, "didot", RED)); b.append(text("/500+", 610 + measure("8", 260, "didot"), 330, 70, "didot"))
    b.append(text("Jigyasa, IIM Indore", 540, 440, 34, "didot-i")); b.append(text("TOP EIGHT OF 500+ TEAMS", 542, 468, 13, "cond", INK, track=3))
    b.append(text("no trophies were photographed in the making of this page.", 50, 565, 22, "hand", RED))
    save("07-record.svg", H, "".join(b), "Appendix C: HackBIOS 2K26, 4th of 80 finalists; Jigyasa IIM Indore, top 8 of 500+ teams")

# ------------------------------------------------------------------ 08 COLOPHON
def colophon():
    H = 860; b = []
    b.append(rail(42, "DOC. AJ—001", "LAST PAGE · FOR NOW", "p. ∞"))
    lines = ["THIS", "DOCUMENT", "IS STILL", "BEING WRIT"]
    s = fit("BEING WRIT", "didot", 760)
    for i, l in enumerate(lines): b.append(text(l, 50, 220 + i * s * .86, s, "didot"))
    xe = 50 + measure("BEING WRIT", s, "didot")
    yb = 220 + 3 * s * .86
    b.append(f'<rect x="{xe+10}" y="{yb - s*.72}" width="10" height="{s*.8}" fill="{RED}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>')
    b.append(text("— ten.", xe + 36, yb - s * .45, 32, "hand", RED, extra=f'transform="rotate(-8 {xe+36} {yb - s*.45})"'))
    b.append(rule(50, yb + 60, W - 50, yb + 60, INK, .8))
    b.append(para(["There are more ideas than time, more problems than", "solutions, and plenty of things left to build."], 50, yb + 110, 26, "bask-i", lead=1.45))
    b.append(text("COLOPHON — set in Didot, Futura Condensed, Courier and a borrowed hand.", 50, H - 40, 11, "mono"))
    b.append(text("Printed on GitHub. Paper: #EEE9DF.", W - 50, H - 40, 11, "mono", RED, "end"))
    for x, y in [(22, 22), (W - 22, 22), (22, H - 22), (W - 22, H - 22)]: b.append(regmark(x, y))
    save("08-colophon.svg", H, "".join(b), "This document is still being written.")

for fn in [cover, trackza, sangam, wordoo, prithvi, catalogue, experiments, record, colophon]: fn()
