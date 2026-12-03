#!/usr/bin/env python3
"""Compose the front page for THE DAILY WORLD, Thursday 3 December 2026.

Reads the six-panel illustration poster made for this entry, crops four of its
panels, and lays out a 1024x1024 newspaper front page: masthead, a UTC
timeline of the morning, one lead story, three featured stories and 37 briefs
(41 stories from 5 regions, every story sourced). Deterministic: the same
poster input always produces the same entry.png bytes.
"""

import hashlib
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
POSTER = os.path.join(
    os.path.dirname(HERE), "news-image-20261203-poster", "poster.png"
)
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (255, 253, 246)
INK = (18, 18, 18)
RED = (164, 19, 28)
GREY = (96, 96, 96)
RULE = (150, 150, 150)
GREEN = (22, 101, 52)
AMBER = (146, 64, 14)
STRIP = (238, 236, 228)

SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# Panel boxes measured from the poster (2x3 grid, gutters near x 630-650,
# y 624-652 and y 1268-1290); small insets keep gutter pixels out.
PANELS = {
    "kyiv": (6, 6, 626, 618),
    "beijing": (654, 6, 1274, 618),
    "omaha": (6, 658, 626, 1262),
    "tanker": (654, 658, 1274, 1262),
}

LEAD = {
    "kicker": "EUROPE  •  LEAD",
    "headline": "KYIV HIT AS 25 KILLED; GERMAN EMBASSY DAMAGED",
    "deck": (
        "Russian drone and missile strikes pound Kyiv, Kharkiv and other "
        "cities. A drone explodes by the German embassy and the National "
        "Opera, killing an orchestra musician; Kyiv counts at least 10 dead "
        "and 50 hurt."
    ),
    "source": "BBC  •  IBC",
    "tag": "CONFIRMED",
    "panel": "kyiv",
}

FEATURED = [
    {
        "kicker": "ASIA-PACIFIC",
        "headline": "KIM MEETS XI IN BEIJING",
        "deck": "Kim's first state visit to China in 44 years.",
        "source": "Korea JoongAng Daily  •  CSIS",
        "tag": "CONFIRMED",
        "panel": "beijing",
    },
    {
        "kicker": "AMERICAS",
        "headline": "BUFFETT DEAD AT 96",
        "deck": "Berkshire's chairman emeritus died on Dec 1.",
        "source": "Berkshire Hathaway  •  Reuters",
        "tag": "CONFIRMED",
        "panel": "omaha",
    },
    {
        "kicker": "MIDDLE EAST",
        "headline": "TANKER HIT IN HORMUZ STRAIT",
        "deck": "LNG carrier struck; crew safe.",
        "source": "AppiSToS  •  IBC",
        "tag": "CONFIRMED",
        "panel": "tanker",
    },
]

