#!/usr/bin/env python3
"""Render a dense broadsheet front page for Thursday 3 December 2026."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
PAPER = (247, 242, 231)
INK = (24, 22, 20)
MUTED = (82, 76, 68)
RED = (176, 32, 40)
CARD = (255, 253, 248)
BORDER = (196, 186, 168)

F = "/usr/share/fonts/truetype/noto/"
SERIF_B = F + "NotoSerif-Bold.ttf"
COND_B = F + "NotoSans-CondensedBold.ttf"
COND_XB = F + "NotoSans-CondensedExtraBold.ttf"
COND = F + "NotoSans-Condensed.ttf"
SANS_B = F + "NotoSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, int(round(size)))

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text_w(s, f):
    return d.textlength(s, font=f)

def wrap(s, f, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(t, f) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_lines(x, y, lines, f, fill, lh):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y

# ---------- Masthead ----------
d.rectangle([0, 0, W, 76], fill=(20, 20, 24))
d.rectangle([0, 76, W, 80], fill=RED)
mf = font(SERIF_B, 41)
title = "THURSDAY 3 DECEMBER 2026"
d.text(((W - text_w(title, mf)) / 2, 4), title, font=mf, fill=(250, 246, 236))
sf = font(COND_B, 16.5)
sub = "THE WORLD IN ONE DAY  ·  42 STORIES  ·  15 REGIONS & FIELDS  ·  6 CONTINENTS"
d.text(((W - text_w(sub, sf)) / 2, 50), sub, font=sf, fill=(246, 196, 92))
# small date-check note right/left of subtitle band is in footer

# ---------- Lead panels ----------
LY, LH = 86, 156
LX1, LW = 10, 497
LX2 = 517

def lead_panel(x, tag, tagcol):
    d.rounded_rectangle([x, LY, x + LW, LY + LH], 8, fill=CARD, outline=BORDER, width=2)
    d.rounded_rectangle([x, LY, x + 150, LY + 22], 6, fill=tagcol)
    d.rectangle([x, LY + 12, x + 150, LY + 22], fill=tagcol)
    d.text((x + 10, LY + 3), tag, font=font(COND_XB, 14), fill=(255, 255, 255))

# LEFT lead: Kyiv
lead_panel(LX1, "LEAD · UKRAINE", RED)
# scene: morning sky, mall, smoke
sx, sy, sw, sh = LX1 + 330, LY + 8, 158, 86
for i in range(sh):
    t = i / sh
    d.line([(sx, sy + i), (sx + sw, sy + i)],
           fill=(int(168 + 60 * t), int(188 + 40 * t), int(214 - 30 * t)))
d.ellipse([sx + 118, sy + 6, sx + 146, sy + 34], fill=(250, 205, 80))  # morning sun
# mall block
d.rectangle([sx + 18, sy + 38, sx + 118, sy + sh], fill=(92, 96, 108))
d.rectangle([sx + 18, sy + 38, sx + 118, sy + 52], fill=(52, 56, 68))
d.text((sx + 34, sy + 39), "OASIS", font=font(COND_XB, 13), fill=(255, 230, 150))
for r in range(3):
    for c in range(5):
        wx, wy = sx + 26 + c * 18, sy + 57 + r * 10
        col = (28, 28, 34) if (r + c) % 3 else (240, 200, 110)
        d.rectangle([wx, wy, wx + 12, wy + 7], fill=col)
# smoke + flame
for cx, cy, r in [(44, 22, 12), (62, 13, 15), (84, 8, 11), (30, 14, 9)]:
    d.ellipse([sx + cx - r, sy + cy - r, sx + cx + r, sy + cy + r], fill=(105, 105, 110))
d.polygon([(sx + 96, sy + 52), (sx + 103, sy + 38), (sx + 110, sy + 52)], fill=(238, 110, 30))
d.polygon([(sx + 100, sy + 52), (sx + 103, sy + 43), (sx + 107, sy + 52)], fill=(252, 190, 60))
d.line([(sx + 150, sy + 4), (sx + 82, sy + 38)], fill=(255, 255, 255), width=3)
d.rounded_rectangle([sx, sy, sx + sw, sy + sh], 6, outline=(120, 118, 110), width=2)

hf = font(COND_XB, 27)
draw_lines(LX1 + 12, LY + 27,
           ["Kyiv mall hit in daylight:", "5 dead across the capital"], hf, INK, 29)
bf = font(COND, 15)
draw_lines(LX1 + 12, LY + 88, wrap(
    "Russian strike hit the Oasis shopping centre in Obolon before 9am — a 3rd straight "
    "day of daytime attacks. 4 killed at the mall, 26 injured; a 5th person died elsewhere "
    "in Kyiv. UN: 3 days of attacks killed at least 33, injured 217; Wednesday toll revised to 24.", bf, 472), bf, (45, 42, 38), 17)

# RIGHT co-lead: climate
lead_panel(LX2, "CO-LEAD · CLIMATE", (190, 74, 18))
sx, sy, sw, sh = LX2 + 330, LY + 8, 158, 86
for i in range(sh):
    t = i / sh
    d.line([(sx, sy + i), (sx + sw, sy + i)],
           fill=(int(250 - 30 * t), int(196 - 70 * t), int(120 - 40 * t)))
# globe
gx, gy, gr = sx + 46, sy + 31, 26
d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(52, 116, 178), outline=(30, 70, 120), width=2)
for bx, by, br in [(-16, -14, 13), (8, -20, 10), (-4, 6, 12), (18, 12, 9), (-22, 16, 8)]:
    d.ellipse([gx + bx - br, gy + by - br // 2, gx + bx + br, gy + by + br // 2],
              fill=(96, 168, 92))
# thermometer
tx = sx + 118
d.rounded_rectangle([tx, sy + 8, tx + 16, sy + 66], 8, fill=(255, 252, 245), outline=(120, 60, 40), width=2)
d.rectangle([tx + 4, sy + 18, tx + 12, sy + 66], fill=RED)
d.ellipse([tx - 3, sy + 60, tx + 19, sy + 82], fill=RED, outline=(120, 30, 30), width=2)
for i in range(4):
    d.line([(tx + 18, sy + 14 + i * 14), (tx + 26, sy + 14 + i * 14)], fill=(90, 50, 30), width=2)
d.text((sx + 62, sy + 63), "2.05°C", font=font(COND_XB, 19), fill=(140, 20, 20))
d.rounded_rectangle([sx, sy, sx + sw, sy + sh], 6, outline=(150, 110, 80), width=2)

draw_lines(LX2 + 12, LY + 27,
           ["November first month", "above 2°C on record"], hf, INK, 29)
draw_lines(LX2 + 12, LY + 88, wrap(
    "Preliminary Copernicus data put November 2026 at 2.05°C above pre-industrial levels, "
    "smashing Dec 2023's 1.78°C record. 28 Nov hit 2.30°C, the biggest daily anomaly since "
    "1940. One month is not a Paris breach.", bf, 472), bf, (45, 42, 38), 17)

# ---------- Story cards ----------
# (region, colour, headline, detail)
R = {
 "CLIMATE": (190, 74, 18), "EUROPE": (36, 84, 150), "MIDDLE EAST": (146, 64, 140),
 "AFRICA": (176, 116, 20), "INDIA": (200, 92, 24), "CHINA·KOREA": (178, 34, 52),
 "JAPAN": (120, 40, 90), "SE ASIA": (18, 128, 110), "PACIFIC": (20, 110, 160),
 "AMERICAS": (40, 110, 60), "TECH": (70, 60, 160), "MARKETS": (96, 96, 96),
 "SCIENCE": (30, 90, 140), "SPORT/CULTURE": (160, 40, 110),
}
STORIES = [
 ("CLIMATE", "WMO: El Niño strongest since 1950", "Peak Dec–Jan; Pacific +3.6–3.7°C"),
 ("EUROPE", "Germany summons Russian ambassador", "Wed drone damaged Kyiv embassy"),
 ("EUROPE", "Denmark & France sign nuclear pact", "Frederiksen–Macron, Paris; NATO ally"),
 ("EUROPE", "EU: cut Russian tourist visas to minimum", "618,806 visas issued in 2025"),
 ("EUROPE", "EU migration pool falls far short", "10,732 of 30,000 relocations pledged"),
 ("EUROPE", "Spain weighs Sánchez investigation", "Prosecutor seeks more testimony"),
 ("MIDDLE EAST", "500 troops could deploy to Rafah in 60 days", "US Gen. Jeffers; 5 nations named"),
 ("MIDDLE EAST", "Gaza storm floods 22,500 tents", "Boy, 5, drowned in al-Qarara"),
 ("MIDDLE EAST", "Missile debris hits Riyadh tower, 1:59am", "Olaya offices; 4 injured"),
 ("MIDDLE EAST", "Flydubai resumes Israel flights", "FZ1081 lands at Ben Gurion"),
 ("AFRICA", "Ethiopia: Abiy to become president", "Executive post from 9 Apr 2027"),
 ("AFRICA", "224 feared dead in pirogue disaster", "171 of 395 survived; Bargny mourns"),
 ("AFRICA", "Zimbabwe pledges Malawi fuel lifeline", "800,000 litres a day promised"),
 ("AFRICA", "Algeria zellige listed by UNESCO", "Inscription reignites Morocco row"),
 ("INDIA", "Women's quota bills pass 177–65", "Lok Sabha ceiling 543 to 850 seats"),
 ("INDIA", "India–US trade talks end 'positive'", "Under threat of 25% US tariffs"),
 ("CHINA·KOREA", "Kim Jong Un ends first China state visit", "Xi talks in Beijing; train home"),
 ("CHINA·KOREA", "Ex-first lady Kim Keon Hee loses appeal", "5-year term upheld; 9 years total"),
 ("CHINA·KOREA", "Seoul marks 2 years since martial law", "Lee vows reforms after Yoon decree"),
 ("JAPAN", "¥300bn rare-earth plan off Minamitorishima", "$1.9bn over 5 years vs China"),
 ("JAPAN", "Japan–Korea January summit arranged", "Takaichi hosts Lee in Fukui"),
 ("SE ASIA", "Prabowo in Bali: no one above the law", "Anti-graft vow, even inner circle"),
 ("SE ASIA", "Papua unrest toll rises to 10 dead", "6 in Jayapura, 4 in Nduga"),
 ("SE ASIA", "Gunman kills pregnant worker in mall", "Suphan Buri; boy, 10, wounded"),
 ("SE ASIA", "Sara Duterte to take stand in trial", "Impeachment defence, day 48"),
 ("PACIFIC", "NZ commits NZ$20m+ as drought grips", "El Niño rationing across Pacific"),
 ("PACIFIC", "Australia $4m drought aid for Fiji", "$2m of it for water security"),
 ("PACIFIC", "Flinders Island fire burns 17,000 ha", "Black Hawk joins; ~800 residents"),
 ("TECH", "Senate grills Nvidia's Jensen Huang", "Both parties on China AI chips"),
 ("TECH", "NSA & tech giants warn on encryption", "Urge post-quantum migration now"),
 ("AMERICAS", "Trump signs affordability & jobs act", "H.R. 2347 speeds energy permits"),
 ("AMERICAS", "Canada concedes 2030 climate miss", "~25% cut vs 40–45% goal"),
 ("AMERICAS", "Mercosur ministers split in Montevideo", "Bloc deals vs national flexibility"),
 ("AMERICAS", "Nestlé pays Chiapas growers 53 pesos/kg", "Robusta +23% after protests"),
 ("MARKETS", "Brazil GDP shrinks 0.4% in Q3", "First contraction since 2021"),
 ("MARKETS", "Dow ends 7-day rally, falls 100 points", "51,156.87; cyber stocks +13–14%"),
 ("MARKETS", "Bitcoin plunges 12% to $52,178", "Lowest since Aug 2024; Brent $92.94"),
 ("SCIENCE", "Europa Clipper swings past Earth", "3,228 km up; Jupiter moon by 2030"),
 ("SPORT/CULTURE", "Oscars head to YouTube from 2029", "$415m/5 yrs; ABC era ends"),
 ("SPORT/CULTURE", "Chiefs beat Rams 17–10 at SoFi", "Mahomes 315 yards; Chiefs 9–3"),
]
assert len(STORIES) == 40, len(STORIES)

GY, GH = 248, 734
COLS, ROWS, GAP = 4, 10, 6
CW = (W - 20 - GAP * (COLS - 1)) / COLS
CH = (GH - GAP * (ROWS - 1)) / ROWS
tag_f = font(COND_XB, 11)
head_f = font(COND_XB, 16.5)
det_f = font(COND, 13)

for i, (region, head, detail) in enumerate(STORIES):
    col, row = i % COLS, i // COLS
    x = 10 + col * (CW + GAP)
    y = GY + row * (CH + GAP)
    colr = R[region]
    d.rounded_rectangle([x, y, x + CW, y + CH], 6, fill=CARD, outline=BORDER, width=1)
    d.rectangle([x, y + 5, x + 5, y + CH - 5], fill=colr)
    tx = x + 11
    tw = CW - 17
    d.text((tx, y + 3), region, font=tag_f, fill=colr)
    num = str(i + 3)
    d.text((x + CW - 8 - text_w(num, tag_f), y + 3), num, font=tag_f, fill=(150, 140, 124))
    lines = wrap(head, head_f, tw)
    assert len(lines) <= 2, (head, lines)
    draw_lines(tx, y + 16, lines, head_f, INK, 18)
    assert text_w(detail, det_f) <= tw, detail
    d.text((tx, y + CH - 17), detail, font=det_f, fill=MUTED)

# ---------- Footer ----------
FY = 988
d.rectangle([0, FY, W, H], fill=(20, 20, 24))
ff = font(COND_B, 14)
foot = ("01:59 Riyadh debris  ·  before 09:00 Kyiv strike  ·  15:14 EST Europa Clipper flyby"
        "     |     Sources: AP · Reuters · BBC · Copernicus · WMO · NASA · regional press")
d.text(((W - text_w(foot, ff)) / 2, FY + 2), foot, font=ff, fill=(240, 236, 224))
ff2 = font(COND, 12.5)
foot2 = "All events happened or were first reported on Thursday 3 December 2026."
d.text(((W - text_w(foot2, ff2)) / 2, FY + 19), foot2, font=ff2, fill=(246, 196, 92))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
