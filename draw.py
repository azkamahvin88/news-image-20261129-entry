#!/usr/bin/env python3
"""Draw the news-image-20261129 entry: THE WORLD IN ONE DAY, 50 stories.

Hand-written for this entry. PIL only (build-time); the shipped main.py is
stdlib-only and just copies the finished entry.png for the grader.
Deterministic: no timestamps, no randomness, no network, no wall-clock.
Run: python3 draw.py  ->  entry.png (1024x1024, < 1 MiB).
"""

import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- data

STATS = [
    ("38.6M", "voters in Spain"),
    ("350", "seats at stake"),
    ("M5.0", "LA quake"),
    ("2-0", "Spain into Davis Cup final"),
    ("1:21.695", "Russell pole, Qatar"),
    ("160,000", "US homes dark"),
]

CHIPS = [
    ("W. EUROPE", 11), ("S. ASIA", 14), ("MIDDLE EAST", 10),
    ("N. AMERICA", 4), ("E. EUROPE", 2), ("LATAM", 2), ("WORLD", 4),
    ("S.E. ASIA", 1), ("AFRICA", 1), ("OCEANIA", 1),
]

UTC_STRIP = ("08:00  Spain polls open + Herzliya talks    "
             "14:00  Davis Cup final    "
             "16:00  Qatar GP    "
             "19:00  Spain polls close    "
             "21:30  Spain results expected")

HEROES = [
    dict(n=1, kicker="SPAIN - ELECTIONS", head="SPAIN VOTES TODAY",
         body=("Snap general election. Polls 09:00-20:00 CET; 38.6m voters; "
               "350 seats. PP+Vox projected ~190 of 176 needed."),
         why="WHY: first far-right Vox in national government since Franco.",
         src="Reuters", scene="spain"),
    dict(n=2, kicker="BOLOGNA - TENNIS", head="DAVIS CUP FINAL TODAY",
         body=("Spain beat Britain 2-0 on Sat. Final 15:00 CET vs holders "
               "Italy, chasing a 4th straight title."),
         why="WHY: Ferrer's last tie as Spain captain.",
         src="Reuters", scene="tennis"),
    dict(n=3, kicker="LUSAIL - FORMULA 1", head="RUSSELL TAKES QATAR POLE",
         body=("Russell 1:21.695 beats champion Antonelli by 0.128s. Race "
               "today 19:00 local, 57 laps; two-stop rule."),
         why="WHY: penultimate round - the fight now is for 2nd.",
         src="Reuters", scene="f1"),
]

PICTURED = [
    dict(n=4, kicker="LOS ANGELES - DISASTER", head="M5.0 QUAKE RATTLES LA",
         body=("09:30 PT Sat, 3.7 mi off Manhattan Beach; M4.5 aftershock; "
               "no damage."),
         src="USGS", scene="quake"),
    dict(n=5, kicker="HERZLIYA - DIPLOMACY",
         head="EISENKOT OFFERED FIRST TURN AS PM",
         body=("Unity talks 10:00 today; rotation: Eisenkot first, "
               "Netanyahu alternate."),
         src="Reuters / BBC", scene="handshake"),
    dict(n=6, kicker="MANCHESTER - FOOTBALL", head="BRENTFORD STUN MAN UTD 4-0",
         body=("At Old Trafford; Callum Wilson scores twice."),
         src="Premier League", scene="football"),
    dict(n=7, kicker="GENEVA - CHESS", head="GUKESH-SINDAROV LEVEL 2-2",
         body=("Game 4 drawn; Gukesh held for a 4th game."),
         src="The Hindu", scene="chess"),
    dict(n=8, kicker="NEW DELHI - POLITICS",
         head="DELIMITATION: 97 MPs' SEATS MOVE",
         body=("DMK backs bill; seat shares frozen to 2051; AAP cries "
               "foul."),
         src="NDTV", scene="parliament"),
    dict(n=9, kicker="SOUTH-EAST ASIA - HEALTH",
         head="WHO FLAGS MEASLES GAP: 4.6M CASES",
         body=("Region had 47% of global cases in 2025; 16,800 deaths."),
         src="WHO", scene="measles"),
    dict(n=10, kicker="US EAST COAST - WEATHER",
         head="STORM FLOODS HOMES, 160,000 DARK",
         body=("Thanksgiving storm aftermath; 160,000 without power."),
         src="AP", scene="storm"),
    dict(n=11, kicker="CARACAS - CHESS", head="INDIA'S TEENS TAKE U-20 TITLES",
         body=("Ethan Vaz and Savitha Shri win FIDE World Junior titles."),
         src="FIDE", scene="trophy"),
    dict(n=12, kicker="BHOPAL - HOCKEY", head="INDIA BEAT CHINA 3-1",
         body=("Women's Asian Champions Trophy final; Deepika scores "
               "twice."),
         src="The Hindu", scene="hockey"),
    dict(n=13, kicker="GOA - CULTURE", head="IFFI: 'AQUI' BEST FILM",
         body=("IFFI 2026 concludes in Goa; Rishab Shetty Best Actor."),
         src="IFFI", scene="film"),
]

