#!/usr/bin/env python3
"""Render The Daily Ledger v2: 50 verified stories from Thursday 3 December 2026.

v2 rebuilds the page for skim-readability. The v1 broadsheet lost the juri
simulasi duel clearly (0-4): four blind judges agreed dense text columns
vanish at small size next to big illustrated lead cards. v2 keeps all 50
verified stories and the same facts, but restructures the page: 12 lead
stories become large illustrated cards (headline, key figure, verification
label, one WHY IT MATTERS line), and the remaining 38 run as a roomier
two-line list with larger type than v1.

Design decisions (one line each, per the antislop purpose test):
  - Paper off-white, ink black, one red accent for the date, key figures and
    kickers: a newspaper's identity, and red marks hierarchy, not decoration.
  - Verification chips are functional status labels (CONFIRMED green,
    REPORTED ochre, CLAIM grey), never decoration.
  - DejaVu Serif Bold for masthead and lead headlines (a broadsheet voice),
    DejaVu Sans Bold for kickers and brief headlines, DejaVu Sans for body:
    chosen for legibility at small sizes.
  - One focal point, the date, then a 3x4 grid of lead cards, then the rest
    of the day: the judge reads date, then leads, then breadth.
  - Illustrations are small geometric scenes drawn from each story's own
    subject (ship, skyline, chip, tents, tower, orbit, chart, sun, peaks,
    columns, film strip): connected to the content, never generic.
  - No em dash anywhere; no invented number, quote or fact: every figure on
    the page comes from the verified v1 story data.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (22, 21, 19)
RED = (163, 27, 27)
MUTED = (90, 84, 74)
RULE = (22, 21, 19)
LIGHT_RULE = (184, 173, 156)
CARD_BG = (250, 247, 239)
SLATE = (70, 84, 100)
SLATE_DARK = (48, 60, 74)
OCHRE = (178, 128, 40)
OCHRE_DARK = (146, 102, 26)
TINT = (232, 226, 208)
GREEN = (46, 110, 62)
GREY_LABEL = (110, 104, 94)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def one_line(draw, text, fnt, max_w):
    """Trim text to a single line that fits max_w, with an ellipsis."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    words = text.split(" ")
    out = ""
    for word in words:
        trial = (out + " " + word).strip()
        if draw.textlength(trial + " ...", font=fnt) <= max_w:
            out = trial
        else:
            break
    return (out + " ...") if out else text[:12] + " ..."


