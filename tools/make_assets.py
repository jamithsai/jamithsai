"""Generates the pixel-art SVGs used by the profile README.

Run: python tools/make_assets.py   (writes into ../assets)
"""
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

BG = "#0B1020"
BG2 = "#0F1730"
B1 = "#121A30"
B2 = "#18223D"
B3 = "#1F2B4C"
AMBER = "#F2B84B"
AMBER_DIM = "#8C6A2C"
IVORY = "#E8E4DA"
MUTED = "#8A97BA"
LINE = "#2A3658"
MONO = "ui-monospace, 'SFMono-Regular', 'Cascadia Code', Consolas, 'Courier New', monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def sky(w, h, rnd, star_top, star_bottom, n_stars):
    out = [f'<rect width="{w}" height="{h}" fill="{BG}"/>']
    # retro banding near the horizon
    for i, c in enumerate(["#0D1326", "#10172D", "#121A33"]):
        y = int(h * (0.45 + i * 0.12))
        out.append(f'<rect y="{y}" width="{w}" height="{h - y}" fill="{c}"/>')
    for _ in range(n_stars):
        x = rnd.randrange(0, w // 3) * 3
        y = rnd.randrange(star_top // 3, star_bottom // 3) * 3
        s = rnd.choice([3, 3, 3, 6])
        op = rnd.choice(["0.35", "0.55", "0.8"])
        anim = ""
        if rnd.random() < 0.3:
            dur = rnd.uniform(2.5, 5.5)
            anim = (f'<animate attributeName="opacity" values="{op};0.1;{op}" '
                    f'dur="{dur:.1f}s" repeatCount="indefinite"/>')
        out.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{IVORY}" opacity="{op}">{anim}</rect>')
    return out


def moon(cx, cy, r, p=6):
    out = []
    for gy in range(-r, r + 1, p):
        for gx in range(-r, r + 1, p):
            if gx * gx + gy * gy <= r * r:
                out.append(f'<rect x="{cx + gx}" y="{cy + gy}" width="{p}" height="{p}" fill="#EFE3C2"/>')
    for dx, dy in [(-12, -6), (6, 6), (-2, 14), (12, -12)]:
        out.append(f'<rect x="{cx + dx}" y="{cy + dy}" width="{p}" height="{p}" fill="#D7C79C"/>')
    return out


def skyline(w, base, rnd, layers):
    out = []
    for (color, hmin, hmax, lit) in layers:
        x = -rnd.randrange(0, 30)
        while x < w:
            bw = rnd.randrange(5, 13) * 6
            bh = rnd.randrange(hmin, hmax) * 6
            top = base - bh
            out.append(f'<rect x="{x}" y="{top}" width="{bw}" height="{bh}" fill="{color}"/>')
            if rnd.random() < 0.25:  # antenna
                out.append(f'<rect x="{x + bw // 2 - 3}" y="{top - 18}" width="6" height="18" fill="{color}"/>')
                if rnd.random() < 0.5:
                    out.append(f'<rect x="{x + bw // 2 - 3}" y="{top - 24}" width="6" height="6" fill="#D8574B">'
                               f'<animate attributeName="opacity" values="1;0.2;1" dur="2.2s" repeatCount="indefinite"/></rect>')
            if lit:
                for wy in range(top + 12, base - 12, 18):
                    for wx in range(x + 6, x + bw - 6, 12):
                        r = rnd.random()
                        if r < lit:
                            c = AMBER if rnd.random() < 0.7 else AMBER_DIM
                            anim = ""
                            if rnd.random() < 0.06:
                                anim = (f'<animate attributeName="opacity" values="1;1;0.15;1" '
                                        f'dur="{rnd.uniform(3, 7):.1f}s" repeatCount="indefinite"/>')
                            out.append(f'<rect x="{wx}" y="{wy}" width="6" height="6" fill="{c}">{anim}</rect>')
            x += bw + rnd.randrange(0, 3) * 6
    return out


def chip(x, y, text, size=13, pad=12, stroke=LINE, fill=BG, color=IVORY):
    w = int(len(text) * size * 0.62) + pad * 2
    return w, (f'<rect x="{x}" y="{y}" width="{w}" height="{size + 14}" rx="5" fill="{fill}" stroke="{stroke}"/>'
               f'<text x="{x + w / 2}" y="{y + size + 4}" text-anchor="middle" font-family="{MONO}" '
               f'font-size="{size}" fill="{color}">{esc(text)}</text>')


def banner():
    W, H = 1200, 360
    rnd = random.Random(7)
    parts = sky(W, H, rnd, 0, 220, 90)
    parts += moon(1068, 72, 36)
    parts += skyline(W, H, rnd, [(B1, 14, 34, 0.10), (B2, 8, 22, 0.22), (B3, 3, 11, 0.30)])
    # center panel
    px, py, pw, ph = 270, 52, 660, 226
    parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{BG}" fill-opacity="0.92" stroke="{AMBER}" stroke-width="2"/>')
    parts.append(f'<rect x="{px + 8}" y="{py + 8}" width="{pw - 16}" height="{ph - 16}" rx="6" fill="none" stroke="{LINE}"/>')
    parts.append(f'<text x="{px + 34}" y="{py + 44}" font-family="{MONO}" font-size="16" fill="{MUTED}">&gt; hello_world();</text>')
    parts.append(f'<rect x="{px + 196}" y="{py + 31}" width="9" height="16" fill="{AMBER}">'
                 f'<animate attributeName="opacity" values="1;1;0;0" dur="1.1s" repeatCount="indefinite"/></rect>')
    parts.append(f'<text x="{W / 2}" y="{py + 112}" text-anchor="middle" font-family="{MONO}" font-size="54" '
                 f'font-weight="700" letter-spacing="6" fill="{IVORY}">J AMITH <tspan fill="{AMBER}">SAI</tspan></text>')
    parts.append(f'<text x="{W / 2}" y="{py + 146}" text-anchor="middle" font-family="{MONO}" font-size="14" '
                 f'letter-spacing="3" fill="{MUTED}">ASPIRING TECH PROFESSIONAL  ·  AI  ·  SOFTWARE  ·  INNOVATION</text>')
    labels = ["AI / ML", "Software Dev", "Full Stack", "Hackathons"]
    widths = [int(len(t) * 13 * 0.62) + 24 for t in labels]
    gap = 12
    x = W / 2 - (sum(widths) + gap * (len(widths) - 1)) / 2
    for t in labels:
        w, svg = chip(int(x), py + 168, t)
        parts.append(svg)
        x += w + gap
    return svg_doc(W, H, parts, "J Amith Sai — aspiring tech professional")


def footer():
    W, H = 1200, 120
    rnd = random.Random(21)
    parts = sky(W, H, rnd, 0, 60, 30)
    parts += skyline(W, H, rnd, [(B1, 6, 15, 0.12), (B2, 3, 10, 0.25), (B3, 1, 5, 0.3)])
    return svg_doc(W, H, parts, "Pixel city skyline")


ICONS = {
    "shield": [
        "..XXXXXXX..",
        ".XXXXXXXXX.",
        "XXXXXXXXXXX",
        "XXXXXXXXOXX",
        "XXXXXXXOXXX",
        "XXOXXXOXXXX",
        "XXXOXOXXXXX",
        ".XXXOXXXXX.",
        "..XXXXXXX..",
        "...XXXXX...",
        ".....X.....",
    ],
    "storm": [
        "....XXX....",
        "..XXXXXXX..",
        ".XXXXXXXXXX",
        "XXXXXXXXXXX",
        "XXXXXXXXXXX",
        ".XXXXXXXXX.",
        ".....OO....",
        "....OO.....",
        "...OOOOO...",
        ".....OO....",
        "....OO.....",
    ],
    "boxes": [
        "...XXXXX...",
        "...XOXOX...",
        "...XXXXX...",
        "...........",
        "XXXXX.XXXXX",
        "XOXOX.XOXOX",
        "XXXXX.XXXXX",
        "...........",
        "XXXXXXXXXXX",
        "X.........X",
        "XXXXXXXXXXX",
    ],
    "kanban": [
        "XXXXXXXXXXX",
        "X...X...X.X",
        "XXXXXXXXXXX",
        "XOO.X.O.XOX",
        "X...X...X.X",
        "XOO.XOO.X.X",
        "X...X...X.X",
        "X.O.X...X.X",
        "X...X...X.X",
        "X...X...X.X",
        "XXXXXXXXXXX",
    ],
    "trophy": [
        "XXXXXXXXXXX",
        "X.XXXXXXX.X",
        "X.XXXOXXX.X",
        ".XXXXXXXXX.",
        "..XXXXXXX..",
        "...XXXXX...",
        "....XXX....",
        "....XOX....",
        "...XXXXX...",
        "..XXXXXXX..",
        "..OOOOOOO..",
    ],
    "medal": [
        "XX.......XX",
        ".XX.....XX.",
        "..XX...XX..",
        "...XX.XX...",
        "....OOO....",
        "...OOOOO...",
        "..OXXXXXO..",
        "..OOOOXOO..",
        "..OOOXOOO..",
        "...OOXOO...",
        "....OOO....",
    ],
    "megaphone": [
        ".........XX",
        ".......XXXX",
        ".....XXXXXX",
        "XXXXXXXXXXX",
        "XOOXXXXXXXX",
        "XOOXXXXXXXX",
        "XXXXXXXXXXX",
        "..XX.XXXXXX",
        "..XX...XXXX",
        "..XX.....XX",
        "..XX.......",
    ],
}


def icon(name, cx, cy, p=7):
    grid = ICONS[name]
    n = len(grid)
    x0 = cx - n * p // 2
    y0 = cy - n * p // 2
    out = []
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "X":
                out.append(f'<rect x="{x0 + c * p}" y="{y0 + r * p}" width="{p}" height="{p}" fill="{IVORY}" fill-opacity="0.85"/>')
            elif ch == "O":
                out.append(f'<rect x="{x0 + c * p}" y="{y0 + r * p}" width="{p}" height="{p}" fill="{AMBER}"/>')
    return out


def card(num, name, kicker, desc, tags, icon_name, seed):
    W, H = 460, 310
    rnd = random.Random(seed)
    parts = [f'<clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath>', '<g clip-path="url(#c)">']
    parts.append(f'<rect width="{W}" height="{H}" fill="{BG2}"/>')
    art = sky(W, 160, rnd, 0, 90, 22)
    art += skyline(W, 160, rnd, [(B1, 4, 12, 0.10), (B2, 2, 7, 0.2)])
    parts.append('<g>' + "".join(art) + '</g>')
    parts += moon(410, 40, 18, p=4)
    parts.append(f'<rect x="{W / 2 - 52}" y="28" width="104" height="104" rx="12" fill="{BG}" stroke="{LINE}"/>')
    parts += icon(icon_name, W // 2, 80)
    _, c = chip(16, 14, f"PROJECT / {num:02d}", size=10, pad=8, stroke=LINE, fill=BG, color=MUTED)
    parts.append(c)
    parts.append(f'<line x1="0" y1="160" x2="{W}" y2="160" stroke="{LINE}"/>')
    parts.append(f'<text x="22" y="194" font-family="{MONO}" font-size="20" font-weight="700" fill="{IVORY}">{esc(name)}</text>')
    parts.append(f'<text x="22" y="214" font-family="{MONO}" font-size="10.5" letter-spacing="1.5" fill="{AMBER}">{esc(kicker)}</text>')
    for i, line in enumerate(desc):
        parts.append(f'<text x="22" y="{240 + i * 18}" font-family="{MONO}" font-size="12.5" fill="{MUTED}">{esc(line)}</text>')
    x = 22
    for t in tags:
        w, c = chip(x, 270, t, size=10, pad=8, stroke=LINE, fill=BG2, color=IVORY)
        parts.append(c)
        x += w + 8
    parts.append(f'<text x="{W - 22}" y="287" text-anchor="end" font-family="{MONO}" font-size="12" fill="{AMBER}">view repo ↗</text>')
    parts.append('</g>')
    parts.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{LINE}"/>')
    return svg_doc(W, H, parts, f"{name} project card")


def post_card(num, result, event, kicker, desc, tags, icon_name, seed):
    """LinkedIn hackathon post card: result headline up top, event details below."""
    W, H = 460, 310
    rnd = random.Random(seed)
    parts = [f'<clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath>', '<g clip-path="url(#c)">']
    parts.append(f'<rect width="{W}" height="{H}" fill="{BG2}"/>')
    art = sky(W, 150, rnd, 0, 80, 20)
    art += skyline(W, 150, rnd, [(B1, 3, 10, 0.10), (B2, 2, 6, 0.2)])
    parts.append('<g>' + "".join(art) + '</g>')
    # icon tile on the left, result headline beside it
    parts.append(f'<rect x="22" y="50" width="92" height="88" rx="12" fill="{BG}" stroke="{LINE}"/>')
    parts += icon(icon_name, 68, 94, p=6)
    parts.append(f'<text x="134" y="88" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{MUTED}">RESULT</text>')
    size = 26 if len(result) <= 14 else 21
    parts.append(f'<text x="134" y="120" font-family="{MONO}" font-size="{size}" font-weight="700" fill="{AMBER}">{esc(result)}</text>')
    _, c = chip(16, 14, f"LINKEDIN POST / {num:02d}", size=10, pad=8, stroke=LINE, fill=BG, color=MUTED)
    parts.append(c)
    parts.append(f'<rect x="{W - 44}" y="14" width="28" height="24" rx="4" fill="{AMBER}"/>'
                 f'<text x="{W - 30}" y="31" text-anchor="middle" font-family="{MONO}" font-size="14" '
                 f'font-weight="700" fill="{BG}">in</text>')
    parts.append(f'<line x1="0" y1="150" x2="{W}" y2="150" stroke="{LINE}"/>')
    parts.append(f'<text x="22" y="184" font-family="{MONO}" font-size="17" font-weight="700" fill="{IVORY}">{esc(event)}</text>')
    parts.append(f'<text x="22" y="204" font-family="{MONO}" font-size="10.5" letter-spacing="1.5" fill="{AMBER}">{esc(kicker)}</text>')
    for i, line in enumerate(desc):
        parts.append(f'<text x="22" y="{230 + i * 18}" font-family="{MONO}" font-size="12.5" fill="{MUTED}">{esc(line)}</text>')
    x = 22
    for t in tags:
        w, c = chip(x, 270, t, size=10, pad=8, stroke=LINE, fill=BG2, color=IVORY)
        parts.append(c)
        x += w + 8
    parts.append(f'<text x="{W - 22}" y="287" text-anchor="end" font-family="{MONO}" font-size="12" fill="{AMBER}">read post ↗</text>')
    parts.append('</g>')
    parts.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{LINE}"/>')
    return svg_doc(W, H, parts, f"{event}: {result}")


POSTS = [
    ("microsoft-codeathon", "1ST RUNNER-UP", "Microsoft India Codeathon", "FORGE ALUMNUS × MICROSOFT · TEAM RAVEN",
     ["2nd in the prelims, then 1st runners-up", "in the finale at Microsoft Hyderabad."],
     ["TEAM RAVEN", "PROTOTYPE", "PITCH"], "trophy"),
    ("acentra-hackathon", "TOP 10 · 7TH", "Acentra Health Hackathon", "FORGE × ACENTRA · FINALE @ SRM CHENNAI",
     ["Cleared 2 rounds with INVENTRA, then built", "ClaimShield Nexus for the grand finale."],
     ["INVENTRA", "CLAIMSHIELD", "AI"], "medal"),
    ("sih-2026", "QUALIFIED", "Smart India Hackathon 2026", "INTERNAL ROUND CLEARED · TEAM RAVEN",
     ["RakshaCast: disaster monitoring with a", "live multi-layer hazard map."],
     ["RAKSHACAST", "GEOSPATIAL", "AI"], "storm"),
]


def svg_doc(w, h, parts, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{esc(title)}"><title>{esc(title)}</title>'
            + "".join(parts) + "</svg>\n")


CARDS = [
    ("claimshield-nexus", "ClaimShield Nexus", "HACKATHON · HEALTHCARE INTEGRITY",
     ["Fraud, waste & abuse intelligence platform.", "Acentra Health Hiring Hackathon build."],
     ["PYTHON", "FASTAPI", "REACT"], "shield"),
    ("rakshacast", "RakshaCast", "AI · SEVERE WEATHER NOWCASTING",
     ["Hyper-local severe weather early warning", "and nowcasting system."],
     ["KOTLIN", "AI / ML", "NOWCASTING"], "storm"),
    ("inventra", "Inventra", "MULTI-TENANT SAAS · INVENTORY",
     ["Multi-tenant inventory platform with JWT", "auth and tenant-isolated storage."],
     ["ASP.NET CORE", "REACT", "AWS S3"], "boxes"),
    ("taskflow-ai", "TaskFlow AI", "PRODUCTIVITY · AI TASK BREAKDOWN",
     ["Team Kanban board with AI-assisted", "task breakdown into subtasks."],
     ["REACT", "TYPESCRIPT", "FASTAPI"], "kanban"),
]

if __name__ == "__main__":
    (OUT / "banner.svg").write_text(banner(), encoding="utf-8")
    (OUT / "footer.svg").write_text(footer(), encoding="utf-8")
    for i, (slug, name, kicker, desc, tags, ic) in enumerate(CARDS, 1):
        (OUT / f"card-{slug}.svg").write_text(card(i, name, kicker, desc, tags, ic, i * 13), encoding="utf-8")
    for i, (slug, result, event, kicker, desc, tags, ic) in enumerate(POSTS, 1):
        (OUT / f"post-{slug}.svg").write_text(post_card(i, result, event, kicker, desc, tags, ic, 100 + i * 7), encoding="utf-8")
    print("wrote", sorted(p.name for p in OUT.iterdir()))