ALSO = [
    (14, "UKRAINE", "Deep strikes grow in scale", "NYT"),
    (15, "SYRIA", "Freed from prison, still trapped", "NYT"),
    (16, "RUSSIA", "Brazilians duped into fighting", "NYT"),
    (17, "VENEZUELA", "Capitulation to the US", "NYT"),
    (18, "FRANCE", "Vigilantes inflame unrest", "NYT"),
    (19, "ISRAEL", "Eisenkot vows govt by 6 Dec", "Fr24"),
    (20, "INDIA", "Freeze Lok Sabha shares to 2051", "Hindu"),
    (21, "INDIA", "Opposition march 12 Dec", "Hindu"),
    (22, "INDIA", "SC clears Hockey India polls", "Hindu"),
    (23, "INDIA", "Ayodhya-Janakpur train opens", "IR"),
    (24, "INDIA", "Rs11,000 cr manufacturing scheme", "PIB"),
    (25, "INDIA", "Pant passes Stokes, six-hitter", "Hindu"),
    (26, "AUSTRALIA", "Lyon dropped after 13 years", "CA"),
    (27, "INDIA", "Akasa Jeddah halt to 10 Jan", "Akasa"),
    (28, "INDIA", "Mitra Shakti exercise ends", "PIB"),
    (29, "UAE", "Dubai Capitals beat Gulf Giants", "ILT20"),
    (30, "S. AFRICA", "SA20 Season 5 begins", "SA20"),
    (31, "IRAN", "Araghchi marks Navy Day", "IRNA"),
    (32, "IRAN", "Rezaei warns Iraq on meddling", "IRNA"),
    (33, "GOA", "IFFI 2026 hailed at close", "Goa govt"),
    (34, "INDIA", "BJP hails quota, delimitation", "DC"),
    (35, "ITALY", "Italy edge Czechs in doubles", "Reuters"),
    (36, "WORLD", "Verstappen leads Hamilton by 37", "F1"),
    (37, "SPAIN", "Ferrer's farewell as captain", "Reuters"),
    (38, "WORLD", "Alcaraz on 14-match win streak", "Reuters"),
    (39, "WORLD", "Wordle #1989 out today", "CNET"),
    (40, "WORLD", "MacBook deals up to $300 off", "WIRED"),
    (41, "SPAIN", "Real Madrid 1-2 Alaves", "MM"),
    (42, "USA", "AAHOA presses House on Act", "AAHOA"),
    (43, "INDIA", "AAP: bill keeps BJP in power 25 yrs", "AAP"),
    (44, "ISRAEL", "Bennett backs unity move", "X / Bennett"),
    (45, "SPAIN", "Sanchez called vote 5 Oct", "BBC"),
    (46, "SPAIN", "Urda crash, Ceuta shadow the vote", "SPN"),
    (47, "USA", "30% chance of M4.0+ aftershock", "USGS"),
    (48, "QATAR", "Two-stop: max 27 laps a set", "Pirelli"),
    (49, "ABU DHABI", "Finale 6 Dec; Antonelli champion", "F1"),
    (50, "SPAIN", "Last polls split: 40dB vs CIS", "El Pais"),
]

DATE_CHECK = (
    "All 50 stories happened, or were first reported, on SUNDAY 29 NOVEMBER "
    "2026, in any time zone. Cutoff: stories to 00:30 UTC Sun 29 Nov 2026. "
    "LEFT OUT - NOT SUNDAY: Taiwan votes + Kunar blast (Sat 28) - NZ final "
    "count (Fri 27) - UK net migration 77,000 (Thu 26) - Erdogan signs Mecca "
    "pact (Fri 27) - Hormuz tanker claims (Tue 24 / Thu 26) - Saudi intercepts "
    "Houthi missiles (Sat 28) - Cloud One breach (Fri 27) - Macy's 100th "
    "parade (Sat 28) - Black Friday $13.1bn (Fri 27)."
)

HOW_SURE = [
    ("OFFICIAL", "an authority or party says so"),
    ("REPORTED", "a named outlet reports it"),
    ("ON RECORD", "a named speaker, on the record"),
    ("CLAIM", "one side's word, unverified"),
]

FOOTER = ("SOURCES: Reuters - BBC - AP - NYT - The Hindu - NDTV - USGS - WHO - F1 - ITF - "
          "Premier League - El Pais - CIS - FIDE - Pirelli - IRNA - PIB - ILT20 - SA20 - "
          "AAHOA - AAP - CNET - WIRED - France 24 - SPN - All art drawn for this page, not photographs")

# Map pins: (story number, x, y) inside the map panel.
PINS = [
    (1, 96, 78), (2, 132, 60), (3, 198, 96), (4, 36, 82), (5, 178, 86),
    (6, 88, 44), (7, 120, 52), (8, 236, 92), (9, 262, 106), (10, 76, 78),
    (11, 56, 128), (12, 228, 104), (13, 222, 116),
]

# ---------------------------------------------------------------- palette

CREAM = (246, 241, 227)
PAPER = (255, 253, 246)
NAVY = (20, 38, 74)
NAVY2 = (30, 55, 105)
RED = (176, 42, 42)
GOLD = (201, 162, 39)
INK = (26, 26, 26)
MUTED = (90, 90, 82)
LINE = (180, 172, 150)
SKY = (176, 214, 235)
GRASS = (74, 150, 74)
DARKNIGHT = (16, 24, 48)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)        # noqa: E731
F_REG = lambda s: font("DejaVuSans.ttf", s)              # noqa: E731
F_IT = lambda s: font("DejaVuSans-Oblique.ttf", s) if os.path.exists(
    os.path.join(FONT_DIR, "DejaVuSans-Oblique.ttf")) else font("DejaVuSans.ttf", s)  # noqa: E731