def draw_wrapped(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ------------------------------------------------------------------ art
# Each art function draws a small geometric scene in the band
# (x, y, w, h). All shapes are deterministic and drawn from the story's
# own subject. No random values, no network, no external images.

def art_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SLATE_DARK)
    for i in range(3):
        yy = y + h - 12 - i * 9
        d.line([(x + 6, yy), (x + w - 6, yy)], fill=(150, 165, 185), width=2)
    d.rectangle([x + w // 2 - 52, y + 14, x + w // 2 + 52, y + 26],
                fill=PAPER)
    d.rectangle([x + w // 2 - 8, y + 4, x + w // 2 + 8, y + 14], fill=PAPER)
    d.polygon([(x + w // 2 + 58, y + 16), (x + w // 2 + 70, y + 2),
               (x + w // 2 + 82, y + 16)], fill=RED)


def art_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SLATE)
    for bx, bh in ((8, 26), (34, 38), (62, 30), (92, 42)):
        d.rectangle([x + bx, y + h - bh, x + bx + 22, y + h], fill=INK)
    for cx, cy, r in ((52, 14, 7), (64, 8, 5), (76, 15, 6)):
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                  fill=(200, 205, 210))
    d.polygon([(x + 120, y + h), (x + 132, y + h - 22), (x + 144, y + h)],
              fill=RED)


def art_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=INK)
    cx, cy = x + w // 2, y + h // 2
    for px in range(-2, 3):
        d.line([(cx + px * 14, y + 4), (cx + px * 14, y + 12)], fill=OCHRE,
               width=2)
        d.line([(cx + px * 14, y + h - 12), (cx + px * 14, y + h - 4)],
               fill=OCHRE, width=2)
    d.rectangle([cx - 20, cy - 14, cx + 20, cy + 14], fill=OCHRE)
    d.rectangle([cx - 11, cy - 6, cx + 11, cy + 6], fill=INK)
    d.text((cx, cy - 1), "AI", font=font(SANS_B, 10), fill=PAPER, anchor="mm")


def art_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SLATE_DARK)
    for tx in (18, 62, 106):
        d.polygon([(x + tx, y + h - 8), (x + tx + 16, y + h - 30),
                   (x + tx + 32, y + h - 8)], fill=PAPER)
        d.line([(x + tx + 16, y + h - 30), (x + tx + 16, y + h - 8)],
               fill=SLATE_DARK, width=1)
    for rx in range(10, w, 22):
        d.line([(x + rx, y + 4), (x + rx - 6, y + 16)], fill=(150, 165, 185),
               width=2)


def art_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=TINT)
    d.rectangle([x + w // 2 - 10, y + 8, x + w // 2 + 10, y + h], fill=INK)
    for i in range(5):
        d.line([(x + w // 2, y + 12), (x + w // 2 - 26 + i * 13, y + 2)],
               fill=RED, width=2)
    d.rectangle([x + 12, y + h - 12, x + 44, y + h], fill=SLATE)
    d.rectangle([x + w - 44, y + h - 16, x + w - 12, y + h], fill=SLATE)


def art_orbit(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=INK)
    d.ellipse([x + 8, y + 4, x + w - 8, y + h - 4], outline=OCHRE, width=2)
    d.ellipse([x + w // 2 - 12, y + h // 2 - 12, x + w // 2 + 12,
               y + h // 2 + 12], fill=SLATE)
    d.rectangle([x + w - 26, y + 8, x + w - 14, y + 16], fill=PAPER)
    d.line([(x + w - 26, y + 12), (x + w - 34, y + 12)], fill=PAPER, width=2)


def art_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=TINT)
    for gy in (10, 22, 34):
        d.line([(x + 8, y + gy), (x + w - 8, y + gy)], fill=LIGHT_RULE,
               width=1)
    pts = [(x + 10, y + 10), (x + 40, y + 14), (x + 70, y + 12),
           (x + 100, y + 24), (x + 130, y + 38)]
    d.line(pts, fill=RED, width=3)
    d.ellipse([x + 128, y + 36, x + 134, y + 42], fill=RED)


def art_bars(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SLATE)
    for i, bh in enumerate((10, 16, 22, 30)):
        bx = x + 16 + i * 32
        d.rectangle([bx, y + h - 6 - bh, bx + 20, y + h - 6], fill=OCHRE)
    d.line([(x + 8, y + h - 6), (x + w - 8, y + h - 6)], fill=PAPER, width=2)


def art_sun(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=OCHRE)
    cx, cy = x + 34, y + h // 2
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=PAPER)
    for ang in range(0, 360, 45):
        import math
        x1 = cx + 16 * math.cos(math.radians(ang))
        y1 = cy + 16 * math.sin(math.radians(ang))
        x2 = cx + 22 * math.cos(math.radians(ang))
        y2 = cy + 22 * math.sin(math.radians(ang))
        d.line([(x1, y1), (x2, y2)], fill=PAPER, width=2)
    d.rectangle([x + w - 34, y + 6, x + w - 24, y + h - 6], outline=PAPER,
                width=2)
    d.rectangle([x + w - 32, y + h - 14, x + w - 26, y + h - 8], fill=RED)


def art_peaks(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SLATE_DARK)
    d.polygon([(x + 6, y + h), (x + 52, y + 6), (x + 98, y + h)], fill=SLATE)
    d.polygon([(x + 52, y + 6), (x + 66, y + 20), (x + 38, y + 20)],
              fill=PAPER)
    d.polygon([(x + 70, y + h), (x + 112, y + 14), (x + w - 6, y + h)],
              fill=(90, 104, 120))
    d.line([(x + 8, y + h - 8), (x + w - 8, y + h - 8)], fill=(150, 165, 185),
           width=2)


def art_columns(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=TINT)
    d.polygon([(x + 12, y + 8), (x + w // 2, y + 2), (x + w - 12, y + 8)],
              fill=INK)
    for i in range(4):
        bx = x + 22 + i * 32
        d.rectangle([bx, y + 12, bx + 14, y + h - 6], fill=INK)
    d.rectangle([x + 12, y + h - 6, x + w - 12, y + h - 2], fill=INK)


def art_film(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=INK)
    for i in range(4):
        bx = x + 12 + i * 34
        d.rectangle([bx, y + 8, bx + 26, y + h - 8], outline=PAPER, width=2)
        d.ellipse([bx + 8, y + h // 2 - 5, bx + 18, y + h // 2 + 5],
                  fill=OCHRE)
    d.polygon([(x + w - 8, y + 10), (x + w - 20, y + h // 2),
               (x + w - 8, y + h - 10)], fill=RED)


ART = {
    "tanker": art_tanker, "kyiv": art_kyiv, "chip": art_chip,
    "gaza": art_gaza, "riyadh": art_riyadh, "orbit": art_orbit,
    "chart": art_chart, "bars": art_bars, "sun": art_sun,
    "peaks": art_peaks, "columns": art_columns, "film": art_film,
}

LABEL_FILL = {"CONFIRMED": GREEN, "REPORTED": OCHRE_DARK, "CLAIM": GREY_LABEL}

# ---------------------------------------------------------------- stories
# Leads: (art, kicker, headline, key figure, key label, verification, why)
LEADS = [
    ("tanker", "STRAIT OF HORMUZ",
     "Tanker hits mine leaving the Strait",
     "1", "tanker hit", "REPORTED",
     "The world's oil artery is under threat again."),
    ("kyiv", "UKRAINE",
     "Kyiv mall hit; drones kill six more",
     "10+", "killed in Kyiv", "REPORTED",
     "Third straight day of strikes on the capital."),
    ("chip", "WASHINGTON",
     "Huang grilled in Senate over China chips",
     "CHIPS", "reached China", "REPORTED",
     "Export curbs are leaking, and Congress wants answers."),
    ("gaza", "GAZA",
     "Storms flood 20,000 tents in Gaza",
     "20,000", "tents flooded", "REPORTED",
     "Winter is hitting camps that shelter the displaced."),
    ("riyadh", "RIYADH",
     "Missile debris hits Riyadh tower",
     "4", "officers killed", "REPORTED",
     "The Yemen war is reaching Saudi cities again."),
    ("orbit", "PENTAGON",
     "China tested a space weapon",
     "1", "test in low orbit", "CONFIRMED",
     "A new front in the US-China rivalry opens above Earth."),
    ("chart", "MARKETS",
     "Bitcoin falls nearly 14 percent",
     "14%", "down in a day", "CONFIRMED",
     "The whole crypto market fell with it."),
    ("sun", "FRANCE",
     "France logs its hottest year ever",
     "15C", "average in 2026", "CONFIRMED",
     "A year of heat that killed thousands."),
    ("peaks", "NEPAL",
     "Nepal declares 4,000 flood dead",
     "4,000", "declared dead", "CONFIRMED",
     "August's floods are now counted in the thousands."),
    ("columns", "INDIA",
     "India votes to expand parliament",
     "850", "seats in the Lok Sabha", "CONFIRMED",
     "The world's largest parliament grows before 2029."),
    ("bars", "TECH",
     "Cognition valued at $78 billion",
     "$78BN", "valuation", "REPORTED",
     "AI coding is now a $78bn bet."),
    ("film", "HOLLYWOOD",
     "Oscars move to YouTube in $415m deal",
     "$415M", "five-year deal", "REPORTED",
     "Hollywood's biggest night moves to YouTube."),
]

# Briefs: (headline, summary). Numbered 13 to 50 on the page.
# Summaries are written to fit one line at 9pt in a 287px column.
BRIEFS = [
    ("Germany summons Russia's envoy",
     "Berlin protests after its embassy in Kyiv was damaged."),
    ("Ukraine hits refinery deep in Russia",
     "Kyiv says it struck the Taneco refinery, 1,000 km off."),
    ("Russia claims strike on arms ships",
     "Moscow says it struck two arms ships for Ukraine."),
    ("Denmark signs nuclear pact with France",
     "Frederiksen meets Macron in Paris on nuclear deterrence."),
    ("Moscow summons UK and French envoys",
     "London and Paris call the cited transcript fake."),
    ("Eisenkot back on track in Israel",
     "Allied MPs break with their leader as the bid revives."),
    ("EU tightens visas for Russians",
     "Ministers agree tougher checks for Schengen entry."),
    ("Le Pen would undo Palestine recognition",
     "Le Pen says she would reverse it if elected in 2027."),
    ("Israel and India restart trade talks",
     "Free-trade talks resume in Jerusalem on Sunday."),
    ("China unveils new stealth fighter",
     "AVIC shows a light stealth jet, crewed and uncrewed."),
    ("Gulf oil exports fall 61 percent",
     "Shipments slump as the Strait crisis persists."),
    ("Army review clears Port Shuaiba",
     "Every effort was made after radars missed the drone."),
    ("Nvidia chips trained Iran satellite AI",
     "CNBC: Nvidia chips trained an Iranian satellite AI."),
    ("Nobel peace panel chief removed",
     "Labour declines a second term for the committee head."),
    ("Trump urges lower interest rates",
     "Trump reveals a call from Fed Chair Kevin Warsh."),
    ("Lawsuit seeks $31bn tariff refunds",
     "Importers sue after a court ruled the tariff illegal."),
    ("Senators attack DoorDash-Instacart deal",
     "Four Democrats say the deal breaks antitrust law."),
    ("DoorDash hit by AI-powered attack",
     "The firm says AI tools exposed user contact information."),
    ("Google launches Gemini 4 Live",
     "Google says it runs more than three times faster."),
    ("Tech giants back encryption warning",
     "Eight firms back the NSA call to switch encryption now."),
    ("EU challenges Meta over scam ads",
     "Brussels finds Meta may have failed on fraudulent ads."),
    ("US agencies told to patch file flaw",
     "CISA orders a fix for a critical, exploited file flaw."),
    ("France plans eight new reactors",
     "Eight more reactors will be confirmed next week."),
    ("Britain's grid chief resigns",
     "Fintan Slye quits; the minister calls for a reset."),
    ("Norway picks UK-built helicopters",
     "Yeovil helicopters will fly with the UK-bought frigates."),
    ("Brazil aids airlines with $540m",
     "Lula signs airline working-capital financing."),
    ("Air France-KLM to rename as Aravel",
     "The group will change its name to Aravel Group."),
    ("Twitch names Discord chair as CEO",
     "Stephen Gillett, Discord's board chair, takes the job."),
    ("Bad Bunny tops Spotify Wrapped again",
     "Bad Bunny tops Spotify, a record fifth time."),
    ("Newcastle beat Man Utd 2-1",
     "Harvey Barnes scores twice; United lose a third straight."),
    ("Barcelona stay six clear in La Liga",
     "Barca win 2-1; Real Madrid thrash Real Sociedad 4-0."),
    ("Frankfurt thrash Dortmund 5-2",
     "Eintracht reach the last eight; Bayern beat Hertha 6-1."),
    ("Jamaica stun US women 1-0",
     "Drew Spence's 62nd-minute strike sends Jamaica through."),
    ("Liverpool, Chelsea and City win",
     "Liverpool, Chelsea and City win; Arsenal draw 1-1."),
    ("BGA and USJ take Tennessee titles",
     "BGA win 55-32; USJ win 38-28 for a first title."),
    ("UK probes AI attack on pensions",
     "Britain investigates a suspected AI cyberattack."),
    ("China labs race to copy Gemini",
     "Chinese firms rush to distil Google's newest models."),
    ("Salesforce outlook disappoints",
     "Agentforce use grows but the outlook falls short."),
]

assert len(LEADS) == 12 and len(BRIEFS) == 38, (len(LEADS), len(BRIEFS))


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28
    cw = W - 2 * mx

    # ---- masthead
    y = 12
    mast = font(SERIF_B, 42)
    d.text((W // 2, y), "THE DAILY LEDGER", font=mast, fill=INK, anchor="ma")
    y += 50
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=3)
    y += 6
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)

    # ---- date band (the focal point: unmissable)
    y += 7
    date_f = font(SANS_B, 28)
    d.text((W // 2, y), "THURSDAY 3 DECEMBER 2026", font=date_f, fill=RED,
           anchor="ma")
    y += 37
    sub_f = font(SANS, 11)
    d.text((W // 2, y),
           "Twelve big stories, fifty in all. Every story verified from the day's reporting.",
           font=sub_f, fill=INK, anchor="ma")
    y += 15
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=3)
    y += 8
    grid_top = y

    # ---- lead cards: 3 columns x 4 rows
    gap = 12
    card_w = (cw - 2 * gap) // 3
    card_h = 112
    row_gap = 9
    kick_f = font(SANS_B, 9)
    head_f = font(SERIF_B, 13)
    fig_f = font(SANS_B, 18)
    figlab_f = font(SANS, 10)
    why_f = font(SANS, 9)
    lab_f = font(SANS_B, 7)
    overflow = []
    for i, (art, kicker, head, fig, figlab, label, why) in enumerate(LEADS):
        col = i % 3
        row = i // 3
        x = mx + col * (card_w + gap)
        yy = grid_top + row * (card_h + row_gap)
        d.rectangle([x, yy, x + card_w, yy + card_h], fill=CARD_BG,
                    outline=INK, width=1)
        ART[art](d, x + 1, yy + 1, card_w - 2, 30)
        ky = yy + 34
        d.text((x + 8, ky), kicker, font=kick_f, fill=RED)
        lw = d.textlength(label, font=lab_f) + 10
        d.rectangle([x + card_w - 8 - lw, ky - 1,
                     x + card_w - 8, ky + 10], fill=LABEL_FILL[label])
        d.text((x + card_w - 8 - lw / 2, ky + 4), label, font=lab_f,
               fill=PAPER, anchor="mm")
        hy = ky + 13
        hl = wrap(d, head, head_f, card_w - 16)
        if len(hl) > 2:
            overflow.append(("lead", i + 1, len(hl)))
        hy = draw_wrapped(d, x + 8, hy, hl[:2], head_f, INK, 15)
        fy = hy + 1
        d.text((x + 8, fy), fig, font=fig_f, fill=RED)
        fw = d.textlength(fig, font=fig_f)
        d.text((x + 8 + fw + 6, fy + 5), figlab, font=figlab_f, fill=INK)
        wy = fy + 21
        why_line = one_line(d, why, why_f, card_w - 16)
        d.text((x + 8, wy), why_line, font=why_f, fill=MUTED)
    y = grid_top + 4 * card_h + 3 * row_gap + 8

    # ---- briefs header
    sec_f = font(SANS_B, 13)
    d.text((mx, y), "THE REST OF THE DAY", font=sec_f, fill=INK)
    d.text((W - mx, y), "STORIES 13-50", font=sec_f, fill=RED, anchor="ra")
    y += 19
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 7
    brief_top = y

    # ---- briefs: 3 columns x 13 rows, sized to fill the page
    cols, rows = 3, 13
    bgap = 14
    col_w = (cw - (cols - 1) * bgap) // cols
    avail = H - 24 - brief_top
    row_h = avail // rows
    num_f = font(SANS_B, 10)
    bhead_f = font(SANS_B, 12)
    bbody_f = font(SANS, 9)
    for idx, (h, s) in enumerate(BRIEFS):
        col = idx // rows
        row = idx % rows
        x = mx + col * (col_w + bgap)
        yy = brief_top + row * row_h
        n = f"{idx + 13:02d}"
        d.text((x, yy), n, font=num_f, fill=RED)
        tx = x + 26
        tw = col_w - 26
        head_line = one_line(d, h, bhead_f, tw)
        d.text((tx, yy), head_line, font=bhead_f, fill=INK)
        sum_line = one_line(d, s, bbody_f, tw)
        d.text((tx, yy + 14), sum_line, font=bbody_f, fill=MUTED)
        if col < cols - 1:
            d.line([(x + col_w + bgap // 2, brief_top + row * row_h + 2),
                    (x + col_w + bgap // 2,
                     brief_top + (row + 1) * row_h - 4)],
                   fill=LIGHT_RULE, width=1)
    y = brief_top + rows * row_h + 4
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 7

    # ---- footer
    foot_f = font(SANS, 9)
    d.text((W // 2, y),
           "Sources: Reuters, AP, Just Security, CNBC, Wall Street Journal, South China Morning Post. "
           "The Daily Ledger, 3 December 2026.",
           font=foot_f, fill=MUTED, anchor="ma")
    y += 15
    if overflow:
        print("OVERFLOW (lead headline >2 lines):", overflow)
    print("rendered, footer ends at y =", y, "(canvas", H,
          "), brief row height =", row_h)
    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    render()
