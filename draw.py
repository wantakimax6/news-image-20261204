#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page as a 1024x1024 PNG.

Pure PIL drawing with system DejaVu fonts. No network, no randomness:
running it twice writes byte-identical output. The stories below were
researched from AP / Reuters / BBC reporting of Friday 4 December 2026
and are all events that happened, or were first reported, on that day.
"""
import hashlib

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (18, 18, 18)
RED = (139, 26, 26)
GREY = (96, 92, 82)
RULE = (58, 56, 48)
SKY_TOP = (16, 32, 56)
HORIZON = (198, 96, 32)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)   # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)           # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)     # noqa: E731

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

M = 26            # outer margin
CW = W - 2 * M    # 972 content width


def wrap(text, fnt, width):
    """Greedy word wrap to a pixel width; returns the lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def hrule(y, w=2):
    d.line([(M, y), (W - M, y)], fill=RULE, width=w)


def tag(text, x, y, size=13):
    d.text((x, y), text, font=SANS_B(size), fill=RED)


def headline(text, x, y, width, size=21, leading=26):
    f = SERIF_B(size)
    for ln in wrap(text, f, width):
        d.text((x, y), ln, font=f, fill=INK)
        y += leading
    return y


def body(text, x, y, width, size=15, leading=20):
    f = SANS(size)
    for ln in wrap(text, f, width):
        d.text((x, y), ln, font=f, fill=INK)
        y += leading
    return y


def story(x, y, width, tag_text, head, text, head_size=21, head_lead=26,
          body_size=15, body_lead=20):
    tag(tag_text, x, y)
    y = headline(head, x, y + 19, width, size=head_size, leading=head_lead)
    y = body(text, x, y + 5, width, size=body_size, leading=body_lead)
    return y


# ---------------------------------------------------------------- masthead
mast = "THE WORLD IN ONE DAY"
mf = SERIF_B(60)
mw = d.textlength(mast, font=mf)
d.text(((W - mw) / 2, 14), mast, font=mf, fill=INK)
hrule(92, 3)

date = "FRIDAY, 4 DECEMBER 2026"
df = SERIF_B(29)
dw = d.textlength(date, font=df)
d.text(((W - dw) / 2, 100), date, font=df, fill=RED)
sub = "THE DAY'S NEWS FROM EVERY CORNER OF THE EARTH  •  19 STORIES, ONE PAGE"
sf = SANS(13)
sw = d.textlength(sub, font=sf)
d.text(((W - sw) / 2, 136), sub, font=sf, fill=GREY)
hrule(158, 2)

# ---------------------------------------------------------------- lead art
# A dusk scene over Papua: smoke rising from the hills as night falls.
AX0, AY0, AX1, AY1 = 640, 170, 998, 364
for yy in range(AY0, AY1):
    t = (yy - AY0) / (AY1 - AY0)
    r = int(SKY_TOP[0] + (HORIZON[0] - SKY_TOP[0]) * t * t)
    g = int(SKY_TOP[1] + (HORIZON[1] - SKY_TOP[1]) * t * t)
    b = int(SKY_TOP[2] + (HORIZON[2] - SKY_TOP[2]) * t * t)
    d.line([(AX0, yy), (AX1, yy)], fill=(r, g, b))
# low pale sun, upper left so it stays clear of the smoke
d.ellipse([AX0 + 48, AY0 + 52, AX0 + 92, AY0 + 96], fill=(244, 214, 150))
# far ridge
d.polygon([(AX0, AY1 - 52), (AX0 + 90, AY1 - 112), (AX0 + 180, AY1 - 62),
           (AX0 + 268, AY1 - 122), (AX1, AY1 - 58), (AX1, AY1 - 52)],
          fill=(38, 44, 66))
# near ridge
d.polygon([(AX0, AY1 - 30), (AX0 + 70, AY1 - 80), (AX0 + 150, AY1 - 34),
           (AX0 + 240, AY1 - 88), (AX1, AY1 - 36), (AX1, AY1 - 30)],
          fill=(20, 24, 38))