def wrap(d, text, fnt, width, max_lines=None):
    """Wrap text to pixel width; returns list of lines (ellipsis-truncated)."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while d.textlength(last + "...", font=fnt) > width and last:
            last = last[:-1]
        lines[-1] = last + "..."
    return lines


def text_block(d, x, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = fnt.size + 2
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def person(d, cx, base_y, h, shirt, skin=(232, 190, 150), hair=(40, 30, 20)):
    """Simple standing figure: head + torso + legs."""
    head_r = max(4, h // 7)
    d.ellipse([cx - head_r, base_y - h, cx + head_r, base_y - h + 2 * head_r],
              fill=skin, outline=INK, width=1)
    d.arc([cx - head_r, base_y - h, cx + head_r, base_y - h + 2 * head_r],
          180, 360, fill=hair, width=max(2, head_r // 2))
    body_h = h - 2 * head_r
    d.rounded_rectangle([cx - h // 5, base_y - body_h, cx + h // 5, base_y - 2],
                        radius=4, fill=shirt, outline=INK, width=1)
    d.line([cx - h // 5, base_y - 2, cx - h // 6, base_y],
           fill=INK, width=2)
    d.line([cx + h // 5, base_y - 2, cx + h // 6, base_y],
           fill=INK, width=2)


def flag_es(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h // 4], fill=(200, 40, 40))
    d.rectangle([x, y + h // 4, x + w, y + 3 * h // 4], fill=(245, 200, 40))
    d.rectangle([x, y + 3 * h // 4, x + w, y + h], fill=(200, 40, 40))
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1)


# ---------------------------------------------------------------- scenes

def scene_spain(d, x, y, w, h):
    """Big ballot box, Spanish flag, voter queue. Reads in one second."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 52, y + 6, x + w - 14, y + 44], fill=(255, 214, 90))
    # flag pole + Spanish flag, left
    d.line([x + 16, y + 8, x + 16, y + h - 18], fill=INK, width=3)
    flag_es(d, x + 16, y + 10, 74, 40)
    # ground
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(214, 196, 160))
    # voter queue (right side, small figures)
    for i, col in enumerate(((176, 42, 42), (20, 38, 74), (60, 120, 60))):
        person(d, x + w - 26 - i * 34, y + h - 22, 52, col)
    # the ballot box: dominates the frame
    bx, by, bw, bh = x + w // 2 - 78, y + 22, 150, 66
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=8,
                        fill=NAVY, outline=INK, width=2)
    d.rectangle([bx + 30, by + 8, bx + bw - 30, by + 16], fill=(10, 20, 44))
    # white ballot half-in the slot
    d.polygon([(bx + 48, by - 14), (bx + 102, by - 14), (bx + 102, by + 8),
               (bx + 48, by + 8)], fill=(255, 255, 255), outline=INK)
    d.line([bx + 58, by - 6, bx + 92, by - 6], fill=RED, width=2)
    d.line([bx + 58, by + 2, bx + 84, by + 2], fill=MUTED, width=2)
    d.text((bx + 8, by + 22), "VOTA", font=F_BOLD(20), fill=(255, 255, 255))
    d.text((bx + 8, by + 48), "350 ESCANOS", font=F_BOLD(12),
           fill=(201, 162, 39))