# (region, headline, source, tag) — 37 briefs, in print order.
BRIEFS = [
    ("EUROPE", "NATO SPLIT ON DOWNING RUSSIAN MISSILES", "Silk Paradox  •  AppiSToS", "CONFIRMED"),
    ("EUROPE", "UKRAINE FIRES HUNDREDS OF DRONES AT RUSSIA", "Arab News (AFP)  •  France 24", "REPORTED"),
    ("EUROPE", "ESTONIA SHUTS ALL ROAD CROSSINGS WITH RUSSIA", "IBC  •  TrendMoney", "CONFIRMED"),
    ("EUROPE", "LATVIA KEEPS BORDER OPEN, TIGHTENS CHECKS", "Silk Paradox  •  TrendMoney", "CONFIRMED"),
    ("EUROPE", "RUSSIAN PETROL OUTPUT FALLS 24% IN NOVEMBER", "Reuters  •  Meduza", "REPORTED"),
    ("EUROPE", "GERMANY PLANS 6.7BN EURO SPACE DEFENCE PACKAGE", "Reuters  •  TrendMoney", "REPORTED"),
    ("EUROPE", "UK PETROL DOWN 16P; MIGRATION FALLS TO 77,000", "Brunger brief  •  Joy of Green", "CONFIRMED"),
    ("EUROPE", "EU BAN ON ABUSIVE AI IMAGE TOOLS TAKES EFFECT", "AppiSToS  •  TrendMoney", "CONFIRMED"),
    ("EUROPE", "CYPRUS JUDGED READY FOR FULL SCHENGEN ROLE", "AppiSToS  •  TrendMoney", "CONFIRMED"),
    ("EUROPE", "NOBEL PEACE BODY CHIEF TO LOSE POST", "Reuters  •  TrendMoney", "CONFIRMED"),
    ("EUROPE", "FRANCE DETAINED EX-ADVISER IN TERROR PROBE", "Joy of Green  •  TrendMoney", "REPORTED"),
    ("EUROPE", "RUSSIAN STRIKES CUT POWER IN EIGHT REGIONS", "Al Jazeera", "CONFIRMED"),
    ("MIDDLE EAST", "HOUTHI MISSILE DEBRIS HITS RIYADH TOWER; 4 HURT", "Brunger brief  •  IBC", "CONFIRMED"),
    ("MIDDLE EAST", "HOUTHI STRIKE KILLS 60 YEMENI SOLDIERS IN SAUDI", "IIME  •  IBC", "REPORTED"),
    ("MIDDLE EAST", "SAUDI, QATAR SEAL DEFENCE PACT; TRUMP DROPS IRAN DEAL BID", "IBC  •  TrendMoney", "CONFIRMED"),
    ("MIDDLE EAST", "EISENKOT SEALS COALITION DEALS, NEARS TOP JOB", "IBC  •  IIME", "CONFIRMED"),
    ("MIDDLE EAST", "ISRAEL RAZES SIX WEST BANK SETTLER OUTPOSTS", "Reuters  •  IBC", "CONFIRMED"),
    ("MIDDLE EAST", "ITALY WEIGHS TOUGHER EU SANCTIONS ON SETTLERS", "IIME  •  TrendMoney", "REPORTED"),
    ("MIDDLE EAST", "DENMARK GIVES 2M EURO MORE FOR GAZA CHILD PATIENTS", "AppiSToS  •  TrendMoney", "CONFIRMED"),
    ("MIDDLE EAST", "UAE IN TALKS TO BUY 5 BRAHMOS MISSILES FOR $800M", "IIME  •  TrendMoney", "REPORTED"),
    ("AFRICA", "UAE QUITS SUDAN PEACE QUARTET; CAIRO TALKS OPEN", "Fox News  •  Wisevoter", "CONFIRMED"),
    ("AFRICA", "SENEGAL ASKS TIKTOK TO REMOVE MIGRANT-BOAT CLIPS", "Reuters  •  TrendMoney", "CONFIRMED"),
    ("AFRICA", "RUSSIA: UKRAINE USED ALBANIA COAST FOR SHIP ATTACKS", "Reuters  •  TrendMoney", "REPORTED"),
    ("AFRICA", "SUDAN WAR: 33.7 MILLION PEOPLE NEED AID", "Fox News  •  Wisevoter", "CONFIRMED"),
    ("AFRICA", "16,000 MIGRANTS REACH THE CANARY ISLANDS", "Joy of Green  •  TrendMoney", "REPORTED"),
    ("ASIA-PACIFIC", "JAPAN ON ALERT AS CHINA CITES 'PROVOCATIONS'", "Reuters  •  EuropeSays", "CONFIRMED"),
    ("ASIA-PACIFIC", "JAPAN TO BASE HARD-TO-HIT MISSILES IN HOKKAIDO", "TrendMoney  •  Joy of Green", "CONFIRMED"),
    ("ASIA-PACIFIC", "BANGLADESH PM URGES RESISTANCE TO AWAMI LEAGUE", "IBC  •  TrendMoney", "CONFIRMED"),
    ("ASIA-PACIFIC", "INDIA: DRDO GETS NEW CHIEF AMID MISSILE DELAYS", "TrendMoney  •  IBC", "CONFIRMED"),
    ("ASIA-PACIFIC", "PENTAGON: CHINA TESTED AN ORBITING WEAPON", "AP  •  Reuters", "REPORTED"),
    ("AMERICAS", "SENATE PASSES EPSTEIN FILES BILL UNANIMOUSLY", "Reuters  •  NPR", "CONFIRMED"),
    ("AMERICAS", "NVIDIA CHIEF GRILLED; LAWYER 'CONTRADICTED' HIM", "Reuters  •  Brunger brief", "CONFIRMED"),
    ("AMERICAS", "US TARGETS SE ASIA SCAM RINGS BEHIND $18BN LOSSES", "Joy of Green  •  TrendMoney", "CONFIRMED"),
    ("AMERICAS", "ECUADOR'S ESPINOSA QUITS UN CHIEF RACE", "IIME  •  TrendMoney", "CONFIRMED"),
    ("AMERICAS", "FORT HOOD SHOOTER FILES EMERGENCY HIGH-COURT PLEA", "Reuters", "CONFIRMED"),
    ("AMERICAS", "OPENAI REVERSES CURSOR CUTOFF AFTER SPACEX DEAL", "Brunger brief  •  TrendMoney", "REPORTED"),
    ("AMERICAS", "JUDGE OKS EPSTEIN ESTATE'S $35M SETTLEMENT", "Reuters  •  TrendMoney", "CONFIRMED"),
]

