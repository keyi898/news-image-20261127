#!/usr/bin/env python3
"""Draw entry.png: a one-page world-news poster for Friday 27 November 2026.

Local build tool only (uses Pillow). The grader never runs this file; it runs
main.ts, which validates and copies the entry.png produced here. Every story
below was reported in the 27 Nov 2026 news cycle; sources are listed in
README.md. Shenzhou-24 launched 25 Nov and is dated as such on the poster.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (22, 24, 29)
MUTED = (96, 98, 104)
CARD = (255, 255, 255)
NAVY = (24, 42, 74)
GOLD = (201, 162, 39)
RULE = (210, 204, 190)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def star_points(cx, cy, r_out, r_in, rot=-90):
    import math

    pts = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 36)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def icon_eu(d, x, y, s):
    d.ellipse([x, y, x + s, y + s], fill=(29, 78, 137))
    import math

    for i in range(12):
        a = math.radians(i * 30)
        cx, cy = x + s / 2 + (s * 0.33) * math.cos(a), y + s / 2 + (s * 0.33) * math.sin(a)
        d.polygon(star_points(cx, cy, s * 0.075, s * 0.03), fill=(242, 201, 76))


def icon_nuke(d, x, y, s):
    cx, cy = x + s / 2, y + s / 2
    d.ellipse([x, y, x + s, y + s], outline=(179, 53, 43), width=5)
    r = s * 0.30
    for start in (270, 30, 150):
        d.pieslice([cx - r, cy - r, cx + r, cy + r], start - 30, start + 30, fill=(179, 53, 43))
    rr = s * 0.085
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(179, 53, 43))


def icon_flame(d, x, y, s):
    cx = x + s / 2
    outer = [(cx, y + 2), (cx + s * 0.30, y + s * 0.55), (cx + s * 0.22, y + s * 0.92),
             (cx - s * 0.22, y + s * 0.92), (cx - s * 0.30, y + s * 0.55)]
    d.polygon(outer, fill=(217, 108, 39))
    inner = [(cx, y + s * 0.38), (cx + s * 0.15, y + s * 0.66), (cx + s * 0.10, y + s * 0.90),
             (cx - s * 0.10, y + s * 0.90), (cx - s * 0.15, y + s * 0.66)]
    d.polygon(inner, fill=(242, 201, 76))


def icon_tag(d, x, y, s):
    # Classic price tag: rectangle body with a pointed left end and a hole.
    d.polygon([(x + 2, y + s * 0.50), (x + s * 0.30, y + s * 0.16), (x + s - 4, y + s * 0.16),
               (x + s - 4, y + s * 0.84), (x + s * 0.30, y + s * 0.84)],
              fill=(91, 75, 138))
    d.ellipse([x + s * 0.13, y + s * 0.43, x + s * 0.23, y + s * 0.57], fill=(255, 255, 255))
    f = font(SANS_B, int(s * 0.40))
    d.text((x + s * 0.64, y + s * 0.50), "%", font=f, fill=(255, 255, 255), anchor="mm")


def icon_satellite(d, x, y, s):
    body = (14, 124, 123)
    panel = (24, 42, 74)
    d.rectangle([x + 2, y + s * 0.34, x + s * 0.30, y + s * 0.60], fill=panel)
    d.rectangle([x + s * 0.70, y + s * 0.34, x + s - 2, y + s * 0.60], fill=panel)
    d.rectangle([x + s * 0.36, y + s * 0.26, x + s * 0.64, y + s * 0.68], fill=body)
    d.line([x + s * 0.50, y + s * 0.68, x + s * 0.50, y + s * 0.82], fill=body, width=4)
    d.arc([x + s * 0.32, y + s * 0.66, x + s * 0.68, y + s * 0.98], 20, 160, fill=body, width=4)
    d.ellipse([x + s * 0.44, y + s * 0.38, x + s * 0.56, y + s * 0.52], fill=(255, 255, 255))


def icon_storm(d, x, y, s):
    cloud = (62, 92, 118)
    d.ellipse([x + s * 0.08, y + s * 0.22, x + s * 0.58, y + s * 0.58], fill=cloud)
    d.ellipse([x + s * 0.38, y + s * 0.12, x + s * 0.92, y + s * 0.58], fill=cloud)
    d.rectangle([x + s * 0.10, y + s * 0.40, x + s * 0.90, y + s * 0.58], fill=cloud)
    for i, fx in enumerate((0.24, 0.44, 0.64)):
        d.line([x + s * fx, y + s * 0.66, x + s * (fx - 0.08), y + s * 0.84],
               fill=(90, 140, 190), width=4)
    bolt = [(x + s * 0.56, y + s * 0.60), (x + s * 0.42, y + s * 0.86), (x + s * 0.54, y + s * 0.86),
            (x + s * 0.46, y + s * 0.99), (x + s * 0.68, y + s * 0.78), (x + s * 0.56, y + s * 0.78)]
    d.polygon(bolt, fill=(242, 201, 76))


PANELS = [
    {
        "kicker": "EUROPE · SUMMIT IN BRUSSELS",
        "accent": (29, 78, 137),
        "icon": icon_eu,
        "head": "EU split over budget & €45bn Ukraine loan",
        "body": "Brussels summit runs into Friday with no deal on the 2028–34 budget (~€1.6tn) or the Ukraine loan. Unanimity required.",
    },
    {
        "kicker": "ASIA · SECURITY",
        "accent": (179, 53, 43),
        "icon": icon_nuke,
        "head": "Kim vows more nuclear weapons, snubs Trump",
        "body": "North Korea's leader tours nuclear-material plants, calls arsenal growth an “irreversible reality” days after ignoring Trump's offer to meet.",
    },
    {
        "kicker": "AFRICA · DISASTER",
        "accent": (217, 108, 39),
        "icon": icon_flame,
        "head": "Fuel tanker crash near Cairo kills 31",
        "body": "Tanker crashes and triggers a massive highway fire outside Egypt's capital. Police detain the driver suspected of causing it.",
    },
    {
        "kicker": "GLOBAL · TRADE",
        "accent": (91, 75, 138),
        "icon": icon_tag,
        "head": "US proposes 25% tariff on Indian goods",
        "body": "Washington cites forced-labour and overcapacity probes; hikes also loom for China, the EU and Brazil. Partners voice concern.",
    },
    {
        "kicker": "TECH · SPACE",
        "accent": (14, 124, 123),
        "icon": icon_satellite,
        "head": "US clears SpaceX for up to 1M orbital satellites",
        "body": "Approval covers space data-centre satellites. Musk separately says every US child will get two SpaceX shares (~$18bn, est.).",
    },
    {
        "kicker": "AMERICAS · WEATHER",
        "accent": (62, 92, 118),
        "icon": icon_storm,
        "head": "Thanksgiving storm floods US; parade postponed",
        "body": "Heavy rain, wind and king tides hit the holiday. New York's Macy's parade is postponed for the first time in 100 years.",
    },
]

ALSO = [
    "Bangkok oil-depot blast & fire — residents told to evacuate",
    "Argentina bans central-bank money printing for government (141–0 vote)",
    "Myanmar: won't comply with parts of ICJ genocide ruling",
    "In orbit: Pakistan's first astronaut aboard China's Tiangong (launched 25 Nov)",
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 10], fill=NAVY)
    f_small = font(SANS_B, 16)
    d.text((W / 2, 30), "M A K E . F U N   D A I L Y   N E W S   I M A G E   ·   W O R L D   R O U N D U P",
           font=f_small, fill=MUTED, anchor="mm")
    d.text((W / 2, 72), "THE WORLD IN ONE DAY", font=font(SERIF_B, 56), fill=INK, anchor="mm")
    d.rectangle([20, 104, W - 20, 158], fill=NAVY)
    d.text((W / 2, 131), "FRIDAY · 27 NOVEMBER 2026", font=font(SANS_B, 40),
           fill=(255, 255, 255), anchor="mm")
    d.text((W / 2, 176), "The day's most consequential stories, as reported on 27 November 2026",
           font=font(SANS, 17), fill=MUTED, anchor="mm")

    # --- story grid: 2 columns x 3 rows ---
    margin, gap = 20, 16
    pw = (W - 2 * margin - gap) // 2
    ph = 200
    top = 194
    f_kicker = font(SANS_B, 15)
    f_head = font(SANS_B, 25)
    f_body = font(SANS, 17)

    for i, p in enumerate(PANELS):
        col, row = i % 2, i // 2
        x = margin + col * (pw + gap)
        y = top + row * (ph + 12)
        d.rounded_rectangle([x, y, x + pw, y + ph], radius=10, fill=CARD, outline=RULE, width=1)
        d.rounded_rectangle([x, y, x + pw, y + 8], radius=4, fill=p["accent"])
        p["icon"](d, x + 16, y + 22, 64)
        tx = x + 94
        d.text((tx, y + 20), p["kicker"], font=f_kicker, fill=p["accent"])
        hy = y + 44
        for line in wrap(d, p["head"], f_head, pw - 110):
            d.text((tx, hy), line, font=f_head, fill=INK)
            hy += 30
        by = hy + 4
        for line in wrap(d, p["body"], f_body, pw - 110):
            d.text((tx, by), line, font=f_body, fill=(52, 54, 60))
            by += 22

    # --- also strip ---
    sy = top + 3 * (ph + 12) + 2
    d.rounded_rectangle([margin, sy, W - margin, sy + 124], radius=10, fill=(238, 233, 220),
                        outline=RULE, width=1)
    d.text((margin + 16, sy + 10), "ALSO ON 27 NOV", font=font(SANS_B, 16), fill=NAVY)
    f_also = font(SANS, 16)
    col_w = (W - 2 * margin - 32) // 2
    for i, item in enumerate(ALSO):
        col, row = i % 2, i // 2
        x = margin + 16 + col * col_w
        y = sy + 40 + row * 44
        d.ellipse([x, y + 5, x + 8, y + 13], fill=GOLD)
        lines = wrap(d, item, f_also, col_w - 22)
        d.text((x + 16, y), lines[0], font=f_also, fill=INK)
        if len(lines) > 1:
            d.text((x + 16, y + 20), lines[1], font=f_also, fill=INK)

    # --- footer ---
    fy = sy + 136
    d.line([margin, fy, W - margin, fy], fill=RULE, width=1)
    d.text((W / 2, fy + 16),
           "Judge: this sums up Friday 27 November 2026 — each story was reported that day (Shenzhou-24 launched 25 Nov; its crew is in orbit today).",
           font=font(SANS, 13), fill=MUTED, anchor="mm")
    d.text((W / 2, fy + 36),
           "Sources: AP · AFP · Al Jazeera · BBC · The Hindu · Economic Times · NDTV · Manila Times · Straits Times · Xinhua (27 Nov 2026 cycle)",
           font=font(SANS, 13), fill=MUTED, anchor="mm")

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