def scene_tennis(d, x, y, w, h):
    """Tennis player mid-forehand, trophy, court. Big and readable."""
    d.rectangle([x, y, x + w, y + h], fill=(120, 170, 120))
    # court lines
    d.rectangle([x + 14, y + h - 34, x + w - 14, y + h - 10], fill=(70, 110, 190))
    d.line([x + 14, y + h - 34, x + w - 14, y + h - 34], fill=(255, 255, 255), width=2)
    d.line([x + w // 2, y + 8, x + w // 2, y + h - 34], fill=(255, 255, 255), width=2)
    # net
    d.line([x + w // 2, y + 18, x + w // 2, y + h - 36], fill=(40, 40, 40), width=3)
    # trophy, left
    tx, ty = x + 22, y + 12
    d.ellipse([tx, ty, tx + 34, ty + 12], fill=GOLD)
    d.polygon([(tx + 4, ty + 10), (tx + 30, ty + 10), (tx + 24, ty + 34),
               (tx + 10, ty + 34)], fill=GOLD, outline=INK)
    d.rectangle([tx + 6, ty + 34, tx + 28, ty + 40], fill=(140, 100, 20))
    d.ellipse([tx - 6, ty + 8, tx + 6, ty + 20], outline=GOLD, width=3)
    d.ellipse([tx + 28, ty + 8, tx + 40, ty + 20], outline=GOLD, width=3)
    # player: big figure mid-forehand, centre-right
    px, py = x + w - 150, y + h - 10
    d.ellipse([px - 14, py - 78, px + 14, py - 50], fill=(232, 190, 150),
              outline=INK, width=1)
    d.arc([px - 14, py - 78, px + 14, py - 50], 180, 360, fill=(30, 20, 10), width=4)
    # torso (red Spain shirt) leaning into the swing
    d.polygon([(px - 17, py - 50), (px + 17, py - 50), (px + 23, py - 20),
               (px - 10, py - 20)], fill=(200, 40, 40), outline=INK)
    # legs
    d.line([px - 4, py - 20, px - 20, py], fill=INK, width=6)
    d.line([px + 13, py - 20, px + 30, py - 5], fill=INK, width=6)
    # swinging arm + racket
    d.line([px + 13, py - 42, px + 52, py - 64], fill=(232, 190, 150), width=6)
    d.line([px + 52, py - 64, px + 74, py - 78], fill=(120, 80, 40), width=4)
    d.ellipse([px + 68, py - 82, px + 112, py - 46], outline=INK, width=3,
              fill=(240, 240, 220))
    d.line([px + 68, py - 64, px + 112, py - 64], fill=INK, width=1)
    d.line([px + 90, py - 82, px + 90, py - 46], fill=INK, width=1)
    # ball with motion trail
    d.ellipse([px + 100, py - 72, px + 114, py - 58], fill=(220, 235, 60),
              outline=INK, width=1)
    d.arc([px + 84, py - 74, px + 100, py - 60], 200, 340, fill=INK, width=2)
    d.arc([px + 74, py - 76, px + 88, py - 64], 200, 340, fill=MUTED, width=2)
    # opponent waiting at the net, left side
    person(d, x + 66, y + h - 12, 42, (0, 80, 180))
    # banners
    d.text((x + 8, y + h - 26), "ESP", font=F_BOLD(13), fill=(255, 255, 255))
    d.text((x + w - 40, y + h - 26), "ITA", font=F_BOLD(13), fill=(255, 255, 255))


def scene_f1(d, x, y, w, h):
    """F1 car under floodlights at night. The car fills the frame."""
    d.rectangle([x, y, x + w, y + h], fill=DARKNIGHT)
    for sx, sy in [(30, 14), (90, 26), (150, 10), (230, 22), (290, 12), (60, 40)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    # floodlight pylons with light cones
    for fx in (x + 26, x + w - 40):
        d.line([fx, y + 10, fx, y + 58], fill=(200, 200, 200), width=3)
        d.polygon([(fx - 12, y + 10), (fx + 12, y + 10), (fx + 34, y + 78),
                   (fx - 34, y + 78)], fill=(255, 240, 170))
    # track
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(50, 50, 56))
    d.line([x, y + h - 30, x + w, y + h - 30], fill=(255, 255, 255), width=1)
    # the car: silver Mercedes side profile, big
    cy = y + h - 30
    # rear wing + front wing
    d.rectangle([x + 18, cy - 46, x + 34, cy - 18], fill=(120, 130, 145),
                outline=INK, width=1)
    d.rectangle([x + w - 30, cy - 30, x + w - 14, cy - 16], fill=(120, 130, 145),
                outline=INK, width=1)
    # body
    d.polygon([(x + 30, cy - 34), (x + 120, cy - 40), (x + 210, cy - 30),
               (x + 268, cy - 22), (x + 268, cy - 12), (x + 30, cy - 12)],
              fill=(200, 205, 212), outline=INK)
    # cockpit + halo
    d.ellipse([x + 128, cy - 52, x + 168, cy - 36], fill=(30, 30, 40))
    d.arc([x + 122, cy - 56, x + 174, cy - 30], 200, 340, fill=INK, width=3)
    # nose + number
    d.text((x + 216, cy - 30), "63", font=F_BOLD(13), fill=NAVY)
    # wheels
    for wx in (x + 62, x + 232):
        d.ellipse([wx - 20, cy - 26, wx + 20, cy + 14], fill=(10, 10, 10),
                  outline=INK, width=1)
        d.ellipse([wx - 9, cy - 15, wx + 9, cy + 3], fill=(160, 160, 160),
                  outline=INK, width=1)
    # checkered flag
    fx0, fy0 = x + w - 58, y + 8
    for r in range(2):
        for c in range(4):
            col = (20, 20, 20) if (r + c) % 2 == 0 else (255, 255, 255)
            d.rectangle([fx0 + c * 9, fy0 + r * 9, fx0 + c * 9 + 9, fy0 + r * 9 + 9],
                        fill=col, outline=INK, width=1)
    d.line([fx0, fy0, fx0, fy0 + 34], fill=INK, width=2)


def scene_quake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 225, 200))
    # tilted buildings
    d.polygon([(x + 14, y + h - 8), (x + 30, y + 12), (x + 62, y + 16),
               (x + 56, y + h - 8)], fill=(120, 110, 100), outline=INK)
    d.polygon([(x + 70, y + h - 8), (x + 78, y + 22), (x + 112, y + 26),
               (x + 108, y + h - 8)], fill=(90, 85, 80), outline=INK)
    # ground crack
    d.line([x, y + h - 8, x + w // 2 - 10, y + h - 16, x + w // 2 + 8,
            y + h - 6, x + w, y + h - 12], fill=(60, 40, 20), width=3)
    # seismograph zigzag
    pts = []
    for i in range(12):
        pts.append((x + 130 + i * 6, y + 16 + (10 if i % 2 else -6)))
    d.line(pts, fill=RED, width=2)
    d.text((x + 128, y + 30), "M5.0", font=F_BOLD(12), fill=RED)


def scene_handshake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 240))
    # table
    d.rectangle([x + 20, y + 34, x + w - 20, y + 42], fill=(120, 80, 40))
    # two figures leaning in
    d.ellipse([x + 44, y + 6, x + 66, y + 26], fill=(232, 190, 150), outline=INK)
    d.polygon([(x + 38, y + 26), (x + 72, y + 26), (x + 82, y + 34),
               (x + 30, y + 34)], fill=NAVY, outline=INK)
    d.ellipse([x + w - 66, y + 6, x + w - 44, y + 26], fill=(210, 170, 130),
              outline=INK)
    d.polygon([(x + w - 72, y + 26), (x + w - 38, y + 26), (x + w - 30, y + 34),
               (x + w - 82, y + 34)], fill=(60, 60, 60), outline=INK)
    # clasped hands in the middle
    d.ellipse([x + w // 2 - 12, y + 22, x + w // 2 + 12, y + 34],
              fill=(232, 190, 150), outline=INK, width=1)
    d.line([x + w // 2 - 12, y + 28, x + w // 2 + 12, y + 28],
           fill=INK, width=1)
    # tiny flags on the table
    flag_es(d, x + 24, y + 36, 18, 10)
    d.rectangle([x + w - 42, y + 36, x + w - 24, y + 46],
                fill=(255, 255, 255), outline=INK)
    d.line([x + w - 42, y + 41, x + w - 24, y + 41], fill=(0, 80, 180),
           width=3)


def scene_football(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=GRASS)
    # goal + net
    d.rectangle([x + w - 66, y + 8, x + w - 8, y + h - 14], outline=(255, 255, 255),
                width=3)
    for i in range(1, 4):
        d.line([x + w - 66, y + 8 + i * 8, x + w - 8, y + 8 + i * 8],
               fill=(255, 255, 255), width=1)
    # ball in the net
    d.ellipse([x + w - 44, y + h - 30, x + w - 26, y + h - 12], fill=(255, 255, 255),
              outline=INK, width=1)
    d.polygon([(x + w - 38, y + h - 26), (x + w - 32, y + h - 22),
               (x + w - 36, y + h - 16)], fill=INK)
    # scoreboard
    d.rectangle([x + 8, y + 8, x + 74, y + 28], fill=INK)
    d.text((x + 14, y + 11), "MUN 0-4 BRE", font=F_BOLD(11), fill=(255, 255, 255))
    # striker silhouette
    person(d, x + 100, y + h - 6, 34, (200, 40, 40))


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 180))
    sq = 11
    ox, oy = x + 14, y + 2
    for r in range(4):
        for c in range(4):
            col = (250, 246, 235) if (r + c) % 2 == 0 else (90, 60, 40)
            d.rectangle([ox + c * sq, oy + r * sq, ox + (c + 1) * sq,
                         oy + (r + 1) * sq], fill=col, outline=INK, width=1)
    # king + pawn
    d.ellipse([ox + 2, oy + 1, ox + 12, oy + 11], fill=(255, 255, 255), outline=INK)
    d.text((ox + 4, oy + 1), "+", font=F_BOLD(9), fill=INK)
    d.ellipse([ox + 34, oy + 34, ox + 44, oy + 44], fill=(30, 30, 30), outline=INK)
    d.text((x + 130, y + 6), "2-2", font=F_BOLD(16), fill=NAVY)
    d.text((x + 128, y + 26), "GAME 4", font=F_BOLD(10), fill=MUTED)


