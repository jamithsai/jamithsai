"""Pixel-art avatar matching the README banner. Writes assets/avatar.svg."""
import random
from make_assets import (OUT, BG, LINE, AMBER, IVORY, MUTED, sky, moon, skyline, svg_doc, B1, B2, B3)

GLYPHS = {
    "J": ["..XXX", "...X.", "...X.", "...X.", "X..X.", "X..X.", ".XX.."],
    "A": [".XXX.", "X...X", "X...X", "XXXXX", "X...X", "X...X", "X...X"],
    "S": [".XXXX", "X....", "X....", ".XXX.", "....X", "....X", "XXXX."],
}


def word(text, colors, x, y, u):
    out = []
    for i, ch in enumerate(text):
        gx = x + i * 6 * u
        for r, row in enumerate(GLYPHS[ch]):
            for c, v in enumerate(row):
                if v == "X":
                    # one-pixel drop shadow for a chunky retro look
                    out.append(f'<rect x="{gx + c * u + u // 3}" y="{y + r * u + u // 3}" width="{u}" height="{u}" fill="#05080F"/>')
        for r, row in enumerate(GLYPHS[ch]):
            for c, v in enumerate(row):
                if v == "X":
                    out.append(f'<rect x="{gx + c * u}" y="{y + r * u}" width="{u}" height="{u}" fill="{colors[i]}"/>')
    return out


def avatar():
    W = H = 512
    rnd = random.Random(5)
    parts = sky(W, H, rnd, 40, 300, 70)
    parts += moon(352, 112, 30)
    parts += skyline(W, H, rnd, [(B1, 18, 32, 0.10), (B2, 10, 22, 0.22), (B3, 3, 9, 0.32)])
    # terminal window
    px, py, pw, ph = 96, 168, 320, 196
    parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{BG}" fill-opacity="0.95" stroke="{AMBER}" stroke-width="4"/>')
    parts.append(f'<rect x="{px + 10}" y="{py + 10}" width="{pw - 20}" height="{ph - 20}" rx="7" fill="none" stroke="{LINE}" stroke-width="2"/>')
    for i, c in enumerate([MUTED, MUTED, AMBER]):
        parts.append(f'<rect x="{px + 24 + i * 16}" y="{py + 22}" width="8" height="8" fill="{c}"/>')
    u = 12
    text_w = (3 * 6 - 1) * u
    parts += word("JAS", [IVORY, IVORY, AMBER], W // 2 - text_w // 2, py + 52, u)
    # prompt + cursor under the monogram
    line_y = py + 52 + 7 * u + 22
    parts.append(f'<rect x="{W // 2 - text_w // 2}" y="{line_y}" width="{text_w - 2 * u - 8}" height="6" fill="{LINE}"/>')
    parts.append(f'<rect x="{W // 2 + text_w // 2 - 2 * u}" y="{line_y - 10}" width="{2 * u}" height="16" fill="{AMBER}"/>')
    return svg_doc(W, H, parts, "J Amith Sai pixel avatar")


if __name__ == "__main__":
    (OUT / "avatar.svg").write_text(avatar(), encoding="utf-8")
    print("wrote avatar.svg")