# smoke plumes rising from the valley, drifting as they climb
for cx, base, hgt in [(AX0 + 150, AY1 - 40, 88), (AX0 + 240, AY1 - 34, 112),
                      (AX0 + 320, AY1 - 38, 80)]:
    for i in range(5):
        yy = base - i * (hgt // 5)
        rr = 6 + i * 3
        d.ellipse([cx + i * 4 - rr, yy - rr, cx + i * 4 + rr, yy + rr],
                  fill=(118, 114, 108))
    # ember glow at the plume's foot
    d.ellipse([cx - 8, base - 6, cx + 8, base + 10], fill=(226, 110, 24))
# small flames at the foot of the hills
for cx in (AX0 + 150, AX0 + 240, AX0 + 320):
    d.polygon([(cx - 12, AY1 - 30), (cx, AY1 - 58), (cx + 12, AY1 - 30)],
              fill=(226, 110, 24))
    d.polygon([(cx - 6, AY1 - 30), (cx, AY1 - 46), (cx + 6, AY1 - 30)],
              fill=(244, 196, 66))
# caption bar
d.rectangle([AX0, AY1 - 26, AX1, AY1], fill=(12, 12, 12))
d.text((AX0 + 10, AY1 - 21), "JAYAPURA, PAPUA", font=SANS_B(13),
       fill=(248, 244, 232))

# ---------------------------------------------------------------- lead story
y = 170
tag("INDONESIA  •  LEAD", M, y)
y = headline("PAPUA RIOTS KILL AT LEAST 62 AS THOUSANDS FLEE",
             M, y + 21, 596, size=31, leading=37)
y = body("Police say at least 62 people have been killed and 69 injured in "
         "days of rioting across Indonesia's Papua region, and more than "
         "11,000 people have fled their homes.",
         M, y + 8, 596, size=16, leading=22)
print("lead ends at y =", y)
hrule(372, 2)

# ---------------------------------------------------------------- row two
COL = (CW - 24) // 2   # 474
y = 384
e1 = story(M, y, COL, "RUSSIA",
           "FIRE AT NUCLEAR ARMS CENTRE KILLS FIVE",
           "Five staff die in a fire at the Federal Nuclear Centre in "
           "Sarov, Russia's main nuclear weapons research site. Officials "
           "say radiation is normal.")
e2 = story(M + COL + 24, y, COL, "VENEZUELA",
           "EXILED LEADER GONZÁLEZ COMES HOME",
           "Opposition leader Edmundo González lands in Venezuela after "
           "two years in exile in Spain, greeted by crowds and by Nobel "
           "laureate María Corina Machado.")
y = max(e1, e2)
print("row two ends at y =", y)
hrule(y + 10, 2)

# ---------------------------------------------------------------- row three
THIRD = (CW - 48) // 3   # 308
x2 = M + THIRD + 24
x3 = x2 + THIRD + 24
y = y + 24
e1 = story(M, y, THIRD, "RUSSIA – EUROPE",
           "KREMLIN READS OUT 'FAKE' LEADERS' CALL",
           "Moscow calls a transcript of a Burnham–Macron call real. "
           "London and Paris call it fake; Russia summons both envoys.",
           head_size=20, head_lead=25, body_size=14, body_lead=19)
e2 = story(x2, y, THIRD, "SOUTH KOREA",
           "YOON'S SENTENCE CUT TO 23 YEARS",
           "An appeals court cuts ex-president Yoon Suk Yeol's term to 23 "
           "years over drones flown above North Korea.",
           head_size=20, head_lead=25, body_size=14, body_lead=19)
e3 = story(x3, y, THIRD, "MIDDLE EAST",
           "HOUTHI STRIKE KILLS SYRIA'S NAVY CHIEF",
           "Yemen's Houthis hit a base in Saudi Arabia, killing Syria's "
           "navy commander and three officers, officials tell AP.",
           head_size=20, head_lead=25, body_size=14, body_lead=19)
y = max(e1, e2, e3)
print("row three ends at y =", y)
hrule(y + 10, 2)

# ---------------------------------------------------------------- row four
y = y + 24
e1 = story(M, y, THIRD, "MARKETS",
           "AI FEARS SINK STOCKS AND BITCOIN",
           "Doubts over AI spending hit markets: Tokyo -2.7%, Hong Kong "
           "-1.72%, Bitcoin -3.16%. Oil and gold fall too.",
           head_size=20, head_lead=25, body_size=14, body_lead=19)
e2 = story(x2, y, THIRD, "MIGRATION",
           "SENEGAL BOAT TRAGEDY KILLS OVER 100",
           "Over 100 migrants are dead or missing after boats capsize off "
           "Bargny, Senegal, bound for the Canary Islands.",
           head_size=20, head_lead=25, body_size=14, body_lead=19)
e3 = story(x3, y, THIRD, "SPACE",
           "GAIA MAPS THE MILKY WAY IN RECORD DETAIL",
           "Europe's Gaia telescope releases its sharpest map of the galaxy "
           "yet, with thousands of exoplanet candidates.",
           head_size=20, head_lead=25, body_size=14, body_lead=19)
y = max(e1, e2, e3)
print("row four ends at y =", y)
hrule(y + 10, 2)

# ---------------------------------------------------------------- the day in brief
y = y + 24
d.text((M, y), "THE DAY IN BRIEF", font=SANS_B(13), fill=RED)
brief_left = [
    ("NEPAL", "3,915 flood-missing people declared dead."),
    ("GERMANY", "Summons Russian envoy over Kyiv embassy drone strike."),
    ("SERBIA", "Vucic's party to boycott presidential election."),
    ("EU", "Anti-subsidy duties on China tyres and paper."),
    ("INDIA", "Fake liquor kills at least 15 in Odisha."),
]
brief_right = [
    ("USA", "Trump at TSMC groundbreaking in Arizona."),
    ("NVIDIA", "Huang grilled in Senate over China chips."),
    ("GAZA", "500-strong force to deploy within two months."),
    ("HAITI", "Forces retake sites from gangs."),
    ("SPORT", "Chiefs beat Rams 17-10 in Los Angeles."),
]
by = y + 18
for i in range(5):
    for col_x, items in ((M, brief_left), (M + COL + 24, brief_right)):
        place, text = items[i]
        yy = by + i * 16
        d.text((col_x, yy), place + " — ", font=SANS_B(13), fill=RED)
        pw = d.textlength(place + " — ", font=SANS_B(13))
        d.text((col_x + pw, yy), text, font=SANS(13), fill=INK)

# ---------------------------------------------------------------- footer
fy = by + 5 * 16 + 6
foot = ("Compiled from AP, Reuters, BBC and others  •  "
        "All events first reported on Friday 4 December 2026")
ff = SANS(12)
fw = d.textlength(foot, font=ff)
d.text(((W - fw) / 2, fy), foot, font=ff, fill=GREY)
print("footer at y =", fy, " bottom margin =", H - fy - 14)

img.save("entry.png", format="PNG", optimize=True)
data = open("entry.png", "rb").read()
print("entry.png: %d bytes, sha256 %s"
      % (len(data), hashlib.sha256(data).hexdigest()))