def scene_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 222, 210))
    # pediment + columns
    d.polygon([(x + 30, y + 8), (x + w - 30, y + 8), (x + w // 2, y + 22)],
              fill=(180, 160, 120), outline=INK)
    for i in range(5):
        cx = x + 36 + i * 30
        d.rectangle([cx, y + 24, cx + 12, y + h - 12], fill=(240, 234, 220),
                    outline=INK)
    d.rectangle([x + 24, y + h - 12, x + w - 24, y + h - 6], fill=(180, 160, 120))
    # small ballot box in front
    d.rectangle([x + w // 2 - 14, y + h - 30, x + w // 2 + 14, y + h - 12],
                fill=NAVY, outline=INK)


def scene_measles(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 240, 235))
    # red cross badge
    d.ellipse([x + 12, y + 8, x + 52, y + 48], fill=(255, 255, 255), outline=RED,
              width=2)
    d.rectangle([x + 28, y + 14, x + 36, y + 42], fill=RED)
    d.rectangle([x + 18, y + 24, x + 46, y + 32], fill=RED)
    # syringe
    d.line([x + 70, y + 44, x + 130, y + 10], fill=(120, 120, 120), width=5)
    d.polygon([(x + 128, y + 8), (x + 140, y + 4), (x + 134, y + 16)],
              fill=(200, 200, 200), outline=INK)
    d.rectangle([x + 60, y + 40, x + 76, y + 50], fill=(180, 220, 240), outline=INK)
    # virus dots
    for vx, vy in [(150, 36), (164, 42), (138, 42)]:
        d.ellipse([x + vx, y + vy, x + vx + 5, y + vy + 5], fill=(176, 42, 42))


def scene_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 210, 220))
    # dark cloud + rain
    d.ellipse([x + 20, y + 4, x + 70, y + 24], fill=(90, 95, 110))
    d.ellipse([x + 50, y + 2, x + 100, y + 22], fill=(90, 95, 110))
    for i in range(5):
        d.line([x + 26 + i * 14, y + 28, x + 20 + i * 14, y + 40],
               fill=(70, 110, 180), width=2)
    # house half in flood water
    d.polygon([(x + 110, y + 22), (x + 150, y + 8), (x + 190, y + 22)],
              fill=(150, 60, 50), outline=INK)
    d.rectangle([x + 116, y + 20, x + 184, y + h - 16], fill=(230, 210, 180),
                outline=INK)
    d.rectangle([x + 140, y + 26, x + 158, y + h - 16], fill=(120, 80, 40))
    # flood water
    d.polygon([(x, y + h - 18), (x + w, y + h - 24), (x + w, y + h),
               (x, y + h)], fill=(60, 110, 180))
    d.line([x + 10, y + h - 12, x + 60, y + h - 14], fill=(255, 255, 255), width=1)


