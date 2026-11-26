#!/usr/bin/env python3
"""Draw the news poster for Friday 27 November 2026.

One 1024x1024 PNG summing up the day's world news, drawn from scratch
with Pillow: masthead + six story panels, each with a headline, a short
summary and a simple drawn pictogram. No network, no copied images.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (247, 243, 234)
INK = (24, 28, 38)
NAVY = (18, 38, 66)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
WHITE = (255, 255, 255)
MUTED = (90, 92, 100)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit pixel width, returning lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_ballot(d, x, y, s, c):
    # ballot box with a check mark
    d.rounded_rectangle([x, y + s * 0.35, x + s, y + s * 0.95], radius=8,
                        fill=c)
    d.rectangle([x - s * 0.08, y + s * 0.22, x + s * 1.08, y + s * 0.42],
                fill=c)
    d.rectangle([x + s * 0.32, y + s * 0.05, x + s * 0.68, y + s * 0.28],
                fill=(255, 255, 255))
    d.line([x + s * 0.22, y + s * 0.68, x + s * 0.45, y + s * 0.85,
            x + s * 0.82, y + s * 0.45], fill=(255, 255, 255), width=7,
           joint="curve")


def draw_storm(d, x, y, s, c):
    # cloud with lightning bolt and rain
    d.ellipse([x, y + s * 0.15, x + s * 0.55, y + s * 0.55], fill=c)
    d.ellipse([x + s * 0.3, y, x + s * 0.85, y + s * 0.5], fill=c)
    d.ellipse([x + s * 0.55, y + s * 0.2, x + s, y + s * 0.55], fill=c)
    d.rectangle([x + s * 0.05, y + s * 0.4, x + s * 0.95, y + s * 0.58],
                fill=c)
    d.polygon([(x + s * 0.55, y + s * 0.55), (x + s * 0.35, y + s * 0.95),
               (x + s * 0.55, y + s * 0.95), (x + s * 0.45, y + s * 1.25),
               (x + s * 0.75, y + s * 0.8), (x + s * 0.58, y + s * 0.8)],
              fill=GOLD)
    for dx in (0.05, 0.85):
        d.line([x + s * dx, y + s * 0.65, x + s * dx, y + s * 0.85],
               fill=c, width=5)


def draw_flame(d, x, y, s, c):
    # oil flame: teardrop of fire over a burner base
    d.ellipse([x + s * 0.18, y + s * 0.35, x + s * 0.82, y + s * 0.95],
              fill=(232, 90, 20))
    d.polygon([(x + s * 0.5, y), (x + s * 0.82, y + s * 0.55),
               (x + s * 0.18, y + s * 0.55)], fill=(232, 90, 20))
    d.ellipse([x + s * 0.35, y + s * 0.55, x + s * 0.65, y + s * 0.9],
              fill=(245, 180, 40))
    d.rectangle([x + s * 0.3, y + s * 0.95, x + s * 0.7, y + s * 1.1],
                fill=c)
    d.rectangle([x + s * 0.1, y + s * 1.1, x + s * 0.9, y + s * 1.2],
                fill=c)


def draw_ship(d, x, y, s, c):
    # cargo ship with containers and wheat stalk
    d.rectangle([x + s * 0.15, y + s * 0.25, x + s * 0.35, y + s * 0.55],
                fill=(178, 34, 34))
    d.rectangle([x + s * 0.4, y + s * 0.25, x + s * 0.6, y + s * 0.55],
                fill=GOLD)
    d.rectangle([x + s * 0.65, y + s * 0.25, x + s * 0.85, y + s * 0.55],
                fill=(60, 110, 160))
    d.polygon([(x, y + s * 0.55), (x + s, y + s * 0.55),
               (x + s * 0.85, y + s * 0.9), (x + s * 0.15, y + s * 0.9)],
              fill=c)
    d.line([x + s * 0.1, y + s * 1.05, x + s * 0.9, y + s * 1.05],
           fill=(60, 110, 160), width=5)
    d.line([x + s * 0.2, y + s * 1.18, x + s * 0.8, y + s * 1.18],
           fill=(60, 110, 160), width=5)


def draw_bag(d, x, y, s, c):
    # shopping bag with a % tag
    d.rounded_rectangle([x + s * 0.1, y + s * 0.3, x + s * 0.9, y + s * 1.15],
                        radius=10, fill=c)
    d.arc([x + s * 0.3, y + s * 0.05, x + s * 0.7, y + s * 0.6],
          start=180, end=360, fill=c, width=8)
    d.ellipse([x + s * 0.55, y + s * 0.45, x + s * 1.05, y + s * 0.95],
              fill=GOLD)
    d.text((x + s * 0.68, y + s * 0.52), "%", font=font(SANS_B, int(s * 0.32)),
           fill=NAVY)


def draw_sport(d, x, y, s, c):
    # tennis ball + football
    d.ellipse([x, y, x + s * 0.62, y + s * 0.62], fill=(170, 205, 60),
              outline=c, width=3)
    d.arc([x + s * 0.08, y + s * 0.05, x + s * 0.55, y + s * 0.57],
          start=300, end=60, fill=WHITE, width=5)
    d.ellipse([x + s * 0.55, y + s * 0.6, x + s * 1.05, y + s * 1.1],
              fill=(150, 70, 20), outline=c, width=3)
    d.line([x + s * 0.55, y + s * 0.85, x + s * 1.05, y + s * 0.85],
           fill=WHITE, width=4)
    d.line([x + s * 0.8, y + s * 0.6, x + s * 0.8, y + s * 1.1],
           fill=WHITE, width=4)


PANELS = [
    ("NEW ZEALAND  ·  POLITICS", "NEW ZEALAND DECIDES",
     "Final count due today: about 400,000 special votes test the "
     "coalition's razor-thin two-seat majority.",
     (18, 38, 66), draw_ballot),
    ("USA  ·  WEATHER", "THANKSGIVING STORM",
     "Over 500,000 homes lose power on the East Coast; the 100th "
     "Macy's parade moves to Saturday — a first.",
     (90, 60, 110), draw_storm),
    ("MIDDLE EAST  ·  SECURITY", "GULF ON EDGE",
     "Two Italians killed in an Iranian drone attack in Kuwait; oil "
     "climbs as mines and strikes hit Gulf shipping.",
     (178, 34, 34), draw_flame),
    ("UKRAINE  ·  WAR", "GRAIN SHIPS HIT",
     "Russia strikes two grain carriers near Odesa; Zelenskyy warns "
     "of new attacks on the power grid.",
     (60, 110, 160), draw_ship),
    ("ECONOMY  ·  MARKETS", "BLACK FRIDAY",
     "Shoppers hunt essentials as discounts deepen; new US tariff "
     "proposals rattle Asian markets.",
     (30, 120, 70), draw_bag),
    ("SPORT  ·  IN BRIEF", "SINNERS OUT, RODGERS CUT",
     "Sinner ruled out of the 2027 Australian Open after knee "
     "surgery; the Steelers release Aaron Rodgers.",
     (150, 70, 20), draw_sport),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 170], fill=NAVY)
    d.rectangle([0, 170, W, 176], fill=GOLD)
    d.text((512, 12), "THE WORLD TODAY", font=font(SERIF_B, 60),
           fill=WHITE, anchor="ma")
    d.text((512, 86), "FRIDAY  ·  27 NOVEMBER 2026",
           font=font(SANS_B, 38), fill=GOLD, anchor="ma")
    d.text((512, 134), "One day's news — six stories from around the world",
           font=font(SANS, 20), fill=(200, 205, 215), anchor="ma")

    # ---- panels: 2 columns x 3 rows ----
    margin = 20
    gap = 16
    pw = (W - 2 * margin - gap) // 2
    ph = 236
    top = 192
    for i, (tag, head, body, accent, icon) in enumerate(PANELS):
        col = i % 2
        row = i // 2
        x0 = margin + col * (pw + gap)
        y0 = top + row * (ph + gap)
        x1 = x0 + pw
        y1 = y0 + ph
        d.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=WHITE,
                            outline=(210, 205, 192), width=2)
        d.rectangle([x0, y0, x0 + 8, y1], fill=accent)
        # tag
        d.text((x0 + 24, y0 + 14), tag, font=font(SANS_B, 19), fill=accent)
        # headline (shrink to fit the panel width)
        hsize = 30
        while hsize > 20 and d.textlength(head, font=font(SANS_B, hsize)) > pw - 48:
            hsize -= 1
        d.text((x0 + 24, y0 + 42), head, font=font(SANS_B, hsize), fill=INK)
        d.line([x0 + 24, y0 + 82, x0 + pw - 24, y0 + 82],
               fill=(225, 220, 205), width=2)
        # pictogram on the right
        icon(d, x1 - 118, y0 + 96, 92, accent)
        # body text, wrapped to the space left of the icon
        lines = wrap(d, body, font(SANS, 22), pw - 24 - 130)
        yy = y0 + 96
        for ln in lines[:4]:
            d.text((x0 + 24, yy), ln, font=font(SANS, 22), fill=(50, 54, 66))
            yy += 30

    # ---- footer ----
    fy = top + 3 * ph + 2 * gap + 12
    d.text((512, fy), "Sources: Reuters, AP, CNN, NZ Electoral Commission — "
           "reported 26–27 November 2026", font=font(SANS, 19),
           fill=MUTED, anchor="ma")
    d.text((512, fy + 28), "Six stories from the news of Friday "
           "27 November 2026.", font=font(SANS, 19), fill=MUTED,
           anchor="ma")

    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT)


if __name__ == "__main__":
    main()