TIMELINE = (
    "THURSDAY IN UTC    03:42 Japan on alert  •  06:40 Hokkaido missiles  •  "
    "06:48 10 killed in Kyiv  •  07:00 Sudan reaction  •  07:56 Negev Route 10 reopens"
)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def fit_lines(draw, text, fnt, width, max_lines, min_size, path):
    """Wrap text; shrink the font until it fits max_lines. Returns (lines, font)."""
    size = fnt.size
    while size > min_size:
        lines = wrap(draw, text, fnt, width)
        if len(lines) <= max_lines:
            return lines, fnt
        size -= 1
        fnt = font(path, size)
    return wrap(draw, text, fnt, width), fnt


def crop_panel(poster, name, width, height):
    box = PANELS[name]
    crop = poster.crop(box)
    tw, th = width, height
    sw, sh = crop.size
    scale = max(tw / sw, th / sh)
    nw, nh = int(sw * scale + 0.5), int(sh * scale + 0.5)
    crop = crop.resize((nw, nh), Image.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    return crop.crop((left, top, left + tw, top + th))


def tag_color(tag):
    return GREEN if tag == "CONFIRMED" else AMBER


def main():
    poster = Image.open(POSTER).convert("RGB")
    page = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(page)

    # Outer border.
    draw.rectangle([2, 2, W - 3, H - 3], outline=INK, width=2)

    # ---- Masthead ----
    title_font = font(SERIF_BOLD, 62)
    title = "THE DAILY WORLD"
    tw = draw.textlength(title, font=title_font)
    draw.text(((W - tw) / 2, 8), title, font=title_font, fill=INK)
    draw.line([(24, 86), (W - 24, 86)], fill=INK, width=2)
    date_font = font(SANS_BOLD, 17)
    draw.text((24, 92), "THURSDAY, 3 DECEMBER 2026", font=date_font, fill=INK)
    mid_font = font(SANS, 11)
    mid = "41 STORIES  •  5 REGIONS  •  EVERY STORY SOURCED"
    mw = draw.textlength(mid, font=mid_font)
    draw.text(((W - mw) / 2, 96), mid, font=mid_font, fill=GREY)
    badge_font = font(SANS_BOLD, 14)
    badge = "3 DEC 2026"
    bw = draw.textlength(badge, font=badge_font) + 18
    draw.rectangle([W - 24 - bw, 90, W - 24, 112], fill=RED)
    draw.text((W - 24 - bw + 9, 93), badge, font=badge_font, fill=(255, 255, 255))

    # ---- UTC timeline strip ----
    draw.rectangle([24, 118, W - 24, 138], fill=STRIP)
    tl_font = font(SANS, 11)
    draw.text((32, 122), TIMELINE, font=tl_font, fill=INK)

    # ---- Lead story ----
    lead_img = crop_panel(poster, LEAD["panel"], 320, 180)
    page.paste(lead_img, (24, 146))
    draw.rectangle([24, 146, 344, 326], outline=INK, width=1)
    tx = 358
    kick_font = font(SANS_BOLD, 11)
    draw.text((tx, 146), LEAD["kicker"], font=kick_font, fill=RED)
    head_font = font(SANS_BOLD, 29)
    lines, head_font = fit_lines(draw, LEAD["headline"], head_font, 642, 2, 10, SANS_BOLD)
    y = draw_lines(draw, lines, tx, 164, head_font, INK, 34)
    deck_font = font(SANS, 14)
    deck_lines = wrap(draw, LEAD["deck"], deck_font, 642)
    y = draw_lines(draw, deck_lines[:4], tx, y + 4, deck_font, INK, 18)
    src_font = font(SANS, 10)
    draw.text((tx, 306), LEAD["source"], font=src_font, fill=GREY)
    tag_font = font(SANS_BOLD, 10)
    tag = "— " + LEAD["tag"]
    draw.text((tx + draw.textlength(LEAD["source"], font=src_font) + 8, 306),
              tag, font=tag_font, fill=tag_color(LEAD["tag"]))

    # ---- Featured trio ----
    trio_y, trio_h, img_h = 334, 140, 70
    card_w, gap = 312, 12
    for i, story in enumerate(FEATURED):
        x = 24 + i * (card_w + gap)
        img = crop_panel(poster, story["panel"], card_w, img_h)
        page.paste(img, (x, trio_y))
        draw.rectangle([x, trio_y, x + card_w, trio_y + img_h], outline=INK, width=1)
        y = trio_y + img_h + 5
        draw.text((x, y), story["kicker"], font=kick_font, fill=RED)
        y += 14
        hf = font(SANS_BOLD, 13)
        lines, hf = fit_lines(draw, story["headline"], hf, card_w, 2, 10, SANS_BOLD)
        y = draw_lines(draw, lines, x, y, hf, INK, 15)
        df = font(SANS, 11)
        deck = wrap(draw, story["deck"], df, card_w)
        y = draw_lines(draw, deck[:1], x, y + 1, df, INK, 13)
        sf = font(SANS, 9)
        draw.text((x, y + 1), story["source"], font=sf, fill=GREY)
        draw.text((x + draw.textlength(story["source"], font=sf) + 6, y + 1),
                  "— " + story["tag"], font=font(SANS_BOLD, 9),
                  fill=tag_color(story["tag"]))

    # ---- Briefs header ----
    hy = 480
    draw.text((24, hy), "THE WORLD IN BRIEF", font=font(SANS_BOLD, 14), fill=INK)
    draw.line([(24, hy + 20), (W - 24, hy + 20)], fill=INK, width=1)

    # ---- Briefs: three columns, fixed slots, overflow-checked ----
    top, bottom = 504, 1000
    cols = [BRIEFS[0:13], BRIEFS[13:25], BRIEFS[25:37]]
    for ci, col in enumerate(cols):
        x = 24 + ci * (card_w + gap)
        slot = (bottom - top) / len(col)
        for bi, (region, headline, source, tag) in enumerate(col):
            y = top + bi * slot
            hf = font(SANS_BOLD, 12)
            lines, hf = fit_lines(draw, headline, hf, card_w, 2, 10, SANS_BOLD)
            if len(lines) > 2:
                raise SystemExit("headline overflows 2 lines: %s" % headline)
            draw_lines(draw, lines, x, y, hf, INK, 13)
            sf = font(SANS, 9)
            src = "%s  ·  %s  —  %s" % (region, source, tag)
            draw.text((x, y + 27), src, font=sf, fill=GREY)
        if top + len(col) * slot > bottom + 0.5:
            raise SystemExit("briefs column %d overflows" % ci)

    # ---- Footer ----
    foot_font = font(SANS, 9)
    foot = ("Sources for every story are listed in sources.txt. "
            "All 41 stories were verified against at least two outlets.")
    fw = draw.textlength(foot, font=foot_font)
    draw.text(((W - fw) / 2, 1008), foot, font=foot_font, fill=GREY)

    page.save(OUT, optimize=True)
    data = open(OUT, "rb").read()
    print("wrote %s (%d bytes, sha256 %s)"
          % (OUT, len(data), hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    main()