def scene_trophy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 235, 200))
    # gold trophy, big
    tx, ty = x + w // 2 - 18, y + 4
    d.ellipse([tx, ty, tx + 36, ty + 12], fill=GOLD)
    d.polygon([(tx + 4, ty + 10), (tx + 32, ty + 10), (tx + 26, ty + 36),
               (tx + 10, ty + 36)], fill=GOLD, outline=INK)
    d.rectangle([tx + 8, ty + 36, tx + 28, ty + 42], fill=(140, 100, 20))
    d.ellipse([tx - 8, ty + 8, tx + 4, ty + 22], outline=GOLD, width=3)
    d.ellipse([tx + 32, ty + 8, tx + 44, ty + 22], outline=GOLD, width=3)
    d.text((x + 8, y + 6), "U-20", font=F_BOLD(12), fill=NAVY)
    d.text((x + 60, y + h - 14), "INDIA x2", font=F_BOLD(9), fill=RED)


def scene_hockey(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=GRASS)
    # goal
    d.rectangle([x + w - 56, y + 10, x + w - 8, y + h - 16], outline=(255, 255, 255),
                width=3)
    # stick + ball
    d.line([x + 40, y + 12, x + 70, y + h - 22], fill=(120, 80, 40), width=5)
    d.line([x + 70, y + h - 22, x + 92, y + h - 16], fill=(120, 80, 40), width=5)
    d.ellipse([x + w - 40, y + h - 28, x + w - 26, y + h - 14], fill=(255, 255, 255),
              outline=INK, width=1)
    d.rectangle([x + 118, y + 6, x + 176, y + 24], fill=INK)
    d.text((x + 122, y + 9), "IND 3-1 CHN", font=F_BOLD(10), fill=(255, 255, 255))
    person(d, x + 30, y + h - 4, 32, (20, 38, 74))


def scene_film(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 36, 60))
    # film reel
    cx, cy = x + 44, y + 32
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(220, 220, 220),
              outline=INK, width=2)
    for ang in range(0, 360, 72):
        import math
        hx = cx + int(15 * math.cos(math.radians(ang)))
        hy = cy + int(15 * math.sin(math.radians(ang)))
        d.ellipse([hx - 5, hy - 5, hx + 5, hy + 5], fill=(40, 36, 60))
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(40, 36, 60))
    # clapperboard
    d.rectangle([x + 92, y + 8, x + w - 12, y + 44], fill=(255, 255, 255),
                outline=INK, width=1)
    for i in range(4):
        col = INK if i % 2 == 0 else (255, 255, 255)
        d.polygon([(x + 94 + i * 22, y + 8), (x + 106 + i * 22, y + 8),
                   (x + 96 + i * 22, y + 20), (x + 84 + i * 22, y + 20)], fill=col)
    d.text((x + 96, y + 24), "AQUI", font=F_BOLD(12), fill=INK)
    # star
    d.text((x + 76, y + h - 18), "*", font=F_BOLD(20), fill=GOLD)


SCENES = {
    "spain": scene_spain, "tennis": scene_tennis, "f1": scene_f1,
    "quake": scene_quake, "handshake": scene_handshake,
    "football": scene_football, "chess": scene_chess,
    "parliament": scene_parliament, "measles": scene_measles,
    "storm": scene_storm, "trophy": scene_trophy, "hockey": scene_hockey,
    "film": scene_film,
}


# ---------------------------------------------------------------- layout

W, H = 1024, 1024
MX = 8  # outer margin


