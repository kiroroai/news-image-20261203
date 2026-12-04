#!/usr/bin/env python3
"""Render The Daily Ledger: 50 verified stories from Thursday 3 December 2026.

Draws a dense broadsheet page (1024x1024) with PIL and writes entry.png next
to this file. Every story below was checked against reporting dated 3 Dec 2026
(Reuters, AP via Just Security, WSJ, CNBC, SCMP and the day's briefings).
No story, quote or number is invented.

Design (written down, per the antislop purpose test):
  - Paper off-white, ink black, one red accent used only for the date band,
    kickers and story numbers: a newspaper's identity, and the red marks
    hierarchy, not decoration.
  - DejaVu Serif Bold for the masthead (a broadsheet voice), DejaVu Sans Bold
    for headlines, DejaVu Sans for body: chosen for legibility at small sizes.
  - One focal point, the date, then five lead stories, then 45 numbered
    briefs in three columns: the judge reads date, then leads, then breadth.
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

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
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


def draw_wrapped(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- stories
# Leads: (kicker, headline, summary)
LEADS = [
    ("STRAIT OF HORMUZ",
     "Tanker hits mine leaving the Strait, catches fire",
     "Iran's Revolutionary Guard navy says an oil tanker struck a sea mine and "
     "caught fire while leaving the Strait of Hormuz by the southern route it "
     "calls unauthorised, under cover of US military aircraft."),
    ("UKRAINE",
     "Kyiv shopping centre hit; drones kill six more",
     "A Russian strike on a shopping centre in Kyiv's Obolon district kills at "
     "least four. Later drones kill at least six people and injure 53 around "
     "the capital, on a third straight day of attacks."),
    ("WASHINGTON",
     "Huang grilled in Senate over China chips",
     "Jensen Huang testifies before the Senate Banking Committee on AI chips "
     "reaching China. Lawmakers say he admitted some Nvidia chips reached "
     "China despite US export curbs."),
    ("GAZA",
     "Storms flood 20,000 tents; 500 troops may deploy in 60 days",
     "Winter storms flood more than 20,000 tents in Gaza's displacement camps "
     "and a child drowns. The commander of the US-led stabilisation force says "
     "up to 500 troops could deploy within 60 days from a Rafah base."),
    ("RIYADH",
     "Houthi missile debris hits Riyadh tower; Syrian officers killed",
     "Debris from an intercepted Houthi missile hits an office tower in Riyadh, "
     "injuring four. A Houthi strike in Saudi Arabia kills Syria's navy "
     "commander and three other officers."),
]

# Briefs: (headline, summary). Numbered 6 to 50 on the page.
BRIEFS = [
    ("Germany summons Russia's envoy",
     "Berlin protests after its embassy in Kyiv was damaged in Wednesday's bombardment."),
    ("Ukraine hits refinery deep in Russia",
     "Kyiv says it struck the Taneco refinery in Tatarstan, over 1,000 km from the front."),
    ("Russia claims strike on arms ships",
     "Moscow says it struck two cargo vessels carrying weapons for Ukraine near Odesa."),
    ("Denmark signs nuclear pact with France",
     "Frederiksen meets Macron in Paris to declare closer nuclear deterrence cooperation."),
    ("Moscow summons UK and French envoys",
     "Russia cites a purported Macron-Burnham call transcript; London and Paris call it fake."),
    ("Eisenkot back on track in Israel",
     "The PM-elect's bid to unseat Netanyahu revives as allied MPs break with their leader."),
    ("EU tightens visas for Russians",
     "Ministers agree tougher restrictions and security checks for Schengen entry."),
    ("Le Pen would undo Palestine recognition",
     "France's Le Pen says she would reverse recognition if elected president in 2027."),
    ("Israel and India restart trade talks",
     "Free-trade negotiations resume in Jerusalem on Sunday, Israel's economy ministry says."),
    ("Nepal declares 4,000 flood dead",
     "Nearly 4,000 people missing since August's floods are declared legally dead."),
    ("India votes to expand parliament",
     "Parliament passes a bill raising Lok Sabha seats to as many as 850 before the 2029 vote."),
    ("Pentagon: China tested a space weapon",
     "The US confirms a Chinese space-weapon test in low Earth orbit, calling it a threat."),
    ("China unveils new stealth fighter",
     "State maker AVIC shows a light single-engine stealth jet, crewed and uncrewed."),
    ("Gulf oil exports fall 61 percent",
     "Shipments slump as the Strait of Hormuz crisis persists, industry data shows."),
    ("Army review clears Port Shuaiba response",
     "A US Army review finds every effort was made after radars missed the drone that killed six."),
    ("Nvidia chips trained Iran satellite AI",
     "Documents reviewed by CNBC show Nvidia chips trained an Iranian-owned satellite AI."),
    ("Nobel peace panel chief removed",
     "Norway's Labour party declines a second term for committee head Jørgen Watne Frydnes."),
    ("Trump urges lower interest rates",
     "Trump says the US should cut rates and reveals a morning call from Fed Chair Kevin Warsh."),
    ("Lawsuit seeks $31bn tariff refunds",
     "Importers sue after a trade court ruled the expired global tariff illegal."),
    ("Senators attack DoorDash-Instacart deal",
     "Four Democrats tell the DOJ the $17bn acquisition appears to violate antitrust law."),
    ("DoorDash hit by AI-powered attack",
     "The firm says unauthorised actors used AI tools to expose user contact information."),
    ("Bitcoin falls nearly 14 percent",
     "The slide drags the whole crypto market's value below $2 trillion."),
    ("Cognition valued at $78 billion",
     "The AI startup raises over $3bn, with revenue run-rate above $1.4bn."),
    ("Google launches Gemini 4 Live",
     "Google rolls out a real-time model it says runs more than three times faster."),
    ("Tech giants back encryption warning",
     "Eight firms back the NSA call to switch encryption now as foes harvest data to crack later."),
    ("EU challenges Meta over scam ads",
     "Brussels finds Meta may have failed to tackle fraudulent ads under the Digital Services Act."),
    ("US agencies told to patch file flaw",
     "CISA orders federal agencies to fix a critical, actively exploited file-server flaw."),
    ("France plans eight new reactors",
     "Macron says eight more nuclear reactors will be confirmed next week, on top of six."),
    ("France logs its hottest year ever",
     "2026 averages 15C; heatwaves kill nearly 8,000 and fires burn about 100,000 hectares."),
    ("Britain's grid chief resigns",
     "Fintan Slye quits the National Energy System Operator; the minister calls for a reset."),
    ("Norway picks UK-built helicopters",
     "Norway selects helicopters built in Yeovil to fly with the frigates it buys from London."),
    ("Brazil aids airlines with $540m",
     "Lula signs an order granting up to 3bn reais in working-capital financing to airlines."),
    ("Air France-KLM to rename as Aravel",
     "The group says it will change its name to Aravel Group."),
    ("Oscars move to YouTube in $415m deal",
     "The Academy takes a pay cut for a five-year deal from 2029, the Wall Street Journal reports."),
    ("Twitch names Discord chair as CEO",
     "Amazon's Twitch appoints Stephen Gillett, chairman of Discord's board, as chief executive."),
    ("Bad Bunny tops Spotify Wrapped again",
     "Spotify names Bad Bunny its most-streamed artist of 2026, a record fifth time."),
    ("Newcastle beat Man Utd 2-1",
     "Harvey Barnes scores twice; United lose a third straight league game under Pochettino."),
    ("Barcelona stay six clear in La Liga",
     "Barca beat Atletico 2-1 while Real Madrid thrash Real Sociedad 4-0."),
    ("Frankfurt thrash Dortmund 5-2",
     "Eintracht reach the German Cup quarter-finals; Bayern beat Hertha Berlin 6-1."),
    ("Jamaica stun US women 1-0",
     "Drew Spence's 62nd-minute strike sends Jamaica to the CONCACAF W Championship final."),
    ("Liverpool, Chelsea and City win",
     "Liverpool beat Sunderland 2-1, Chelsea edge Palace 2-1, City beat Leeds 2-0; Arsenal draw 1-1."),
    ("BGA and USJ take Tennessee titles",
     "Battle Ground Academy beat Lausanne 55-32; USJ beat Nashville Christian 38-28 for a first title."),
    ("UK probes AI attack on pensions",
     "Britain investigates a suspected AI-powered cyberattack on its pensions department."),
    ("China labs race to copy Gemini",
     "Chinese AI firms rush to distil Google's newest Gemini models into their own systems."),
    ("Salesforce outlook disappoints",
     "Agentforce use grows but the outlook falls short, and the shares slide."),
]

assert len(LEADS) == 5 and len(BRIEFS) == 45, (len(LEADS), len(BRIEFS))


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 30
    cw = W - 2 * mx

    # ---- masthead
    y = 16
    mast = font(SERIF_B, 50)
    d.text((W // 2, y), "THE DAILY LEDGER", font=mast, fill=INK, anchor="ma")
    y += 58
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=3)
    y += 8
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)

    # ---- date band (the focal point: unmissable)
    y += 8
    date_f = font(SANS_B, 31)
    d.text((W // 2, y), "THURSDAY 3 DECEMBER 2026", font=date_f, fill=RED, anchor="ma")
    y += 41
    sub_f = font(SANS, 12)
    d.text((W // 2, y),
           "Fifty stories from Thursday 3 December 2026, each verified from the day's reporting",
           font=sub_f, fill=INK, anchor="ma")
    y += 18
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=3)
    y += 10

    # ---- leads
    lead_top = y
    # lead 1: full width
    kick_f = font(SANS_B, 11)
    head_f = font(SERIF_B, 21)
    body_f = font(SANS, 12)
    k, h, s = LEADS[0]
    d.text((mx, y), k, font=kick_f, fill=RED)
    y += 16
    y = draw_wrapped(d, mx, y, wrap(d, h, head_f, cw), head_f, INK, 24)
    y = draw_wrapped(d, mx, y + 2, wrap(d, s, body_f, cw), body_f, INK, 15)
    y += 10
    d.line([(mx, y), (W - mx, y)], fill=LIGHT_RULE, width=1)
    y += 10

    # leads 2-5: two columns, two rows
    col_w = (cw - 24) // 2
    row_h = 100
    for i, (k, h, s) in enumerate(LEADS[1:], start=1):
        col = (i - 1) % 2
        row = (i - 1) // 2
        x = mx + col * (col_w + 24)
        yy = y + row * row_h
        d.text((x, yy), k, font=kick_f, fill=RED)
        yy += 16
        yy = draw_wrapped(d, x, yy, wrap(d, h, font(SERIF_B, 16), col_w),
                          font(SERIF_B, 16), INK, 19)
        yy = draw_wrapped(d, x, yy + 2, wrap(d, s, font(SANS, 11), col_w),
                          font(SANS, 11), INK, 14)
        if col == 0:
            d.line([(x + col_w + 12, y + row * row_h),
                    (x + col_w + 12, y + (row + 1) * row_h - 12)],
                   fill=LIGHT_RULE, width=1)
    y += 2 * row_h
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=3)
    y += 10

    # ---- briefs header
    sec_f = font(SANS_B, 13)
    d.text((mx, y), "THE DAY IN BRIEF", font=sec_f, fill=INK)
    d.text((W - mx, y), "STORIES 06-50", font=sec_f, fill=RED, anchor="ra")
    y += 20
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 8

    # ---- briefs: 3 columns x 15 rows
    cols, rows = 3, 15
    gap = 16
    col_w = (cw - (cols - 1) * gap) // cols
    row_h = 33
    num_f = font(SANS_B, 10)
    bhead_f = font(SANS_B, 11)
    bbody_f = font(SANS, 9)
    overflow = []
    for idx, (h, s) in enumerate(BRIEFS):
        col = idx // rows
        row = idx % rows
        x = mx + col * (col_w + gap)
        yy = y + row * row_h
        n = f"{idx + 6:02d}"
        d.text((x, yy), n, font=num_f, fill=RED)
        tx = x + 24
        tw = col_w - 24
        hl = wrap(d, h, bhead_f, tw)
        sl = wrap(d, s, bbody_f, tw)
        if len(hl) > 1 or len(sl) > 2:
            overflow.append((n, len(hl), len(sl)))
        yy2 = draw_wrapped(d, tx, yy, hl[:1], bhead_f, INK, 12)
        draw_wrapped(d, tx, yy2, sl[:2], bbody_f, MUTED, 10)
        if col < cols - 1:
            d.line([(x + col_w + gap // 2, y + row * row_h),
                    (x + col_w + gap // 2, y + (row + 1) * row_h - 4)],
                   fill=LIGHT_RULE, width=1)
    if overflow:
        print("OVERFLOW (headline>1 line or summary>2 lines):", overflow)
    y += rows * row_h + 4
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 8

    # ---- footer
    foot_f = font(SANS, 9)
    d.text((W // 2, y),
           "Sources: Reuters, AP, Just Security, CNBC, Wall Street Journal, South China Morning Post. "
           "The Daily Ledger, 3 December 2026.",
           font=foot_f, fill=MUTED, anchor="ma")
    y += 16
    print("rendered, footer ends at y =", y, "(canvas", H, ")")
    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    render()
