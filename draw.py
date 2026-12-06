# draw.py — renders the front page "THE WORLD TODAY — SUNDAY 6 DECEMBER 2026"
# as a 1024x1024 PNG. Pure PIL + DejaVu fonts, no network, no clock, no
# randomness: two runs write byte-identical files.
#
# Layout (1024 x 1024):
#   masthead ......... y   0 - 112   "THE WORLD TODAY" + dateline
#   lead story ....... y 118 - 296   Fort Hood execution + drawn scene
#   12 drawn panels .. y 304 - 724   3 rows x 4 cols, one story each
#   story list ....... y 732 - 956   16 more dated stories, 2 columns
#   numbers + footer . y 960 - 1024  the day in numbers, sources
#
# Stories: 1 lead + 12 panels + 16 list = 29 stories, all events that
# happened or were first reported on 6 December 2026 in some time zone
# (reported in the Dec 5 evening / Dec 6 early UTC news cycle).

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
GREY = (90, 90, 90)
RULE = (17, 17, 17)
PANEL_BG = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = fnt.size + 4
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def sky(d, box, top, bottom):
    """Vertical gradient sky inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    n = max(1, y1 - y0)
    for i in range(n):
        t = i / n
        r = int(top[0] + (bottom[0] - top[0]) * t)
        g = int(top[1] + (bottom[1] - top[1]) * t)
        b = int(top[2] + (bottom[2] - top[2]) * t)
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=(r, g, b))


def sun(d, cx, cy, r, color=(255, 214, 90)):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


# ---------------------------------------------------------------- scenes
# Every scene draws inside its own box (x0, y0, x1, y1) with flat shapes.

def scene_lead(d, box):
    """Fort Hood at dawn: flag, guard tower, fence."""
    x0, y0, x1, y1 = box
    sky(d, box, (252, 183, 110), (247, 242, 231))
    sun(d, x1 - 52, y0 + 40, 26, (255, 190, 60))
    # ground
    d.rectangle([x0, y1 - 34, x1, y1], fill=(120, 96, 66))
    # guard tower
    tx = x0 + 42
    d.rectangle([tx, y0 + 52, tx + 46, y1 - 34], fill=(60, 52, 44))
    d.rectangle([tx - 8, y0 + 34, tx + 54, y0 + 54], fill=(48, 42, 36))
    d.rectangle([tx - 2, y0 + 40, tx + 48, y0 + 48], fill=(255, 214, 120))
    d.polygon([(tx - 12, y0 + 34), (tx + 58, y0 + 34), (tx + 23, y0 + 16)], fill=(40, 34, 30))
    # flag pole + US flag (stripes + canton, simplified)
    fx = x1 - 118
    d.rectangle([fx, y0 + 18, fx + 4, y1 - 34], fill=(70, 70, 70))
    for i in range(7):
        d.rectangle([fx + 4, y0 + 20 + i * 6, fx + 74, y0 + 25 + i * 6],
                    fill=(178, 34, 52) if i % 2 == 0 else (255, 255, 255))
    d.rectangle([fx + 4, y0 + 20, fx + 32, y0 + 38], fill=(30, 58, 95))
    for sx in (fx + 9, fx + 17, fx + 25):
        for sy in (y0 + 23, y0 + 30):
            d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # fence
    for px in range(x0 + 8, x1 - 8, 16):
        d.line([(px, y1 - 52), (px, y1 - 34)], fill=(60, 52, 44), width=2)
    d.line([(x0, y1 - 48), (x1, y1 - 48)], fill=(60, 52, 44), width=2)


def scene_mine(d, box):
    x0, y0, x1, y1 = box
    sky(d, box, (255, 226, 160), (240, 200, 130))
    sun(d, x1 - 34, y0 + 22, 15, (255, 200, 80))
    d.polygon([(x0, y1), (x0 + 70, y0 + 26), (x0 + 150, y1)], fill=(176, 124, 70))
    d.polygon([(x0 + 110, y1), (x0 + 190, y0 + 14), (x1, y1)], fill=(146, 98, 54))
    # mine headframe
    hx = x0 + 150
    d.line([(hx, y0 + 30), (hx, y1)], fill=(50, 44, 38), width=5)
    d.line([(hx - 26, y1), (hx, y0 + 30)], fill=(50, 44, 38), width=4)
    d.line([(hx + 26, y1), (hx, y0 + 30)], fill=(50, 44, 38), width=4)
    d.rectangle([hx - 10, y0 + 22, hx + 10, y0 + 34], fill=(50, 44, 38))
    d.rectangle([x0, y1 - 12, x1, y1], fill=(120, 92, 58))


def scene_tunnel(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(58, 58, 62))
    # tunnel mouth
    d.pieslice([x0 + 52, y0 + 6, x1 - 52, y1 + 30], 180, 360, fill=(12, 12, 14))
    d.rectangle([x0 + 52, y0 + 34, x1 - 52, y1], fill=(12, 12, 14))
    # flames
    cx = (x0 + x1) // 2
    for (dx, fh, col) in ((-28, 34, (255, 120, 20)), (0, 46, (255, 170, 30)), (28, 30, (255, 110, 10))):
        d.polygon([(cx + dx - 12, y1), (cx + dx, y1 - fh), (cx + dx + 12, y1)], fill=col)
    d.polygon([(cx - 6, y1), (cx, y1 - 26), (cx + 6, y1)], fill=(255, 230, 120))
    # smoke
    for (sx, sy, r) in ((x0 + 70, y0 + 12, 9), (x0 + 96, y0 + 6, 7), (x1 - 74, y0 + 10, 8)):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(150, 150, 150))
    d.rectangle([x0, y1 - 8, x1, y1], fill=(90, 90, 94))


def scene_redsea(d, box):
    x0, y0, x1, y1 = box
    sky(d, box, (250, 180, 120), (250, 220, 240))
    sun(d, x1 - 36, y0 + 20, 14, (255, 200, 80))
    d.rectangle([x0, y1 - 30, x1, y1], fill=(24, 90, 140))
    # ship
    sx = x0 + 30
    d.polygon([(sx, y1 - 30), (sx + 110, y1 - 30), (sx + 96, y1 - 14), (sx + 14, y1 - 14)], fill=(40, 40, 46))
    d.rectangle([sx + 34, y1 - 44, sx + 66, y1 - 30], fill=(60, 60, 66))
    d.line([(sx + 50, y1 - 58), (sx + 50, y1 - 44)], fill=(60, 60, 66), width=3)
    # missile + burst
    mx, my = x1 - 62, y0 + 44
    d.line([(x0 + 130, y0 + 12), (mx, my)], fill=(255, 255, 255), width=3)
    d.polygon([(mx - 8, my - 4), (mx + 10, my), (mx - 8, my + 4)], fill=(60, 60, 66))
    for (dx, dy, r, col) in ((0, 0, 12, (255, 160, 30)), (-10, 6, 8, (255, 110, 10)), (10, 6, 7, (255, 200, 90))):
        d.ellipse([mx + dx - r, my + dy - r, mx + dx + r, my + dy + r], fill=col)


def scene_hormuz(d, box):
    x0, y0, x1, y1 = box
    sky(d, box, (180, 210, 235), (235, 240, 245))
    d.rectangle([x0, y1 - 26, x1, y1], fill=(28, 100, 150))
    # jet
    jx, jy = x0 + 60, y0 + 26
    d.polygon([(jx, jy), (jx + 64, jy + 8), (jx, jy + 14)], fill=(70, 76, 84))
    d.polygon([(jx + 30, jy + 2), (jx + 44, jy - 12), (jx + 50, jy + 4)], fill=(70, 76, 84))
    # parachute + pilot
    px, py = x1 - 58, y0 + 18
    d.pieslice([px - 22, py - 6, px + 22, py + 22], 180, 360, fill=(220, 60, 40))
    d.line([(px - 20, py + 8), (px, py + 26)], fill=(90, 60, 40), width=2)
    d.line([(px + 20, py + 8), (px, py + 26)], fill=(90, 60, 40), width=2)
    d.ellipse([px - 4, py + 26, px + 4, py + 34], fill=(40, 40, 44))
    # drone boat
    bx = x0 + 120
    d.rectangle([bx, y1 - 22, bx + 56, y1 - 12], fill=(200, 200, 200))
    d.rectangle([bx + 22, y1 - 32, bx + 34, y1 - 22], fill=(150, 150, 150))


def scene_london(d, box):
    x0, y0, x1, y1 = box
    sky(d, box, (200, 214, 228), (235, 238, 240))
    d.rectangle([x0, y1 - 16, x1, y1], fill=(90, 130, 170))
    # Big Ben
    bx = x0 + 34
    d.rectangle([bx, y0 + 14, bx + 26, y1 - 16], fill=(120, 96, 60))
    d.polygon([(bx - 2, y0 + 14), (bx + 28, y0 + 14), (bx + 13, y0 + 2)], fill=(70, 58, 40))
    d.ellipse([bx + 5, y0 + 22, bx + 21, y0 + 38], fill=(245, 240, 220))
    d.line([(bx + 13, y0 + 22), (bx + 13, y0 + 30)], fill=(17, 17, 17), width=2)
    d.line([(bx + 13, y0 + 30), (bx + 18, y0 + 30)], fill=(17, 17, 17), width=2)
    # dome + blocks
    d.pieslice([x0 + 96, y0 + 30, x0 + 150, y0 + 66], 180, 360, fill=(90, 96, 104))
    d.rectangle([x0 + 96, y0 + 48, x0 + 150, y1 - 16], fill=(110, 116, 124))
    d.rectangle([x0 + 164, y0 + 40, x1 - 14, y1 - 16], fill=(140, 134, 120))
    for wx in range(x0 + 172, x1 - 20, 16):
        d.rectangle([wx, y0 + 48, wx + 7, y0 + 56], fill=(60, 60, 60))


def scene_gaza(d, box):
    x0, y0, x1, y1 = box
    sky(d, box, (150, 170, 190), (200, 205, 210))
    # rain
    for rx in range(x0 + 6, x1 - 4, 18):
        d.line([(rx, y0 + 4), (rx - 6, y0 + 22)], fill=(120, 140, 160), width=2)
    # tents
    for (tx, col) in ((x0 + 16, (214, 196, 160)), (x0 + 92, (196, 176, 140)), (x0 + 168, (214, 196, 160))):
        d.polygon([(tx, y1 - 14), (tx + 30, y0 + 34), (tx + 60, y1 - 14)], fill=col)
        d.line([(tx + 30, y0 + 34), (tx + 30, y1 - 14)], fill=(140, 120, 90), width=2)
    d.rectangle([x0, y1 - 14, x1, y1], fill=(120, 150, 180))
    d.ellipse([x0 + 30, y1 - 11, x0 + 90, y1 - 5], fill=(90, 130, 170))
    d.ellipse([x0 + 140, y1 - 11, x0 + 210, y1 - 5], fill=(90, 130, 170))


def scene_court(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(30, 58, 95))
    # columns
    for cx in (x0 + 22, x0 + 72, x0 + 122, x0 + 172):
        d.rectangle([cx, y0 + 18, cx + 18, y1 - 8], fill=(240, 236, 224))
    d.rectangle([x0 + 10, y0 + 10, x1 - 10, y0 + 18], fill=(240, 236, 224))
    d.rectangle([x0 + 10, y1 - 8, x1 - 10, y1], fill=(240, 236, 224))
    # gavel
    d.rectangle([x0 + 96, y1 - 26, x0 + 128, y1 - 16], fill=(150, 100, 50))
    d.line([(x0 + 112, y1 - 26), (x0 + 150, y1 - 44)], fill=(120, 80, 40), width=5)


def scene_whitehouse(d, box):
    x0, y0, x1, y1 = box
    sky(d, box, (190, 220, 240), (240, 244, 248))
    sun(d, x1 - 30, y0 + 18, 13, (255, 205, 90))
    d.rectangle([x0, y1 - 16, x1, y1], fill=(90, 150, 90))
    # main block + dome
    d.rectangle([x0 + 52, y0 + 34, x1 - 52, y1 - 16], fill=(250, 248, 242))
    d.pieslice([x0 + 102, y0 + 16, x0 + 142, y0 + 44], 180, 360, fill=(230, 228, 222))
    for cx in (x0 + 66, x0 + 92, x0 + 118, x0 + 144, x0 + 170):
        d.rectangle([cx, y0 + 44, cx + 10, y1 - 16], fill=(220, 218, 210))
    # flag
    fx = x0 + 122
    d.line([(fx, y0 + 2), (fx, y0 + 16)], fill=(70, 70, 70), width=2)
    d.rectangle([fx, y0 + 2, fx + 18, y0 + 10], fill=(178, 34, 52))


def scene_chip(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(24, 28, 36))
    # chip
    d.rectangle([x0 + 62, y0 + 8, x1 - 62, y1 - 8], fill=(50, 60, 74))
    d.rectangle([x0 + 82, y0 + 18, x1 - 82, y1 - 18], fill=(90, 110, 140))
    for px in range(x0 + 70, x1 - 66, 14):
        d.line([(px, y0 + 2), (px, y0 + 8)], fill=(220, 180, 80), width=3)
        d.line([(px, y1 - 8), (px, y1 - 2)], fill=(220, 180, 80), width=3)
    # red down arrow
    ax = x1 - 44
    d.polygon([(ax - 12, y0 + 14), (ax + 12, y0 + 14), (ax, y0 + 40)], fill=(220, 60, 50))
    d.rectangle([ax - 4, y0 + 6, ax + 4, y0 + 16], fill=(220, 60, 50))


def scene_bitcoin(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(250, 244, 230))
    # falling chart
    pts = [(x0 + 8, y0 + 18), (x0 + 60, y0 + 26), (x0 + 110, y0 + 22),
           (x0 + 160, y0 + 40), (x0 + 210, y0 + 52)]
    d.line(pts, fill=(200, 40, 40), width=3)
    for (px, py) in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(200, 40, 40))
    # coin
    cx, cy, r = x0 + 122, y0 + 42, 26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26))
    d.ellipse([cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4], outline=(255, 255, 255), width=2)
    bf = font(SANS_B, 34)
    d.text((cx - 11, cy - 20), "B", font=bf, fill=(255, 255, 255))


def scene_football(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(34, 139, 64))
    # pitch lines
    d.rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], outline=(255, 255, 255), width=2)
    d.line([(x0 + 122, y0 + 8), (x0 + 122, y1 - 8)], fill=(255, 255, 255), width=2)
    d.ellipse([x0 + 108, y0 + 22, x0 + 136, y0 + 50], outline=(255, 255, 255), width=2)
    # goal + ball
    d.rectangle([x0 + 16, y0 + 20, x0 + 46, y0 + 52], outline=(255, 255, 255), width=3)
    d.ellipse([x0 + 168, y0 + 40, x0 + 184, y0 + 56], fill=(255, 255, 255))
    d.ellipse([x0 + 173, y0 + 45, x0 + 179, y0 + 51], fill=(17, 17, 17))
    # scoreboard
    d.rectangle([x1 - 62, y0 + 8, x1 - 8, y0 + 30], fill=(17, 17, 17))
    sf = font(SANS_B, 16)
    d.text((x1 - 56, y0 + 10), "3-0", font=sf, fill=(255, 255, 255))


def scene_gambia(d, box):
    x0, y0, x1, y1 = box
    sky(d, box, (255, 230, 170), (250, 245, 230))
    sun(d, x1 - 32, y0 + 18, 13, (255, 200, 80))
    # flag stripes
    d.rectangle([x0, y1 - 30, x1, y1 - 22], fill=(12, 122, 74))
    d.rectangle([x0, y1 - 22, x1, y1 - 16], fill=(255, 255, 255))
    d.rectangle([x0, y1 - 16, x1, y1 - 8], fill=(220, 40, 40))
    # ballot box
    bx = x0 + 84
    d.rectangle([bx, y0 + 34, bx + 76, y1 - 30], fill=(40, 90, 160))
    d.rectangle([bx + 28, y0 + 28, bx + 48, y0 + 34], fill=(20, 60, 120))
    # hand + ballot
    d.rectangle([bx + 30, y0 + 8, bx + 46, y0 + 28], fill=(255, 255, 255))
    d.rectangle([bx + 30, y0 + 8, bx + 46, y0 + 28], outline=(17, 17, 17), width=2)
    d.line([(bx + 38, y0 + 8), (bx + 50, y0 + 2)], fill=(17, 17, 17), width=2)


PANELS = [
    ("PAKISTAN MINE SIEGE",
     "Militants storm the Reko Diq mine; 8 hostages killed, gunmen slain. (AP)",
     scene_mine),
    ("TUNNEL FIRE IN CHINA",
     "Blaze in an expressway tunnel kills 26 in eastern China. (Xinhua)",
     scene_tunnel),
    ("RED SEA ESCALATES",
     "Houthis hit a Saudi port; the coalition strikes back at Sanaa. (Reuters)",
     scene_redsea),
    ("JET DOWN NEAR HORMUZ",
     "US F-16 crashes by the strait; the pilot is rescued by drone boat. (CBS)",
     scene_hormuz),
    ("MI6: 600,000 DEAD",
     "Spy chief counts Russia's Ukraine toll; warns of AI risks. (BBC)",
     scene_london),
    ("GAZA FLOODS",
     "Rain swamps tent camps; a boy, 5, drowns as aid stalls. (BBC)",
     scene_gaza),
    ("BOLTON JAILED",
     "Ex-Trump adviser gets 6 months over classified papers. (BBC)",
     scene_court),
    ("WALTZ TO PODIUM",
     "Trump names UN envoy Mike Waltz press secretary. (AP)",
     scene_whitehouse),
    ("NVIDIA IN TROUBLE",
     "Chip giant delays its 10-Q; cites weak financial controls. (Reuters)",
     scene_chip),
    ("BITCOIN SLIDES",
     "Bitcoin under $41,000 - halved in a month on AI fears. (WSJ)",
     scene_bitcoin),
    ("CHELSEA 3-0 LIVERPOOL",
     "Caicedo shines as the Blues rout the Reds at the Bridge. (BBC)",
     scene_football),
    ("GAMBIA VOTES",
     "Barrow seeks a third term as Gambians go to the polls. (AP)",
     scene_gambia),
]

LIST_LEFT = [
    ("EU: Russian strikes on civilians may be war crimes", "Kallas"),
    ("Kyiv: drone hits New Year tree crowd, 5 hurt", "Zelensky"),
    ("Putin launches nuclear icebreaker Leningrad", "Kremlin"),
    ("China water-cannons Philippine vessel", "S. China Sea"),
    ("AI found flaws in internet encryption", "OpenAI/Anthropic"),
    ("Hezbollah's Qassem launches political drive", "Beirut"),
    ("France to halve Russian tourist visas by 2027", "Barrot"),
    ("Greece tax site knocked offline by cyber-attack", "Athens"),
]
LIST_RIGHT = [
    ("Tunisia boat sinks: 23 migrants dead, 4 children", "Tunis"),
    ("Gonzalez back in Venezuela after 27 months away", "Caracas"),
    ("Cuba condemns leaflet plane over Havana", "Havana"),
    ("WMO: super El Nino to run into 2027", "50M at risk"),
    ("Mangione lawyers seek 25-year maximum", "New York"),
    ("Ukraine joins OECD anti-bribery convention", "Kyiv"),
    ("Meloni: Italy migrant landings cut 70%", "Rome"),
    ("Delhi's toxic winter air chokes the capital", "Delhi"),
]


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    mast = font(SERIF_B, 62)
    d.text((24, 12), "THE WORLD TODAY", font=mast, fill=INK)
    date_f = font(SANS_B, 17)
    d.text((24, 84), "SUNDAY  6 DECEMBER 2026", font=date_f, fill=RED)
    tag_f = font(SANS, 15)
    tag = "ONE DAY  ·  EVERY REGION  ·  29 STORIES"
    d.text((W - 24 - d.textlength(tag, font=tag_f), 86), tag, font=tag_f, fill=INK)
    d.line([(24, 110), (W - 24, 110)], fill=RULE, width=3)
    d.line([(24, 114), (W - 24, 114)], fill=RULE, width=1)

    # ---- lead story
    kick = font(SANS_B, 14)
    d.text((24, 128), "LEAD  —  UNITED STATES", font=kick, fill=RED)
    head = font(SANS_B, 40)
    d.text((24, 148), "FIRING SQUAD", font=head, fill=INK)
    d.text((24, 190), "AT FORT HOOD", font=head, fill=INK)
    body = font(SANS, 16)
    lead_text = ("Nidal Hasan, the former Army major who killed 13 people "
                 "at Fort Hood in 2009, was executed by firing squad on "
                 "Saturday — 17 years after the attack, after last appeals "
                 "failed. (AP / BBC)")
    y = text_block(d, 24, 236, wrap(d, lead_text, body, 600), body, INK, leading=21)
    # lead scene, right
    scene_box = (648, 124, 1000, 290)
    d.rectangle([scene_box[0] - 2, scene_box[1] - 2, scene_box[2] + 2, scene_box[3] + 2],
                outline=RULE, width=2)
    scene_lead(d, scene_box)
    cap = font(SANS, 11)
    d.text((648, 292), "Fort Hood, Texas — dawn of the execution day.",
           font=cap, fill=GREY)

    # ---- 12 panels, 3 rows x 4 cols
    px0, py0, pw, ph, gap = 12, 312, 244, 132, 8
    title_f = font(SANS_B, 15)
    cap_f = font(SANS, 12)
    for i, (title, caption, scene) in enumerate(PANELS):
        col, row = i % 4, i // 4
        x = px0 + col * (pw + gap)
        y = py0 + row * (ph + gap)
        d.rectangle([x, y, x + pw, y + ph], fill=PANEL_BG, outline=(200, 200, 200), width=1)
        scene(d, (x + 1, y + 1, x + pw - 1, y + 72))
        d.text((x + 8, y + 76), title, font=title_f, fill=INK)
        text_block(d, x + 8, y + 96, wrap(d, caption, cap_f, pw - 16), cap_f, GREY, leading=14)

    # ---- story list
    ly = 740
    list_h = font(SANS_B, 16)
    d.text((24, ly), "MORE OF THE DAY — 6 DECEMBER", font=list_h, fill=INK)
    d.line([(24, ly + 24), (W - 24, ly + 24)], fill=RULE, width=2)
    item_f = font(SANS, 14)
    src_f = font(SANS_B, 13)
    row_h = 23
    for col, items in enumerate((LIST_LEFT, LIST_RIGHT)):
        x = 24 + col * 500
        for j, (text, src) in enumerate(items):
            y = ly + 34 + j * row_h
            d.ellipse([x, y + 5, x + 6, y + 11], fill=RED)
            d.text((x + 12, y), text, font=item_f, fill=INK)
            sw = d.textlength(" — " + src, font=src_f)
            d.text((W - 24 - sw if col else x + 12 + d.textlength(text, font=item_f) + 4,
                    y), " — " + src, font=src_f, fill=GREY)

    # ---- numbers strip
    ny = 966
    d.rectangle([0, ny, W, ny + 32], fill=NAVY)
    num_f = font(SANS_B, 14)
    nums = "26 KILLED IN CHINA TUNNEL FIRE  ·  8 HOSTAGES DEAD  ·  600,000 RUSSIAN DEAD  ·  BITCOIN UNDER $41,000"
    d.text(((W - d.textlength(nums, font=num_f)) / 2, ny + 8), nums, font=num_f, fill=(255, 255, 255))
    # ---- footer
    foot = font(SANS, 12)
    foot_text = ("Sources: BBC · AP · Reuters · Al Jazeera · AFP · Xinhua · CBS · WSJ · Doha Forum · MI6 — "
                 "Events of 6 December 2026, any time zone.")
    d.text(((W - d.textlength(foot_text, font=foot)) / 2, 1004), foot_text, font=foot, fill=GREY)

    return img


if __name__ == "__main__":
    page = draw_page()
    page.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", page.size)