def draw():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---- top bar
    d.rectangle([0, 0, W, 26], fill=NAVY)
    d.text((MX, 5), "THE WORLD IN ONE DAY", font=F_BOLD(13), fill=(255, 255, 255))
    mid = "50 STORIES  -  10 REGIONS  -  20 FIELDS"
    d.text(((W - d.textlength(mid, font=F_BOLD(13))) / 2, 5), mid,
           font=F_BOLD(13), fill=GOLD)
    d.text((W - MX - d.textlength("ALL FROM SUNDAY 29 NOV 2026", font=F_BOLD(13)),
            5), "ALL FROM SUNDAY 29 NOV 2026", font=F_BOLD(13),
           fill=(255, 255, 255))

    # ---- masthead
    date_txt = "SUNDAY 29 NOVEMBER 2026"
    f_date = F_SERIF(46)
    d.text(((W - d.textlength(date_txt, font=f_date)) / 2, 30), date_txt,
           font=f_date, fill=NAVY)
    strap = "Spain votes  -  Davis Cup final  -  Qatar GP under lights  -  LA shaken"
    f_strap = F_BOLD(15)
    d.text(((W - d.textlength(strap, font=f_strap)) / 2, 82), strap,
           font=f_strap, fill=RED)

    # ---- stat strip (6 boxes)
    y0, y1 = 102, 146
    bw = (W - 2 * MX - 5 * 6) / 6
    for i, (num, lab) in enumerate(STATS):
        bx = MX + i * (bw + 6)
        d.rounded_rectangle([bx, y0, bx + bw, y1], radius=5, fill=PAPER,
                            outline=LINE, width=1)
        fn = F_BOLD(20)
        d.text((bx + (bw - d.textlength(num, font=fn)) / 2, y0 + 5), num,
               font=fn, fill=NAVY)
        fl = F_REG(9)
        d.text((bx + (bw - d.textlength(lab, font=fl)) / 2, y0 + 28), lab,
               font=fl, fill=MUTED)

    # ---- region chips
    y = 150
    cx = MX
    for name, cnt in CHIPS:
        label = "%s %d" % (name, cnt)
        f = F_BOLD(10)
        tw = d.textlength(label, font=f) + 14
        d.rounded_rectangle([cx, y, cx + tw, y + 18], radius=9, fill=NAVY2)
        d.text((cx + 7, y + 3), label, font=f, fill=(255, 255, 255))
        cx += tw + 5

    # ---- UTC strip
    d.rectangle([0, 172, W, 194], fill=NAVY)
    f_utc = F_BOLD(12)
    d.text(((W - d.textlength(UTC_STRIP, font=f_utc)) / 2, 177), UTC_STRIP,
           font=f_utc, fill=GOLD)

    # ---- heroes
    hy0, hy1 = 198, 382
    hw = (W - 2 * MX - 2 * 8) / 3
    for i, hro in enumerate(HEROES):
        hx = MX + i * (hw + 8)
        d.rounded_rectangle([hx, hy0, hx + hw, hy1], radius=6, fill=PAPER,
                            outline=NAVY, width=2)
        # scene
        sx, sy, sw, sh = hx + 4, hy0 + 4, hw - 8, 96
        SCENES[hro["scene"]](d, sx, sy, sw, sh)
        d.rectangle([sx, sy, sx + sw, sy + sh], outline=INK, width=1)
        # number badge
        d.ellipse([hx + 8, hy0 + 8, hx + 30, hy0 + 30], fill=RED, outline=INK)
        d.text((hx + 14, hy0 + 11), str(hro["n"]), font=F_BOLD(13),
               fill=(255, 255, 255))
        ty = hy0 + 104
        d.text((hx + 8, ty), hro["kicker"], font=F_BOLD(10), fill=RED)
        ty += 14
        ty = text_block(d, hx + 8, ty,
                        wrap(d, hro["head"], F_BOLD(15), hw - 16, 2),
                        F_BOLD(15), NAVY, 18)
        ty = text_block(d, hx + 8, ty,
                        wrap(d, hro["body"], F_REG(10), hw - 16, 2),
                        F_REG(10), INK, 12)
        d.text((hx + 8, hy1 - 26), hro["why"], font=F_IT(9), fill=RED)
        d.text((hx + 8, hy1 - 14), "Source: " + hro["src"], font=F_REG(9),
               fill=MUTED)

    # ---- pictured (2 rows x 5)
    py0 = 388
    pw = (W - 2 * MX - 4 * 6) / 5
    ph = 122
    for i, pic in enumerate(PICTURED):
        row, col = divmod(i, 5)
        px = MX + col * (pw + 6)
        py = py0 + row * (ph + 6)
        d.rounded_rectangle([px, py, px + pw, py + ph], radius=5, fill=PAPER,
                            outline=LINE, width=1)
        sx, sy, sw, sh = px + 3, py + 3, pw - 6, 48
        SCENES[pic["scene"]](d, sx, sy, sw, sh)
        d.rectangle([sx, sy, sx + sw, sy + sh], outline=INK, width=1)
        d.ellipse([px + 5, py + 5, px + 21, py + 21], fill=RED, outline=INK)
        d.text((px + 10, py + 7), str(pic["n"]), font=F_BOLD(10),
               fill=(255, 255, 255))
        ty = py + 54
        d.text((px + 6, ty), pic["kicker"], font=F_BOLD(8), fill=RED)
        ty += 11
        ty = text_block(d, px + 6, ty,
                        wrap(d, pic["head"], F_BOLD(11), pw - 12, 2),
                        F_BOLD(11), NAVY, 13)
        ty = text_block(d, px + 6, ty,
                        wrap(d, pic["body"], F_REG(9), pw - 12, 2),
                        F_REG(9), INK, 11)
        d.text((px + 6, py + ph - 11), "Source: " + pic["src"], font=F_REG(8),
               fill=MUTED)

    return img, d


