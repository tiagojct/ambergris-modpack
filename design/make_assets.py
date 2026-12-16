#!/usr/bin/env python3
"""Build the Ambergris icon and Modrinth banner from authored pixel art and type.

Run: uv run --with pillow python3 design/make_assets.py
Outputs: pack-icon.png (512x512), pack-banner.png (1280x720).
Fonts: Bricolage Grotesque (SIL OFL 1.1, see fonts/OFL.txt).
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "design" / "fonts" / "BricolageGrotesque.ttf"

# Night-shift palette: deep petrol teal, amber lamp light, small cream sparks.
NIGHT0 = (7, 19, 26)
NIGHT1 = (10, 27, 36)
NIGHT2 = (13, 36, 46)
SEA0 = (9, 29, 38)
SEA1 = (15, 45, 56)
SEA2 = (24, 68, 82)
FOAM = (206, 228, 220)
AMBER = (243, 166, 57)
AMBER_LT = (255, 211, 125)
AMBER_DK = (191, 108, 32)
CREAM = (248, 232, 196)
MINT = (151, 190, 182)
STAR = (246, 211, 143)


def font(size, weight=700, opsz=96, width=100):
    f = ImageFont.truetype(str(FONT), size)
    f.set_variation_by_axes([opsz, weight, width])
    return f


def draw_poly(px, g, points, color):
    layer = Image.new("L", (g, g), 0)
    ImageDraw.Draw(layer).polygon(points, fill=255)
    lp = layer.load()
    for y in range(g):
        for x in range(g):
            if lp[x, y]:
                if len(px[x, y]) == 4:
                    px[x, y] = color + (255,)
                else:
                    px[x, y] = color


def draw_rect(px, g, x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(g - 1, y1) + 1):
        for x in range(max(0, x0), min(g - 1, x1) + 1):
            if len(px[x, y]) == 4:
                px[x, y] = color + (255,)
            else:
                px[x, y] = color


def whale_layer():
    """64x64 RGBA layer: an amber sperm whale with a spout of star spray."""
    g = 64
    layer = Image.new("RGBA", (g, g), (0, 0, 0, 0))
    px = layer.load()

    body = [(10, 22), (15, 19), (21, 17), (29, 17), (36, 18), (42, 20),
            (47, 23), (50, 26), (50, 30), (46, 33), (40, 35), (32, 36),
            (23, 37), (17, 36), (13, 34), (10, 32), (9, 28), (9, 25)]
    tail = [(48, 26), (53, 26), (56, 21), (59, 16), (61, 15), (60, 22),
            (58, 28), (60, 34), (61, 37), (58, 36), (54, 33), (50, 32), (46, 31)]
    belly = [(13, 33), (18, 34), (24, 35), (32, 34), (40, 33), (46, 31),
             (49, 31), (47, 33), (40, 35), (32, 36), (23, 37), (17, 36), (13, 34)]
    top_hi = [(10, 22), (15, 19), (21, 17), (29, 17), (36, 18), (42, 20),
              (45, 22), (40, 22), (33, 20), (26, 19), (20, 20), (15, 22), (11, 25)]
    tail_hi = [(56, 21), (59, 16), (61, 15), (60, 22), (58, 28), (57, 26)]

    draw_poly(px, g, body, AMBER)
    draw_poly(px, g, tail, AMBER)
    draw_poly(px, g, belly, AMBER_LT)
    draw_poly(px, g, top_hi, AMBER_LT)
    draw_poly(px, g, tail_hi, AMBER_LT)

    # Tail shadow along the lower fluke
    for x, y in [(59, 33), (60, 35), (61, 36), (58, 35), (57, 34), (60, 34)]:
        px[x, y] = AMBER_DK + (255,)

    # Eye and a small mouth
    draw_rect(px, g, 18, 23, 19, 24, NIGHT0)
    px[18, 23] = CREAM + (255,)
    for x in range(11, 16):
        px[x, 31] = AMBER_DK + (255,)

    # Spout: a small constellation of cream and amber sparks
    for x, y, c in [(24, 15, CREAM), (23, 13, AMBER_LT), (25, 11, CREAM),
                    (21, 11, STAR), (27, 8, CREAM), (22, 8, AMBER),
                    (29, 13, AMBER_LT), (27, 15, CREAM), (20, 15, AMBER_LT)]:
        px[x, y] = c + (255,)
    return layer


WHALE = whale_layer()


def make_icon():
    g = 64
    img = Image.new("RGB", (g, g), NIGHT1)
    px = img.load()

    draw_rect(px, g, 0, 0, 63, 4, NIGHT0)
    draw_rect(px, g, 0, 5, 63, 16, NIGHT1)
    draw_rect(px, g, 0, 17, 63, 45, NIGHT2)

    for x, y, c in [(6, 8, STAR), (12, 4, MINT), (19, 11, STAR), (5, 20, MINT),
                    (16, 18, CREAM), (26, 7, STAR), (33, 12, MINT), (8, 33, STAR),
                    (3, 40, MINT), (57, 42, MINT), (61, 8, MINT), (42, 4, STAR),
                    (38, 15, MINT)]:
        px[x, y] = c

    # Crescent moon
    for y in range(g):
        for x in range(g):
            if (x - 53.2) ** 2 + (y - 9.3) ** 2 <= 4.6 ** 2 and \
               (x - 55.3) ** 2 + (y - 7.8) ** 2 > 4.1 ** 2:
                px[x, y] = AMBER

    draw_rect(px, g, 0, 46, 63, 63, SEA0)
    for y, x0, x1, c in [(48, 2, 10, SEA1), (48, 26, 36, SEA1), (48, 48, 61, SEA1),
                         (51, 14, 22, SEA1), (51, 38, 46, SEA1), (51, 54, 60, SEA1),
                         (54, 4, 12, SEA1), (54, 24, 34, SEA1), (54, 46, 56, SEA1),
                         (57, 18, 28, SEA1), (57, 38, 44, SEA1), (57, 53, 62, SEA1),
                         (60, 6, 16, SEA1), (60, 30, 40, SEA1), (60, 50, 58, SEA1)]:
        draw_rect(px, g, x0, y, x1, y, c)
    for x, y, c in [(22, 49, AMBER_DK), (27, 51, AMBER_DK), (24, 53, AMBER_DK),
                    (31, 49, AMBER_DK), (29, 55, AMBER_DK), (35, 51, AMBER_DK),
                    (20, 55, AMBER_DK), (33, 54, AMBER_DK), (26, 58, AMBER_DK)]:
        px[x, y] = c

    img.paste(WHALE, (0, 0), WHALE)
    return img.resize((512, 512), Image.Resampling.NEAREST)


def tracked_text(draw, x, y, text, fnt, fill, tracking=0):
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill, anchor="lt")
        x += draw.textlength(ch, font=fnt) + tracking


def draw_text_block(img):
    draw = ImageDraw.Draw(img)
    x = 72
    eyebrow_font = font(21, weight=600, opsz=24, width=90)
    tracked_text(draw, x, 130, "A SMALL TECH PACK FOR THE AFTER-BEDTIME HOUR",
                 eyebrow_font, AMBER, tracking=2.2)

    title_font = font(142, weight=800, opsz=96, width=92)
    draw.text((x - 4, 168), "Ambergris", font=title_font, fill=CREAM, anchor="lt")

    tag_font = font(34, weight=500, opsz=36, width=96)
    draw.text((x, 344), "The kids are asleep.", font=tag_font, fill=AMBER, anchor="lt")
    draw.text((x, 386), "The machines are awake.", font=tag_font, fill=AMBER, anchor="lt")

    meta_font = font(21, weight=500, opsz=24, width=92)
    meta = "74 MODS   /   MINECRAFT 1.21.1   /   NEOFORGE   /   8 GB"
    tracked_text(draw, x, 462, meta, meta_font, MINT, tracking=1.4)


def make_banner():
    gw, gh = 160, 90
    grid = Image.new("RGB", (gw, gh), NIGHT1)
    px = grid.load()

    draw_rect(px, gw, 0, 0, gw - 1, 5, NIGHT0)
    draw_rect(px, gw, 0, 6, gw - 1, 17, NIGHT1)
    draw_rect(px, gw, 0, 18, gw - 1, 61, NIGHT2)

    # Stars, kept quiet on the text side
    stars = [(8, 9, STAR), (18, 5, MINT), (27, 12, STAR), (36, 7, CREAM), (45, 14, MINT),
             (54, 5, STAR), (63, 11, MINT), (72, 8, STAR), (79, 18, MINT),
             (97, 6, MINT), (104, 11, STAR), (112, 5, MINT), (119, 13, CREAM),
             (126, 7, MINT), (150, 22, MINT), (155, 34, STAR), (93, 22, STAR),
             (91, 37, MINT), (152, 45, MINT), (86, 16, MINT), (68, 30, MINT),
             (77, 41, STAR), (58, 23, MINT), (48, 29, MINT), (38, 19, STAR),
             (28, 25, MINT), (18, 37, STAR), (9, 27, MINT)]

    for x, y, c in stars:
        px[x, y] = c

    # Crescent moon
    for y in range(0, 45):
        for x in range(110, 156):
            if (x - 139.5) ** 2 + (y - 14.0) ** 2 <= 6.4 ** 2 and \
               (x - 142.5) ** 2 + (y - 12.0) ** 2 > 5.8 ** 2:
                px[x, y] = AMBER

    # Horizon and sea
    draw_rect(px, gw, 0, 62, gw - 1, gh - 1, SEA0)
    waves = [(64, 6, 18, SEA1), (64, 42, 56, SEA1), (64, 76, 94, SEA1), (64, 118, 134, SEA1),
             (68, 20, 30, SEA1), (68, 62, 78, SEA1), (68, 102, 116, SEA1), (68, 142, 156, SEA1),
             (72, 2, 12, SEA1), (72, 38, 50, SEA1), (72, 88, 98, SEA1), (72, 124, 140, SEA1),
             (77, 16, 28, SEA1), (77, 58, 70, SEA1), (77, 106, 122, SEA1), (77, 146, 158, SEA1),
             (82, 4, 18, SEA1), (82, 40, 54, SEA1), (82, 86, 102, SEA1), (82, 130, 144, SEA1),
             (86, 24, 34, SEA1), (86, 66, 80, SEA1), (86, 112, 128, SEA1), (86, 148, 158, SEA1)]
    for y, x0, x1, c in waves:
        draw_rect(px, gw, x0, y, x1, y, c)
    for y, x0, x1 in [(70, 100, 106), (75, 112, 120), (80, 94, 102), (67, 130, 138)]:
        draw_rect(px, gw, x0, y, x1, y, SEA2)

    # Whale, placed right of centre
    grid.paste(WHALE, (86, 15), WHALE)

    # Tiny lit workshop on the horizon: the machines are awake
    workshop = []
    for yy, x0, x1 in [(59, 88, 98), (58, 88, 98), (57, 89, 97),
                       (56, 89, 97), (55, 90, 96), (54, 91, 95),
                       (53, 94, 95)]:
        workshop += [(xx, yy) for xx in range(x0, x1 + 1)]
    for xx, yy in workshop:
        px[xx, yy] = NIGHT0
    for x, y, c in [(91, 56, AMBER), (91, 57, AMBER), (93, 57, AMBER),
                    (95, 56, AMBER), (94, 51, SEA2), (95, 49, MINT),
                    (94, 47, SEA2), (96, 59, NIGHT0)]:
        px[x, y] = c
    for x, y in [(91, 65), (92, 67), (91, 69), (93, 63)]:
        px[x, y] = AMBER_DK

    # Amber glints under the whale
    for x, y in [(100, 66), (104, 69), (98, 71), (108, 65), (112, 68), (106, 72),
                 (118, 66), (122, 69), (115, 72), (128, 66), (132, 68), (126, 71),
                 (96, 75), (110, 75), (124, 75), (136, 72)]:
        px[x, y] = AMBER_DK

    img = grid.resize((1280, 720), Image.Resampling.NEAREST)
    draw_text_block(img)
    return img


if __name__ == "__main__":
    icon = make_icon()
    icon.save(ROOT / "pack-icon.png")
    banner = make_banner()
    banner.save(ROOT / "pack-banner.png")
    print("wrote", ROOT / "pack-icon.png", ROOT / "pack-banner.png")