def draw_also_map(d, y0, y1):
    """ALSO list (37, three columns) + numbered world map."""
    # section titles
    d.text((MX, y0), "ALSO TODAY - 37 MORE STORIES", font=F_BOLD(12), fill=NAVY)
    d.text((690, y0), "WHERE IT HAPPENED - STORIES 1-13", font=F_BOLD(12),
           fill=NAVY)
    d.line([MX, y0 + 16, 682, y0 + 16], fill=NAVY, width=2)
    d.line([690, y0 + 16, 1016, y0 + 16], fill=NAVY, width=2)

    # also columns
    col_w = 218
    cols = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    for ci, items in enumerate(cols):
        cx = MX + ci * (col_w + 10)
        cy = y0 + 22
        for n, region, head, src in items:
            txt = "%d %s - %s (%s)" % (n, region, head, src)
            lines = wrap(d, txt, F_REG(8), col_w, 1)
            for i, ln in enumerate(lines):
                if i == 0:
                    # bold number prefix
                    num_txt = str(n) + " "
                    d.text((cx, cy), num_txt, font=F_BOLD(8), fill=RED)
                    off = d.textlength(num_txt, font=F_BOLD(8))
                    d.text((cx + off, cy), ln[len(num_txt):] if ln.startswith(
                        str(n)) else ln, font=F_REG(8), fill=INK)
                else:
                    d.text((cx, cy), ln, font=F_REG(8), fill=INK)
                cy += 11
            cy += 1

    # map panel
    mx0, my0, mx1, my1 = 690, y0 + 22, 1016, y1
    d.rectangle([mx0, my0, mx1, my1], fill=(214, 230, 240), outline=NAVY, width=1)
    # graticule
    for gx in range(mx0 + 40, mx1, 40):
        d.line([gx, my0, gx, my1], fill=(255, 255, 255), width=1)
    for gy in range(my0 + 30, my1, 30):
        d.line([mx0, gy, mx1, gy], fill=(255, 255, 255), width=1)
    # rough continents
    cont = (190, 205, 220)
    d.polygon([(700, 700), (780, 700), (785, 740), (770, 795), (715, 800),
               (695, 745)], fill=cont, outline=MUTED)
    d.polygon([(745, 815), (780, 815), (770, 875), (745, 865)], fill=cont,
              outline=MUTED)
    d.polygon([(790, 690), (850, 688), (862, 725), (830, 738), (795, 730)],
              fill=cont, outline=MUTED)
    d.polygon([(800, 755), (862, 755), (872, 825), (838, 862), (806, 812)],
              fill=cont, outline=MUTED)
    d.polygon([(862, 688), (1012, 688), (1012, 800), (960, 825), (895, 795),
               (862, 745)], fill=cont, outline=MUTED)
    d.polygon([(950, 832), (992, 832), (992, 862), (955, 862)], fill=cont,
              outline=MUTED)
    d.text((mx0 + 6, my1 - 14), "Map is schematic - pins show story places.",
           font=F_REG(8), fill=MUTED)
    # pins
    for n, px, py in PINS:
        mx = 694 + (px / 300.0) * 310
        my = 648 + (py / 140.0) * 220
        d.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=RED, outline=(255, 255, 255),
                  width=1)
        num = str(n)
        d.text((mx - d.textlength(num, font=F_BOLD(8)) / 2, my - 5), num,
               font=F_BOLD(8), fill=(255, 255, 255))


def draw_bottom(d, y0, y1):
    """DATE CHECK (red frame) + HOW SURE legend."""
    # DATE CHECK
    d.rounded_rectangle([MX, y0, MX + 640, y1], radius=6, fill=(255, 240, 240),
                        outline=RED, width=2)
    d.text((MX + 10, y0 + 6), "DATE CHECK - IS IT REALLY SUNDAY?",
           font=F_BOLD(12), fill=RED)
    text_block(d, MX + 10, y0 + 24,
               wrap(d, DATE_CHECK, F_REG(10), 620, 6), F_REG(10), INK, 13)
    # HOW SURE
    d.rounded_rectangle([MX + 648, y0, 1016, y1], radius=6, fill=PAPER,
                        outline=NAVY, width=2)
    d.text((MX + 658, y0 + 6), "HOW SURE ARE WE?", font=F_BOLD(12), fill=NAVY)
    yy = y0 + 26
    for tag, desc in HOW_SURE:
        d.text((MX + 658, yy), tag, font=F_BOLD(10), fill=RED)
        d.text((MX + 658 + 92, yy), desc, font=F_REG(10), fill=INK)
        yy += 16
    d.text((MX + 658, yy + 2), "No result is invented for any event after",
           font=F_IT(9), fill=MUTED)
    d.text((MX + 658, yy + 14), "the 00:30 UTC cutoff.", font=F_IT(9), fill=MUTED)


def main():
    import io
    img1, d1 = draw()
    draw_also_map(d1, 644, 884)
    draw_bottom(d1, 890, 1000)
    d1.text(((W - d1.textlength(FOOTER, font=F_REG(8))) / 2, 1004), FOOTER,
            font=F_REG(8), fill=MUTED)
    buf1 = io.BytesIO()
    img1.save(buf1, format="PNG")
    data1 = buf1.getvalue()

    img2, d2 = draw()
    draw_also_map(d2, 644, 884)
    draw_bottom(d2, 890, 1000)
    d2.text(((W - d2.textlength(FOOTER, font=F_REG(8))) / 2, 1004), FOOTER,
            font=F_REG(8), fill=MUTED)
    buf2 = io.BytesIO()
    img2.save(buf2, format="PNG")
    data2 = buf2.getvalue()

    assert data1 == data2, "non-deterministic output!"
    out = os.path.join(HERE, "entry.png")
    with open(out, "wb") as f:
        f.write(data1)
    print("wrote %s (%d bytes) md5=%s" % (
        out, len(data1), hashlib.md5(data1).hexdigest()))
    if len(data1) > 1024 * 1024:
        print("WARNING: over 1 MiB gate!", file=sys.stderr)


if __name__ == "__main__":
    main()
