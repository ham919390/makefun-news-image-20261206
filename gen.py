#!/usr/bin/env python3
"""THE SUNDAY HERALD - a one-page newspaper for Sunday 6 December 2026.

Drawn from scratch with Pillow at 2x scale, then LANCZOS-downscaled
to the final 724x1024 entry.png.
"""
import math

from PIL import Image, ImageDraw, ImageFont

S = 2
W, H = 724 * S, 1024 * S

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

INK = (26, 24, 20)
PAPER = (248, 243, 230)
RULE = (26, 24, 20)
RED = (163, 22, 33)
NAVY = (31, 58, 95)
GREY = (110, 104, 94)
LGREY = (214, 206, 188)


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

MX = 54                      # page margin
CW = W - 2 * MX              # content width


def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, text, font, maxw, fill=INK, leading=1.18, align="left"):
    lines = wrap(text, font, maxw)
    asc, desc = font.getmetrics()
    lh = int((asc + desc) * leading)
    for ln in lines:
        if align == "center":
            d.text((x + (maxw - d.textlength(ln, font=font)) / 2, y), ln, font=font, fill=fill)
        else:
            d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def rule(y, thick=3, x0=MX, x1=W - MX):
    d.rectangle([x0, y, x1, y + thick], fill=RULE)
    return y + thick


def headline(x, y, text, size, maxw, fill=INK, align="left", leading=1.08):
    return text_block(x, y, text, F(SERIF_B, size), maxw, fill=fill, leading=leading, align=align)


def pic_box(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=3)
    return (x + 3, y + 3, x + w - 3, y + h - 3)


# ---------------------------------------------------------------- masthead
y = 34
f_small = F(SANS_B, 21)
d.text((MX, y), "INDEPENDENT  •  WORLD NEWS", font=f_small, fill=GREY)
r = "SUNDAY EDITION"
d.text((W - MX - d.textlength(r, font=f_small), y), r, font=f_small, fill=GREY)
y += 40
y = rule(y, 6)
y += 16

mast = "THE SUNDAY HERALD"
msize = 118
while msize > 60 and d.textlength(mast, font=F(SERIF_B, msize)) > CW:
    msize -= 4
f_mast = F(SERIF_B, msize)
mw = d.textlength(mast, font=f_mast)
d.text(((W - mw) / 2, y), mast, font=f_mast, fill=INK)
y += int(msize * 1.12)
y = rule(y, 2)
y += 10
y = rule(y, 5)
y += 14

f_date = F(SANS_B, 27)
d.text((MX, y), "Sunday 6 December 2026", font=f_date, fill=INK)
r = "No. 340  •  ONE PAGE, THE WHOLE WORLD"
d.text((W - MX - d.textlength(r, font=f_date), y), r, font=f_date, fill=GREY)
y += 40
y = rule(y, 2)
y += 22

# ---------------------------------------------------------------- lead story
y = headline(MX, y, "FIVE TANKERS ABLAZE IN HORMUZ", 63, CW, fill=RED, align="center")
y += 10

lead_pic_h = 252
bx0, by0, bx1, by1 = pic_box(MX, y, CW, lead_pic_h)
# sky: smoky bands
for i in range(6):
    shade = (198 - i * 9, 192 - i * 8, 178 - i * 7)
    d.rectangle([bx0, by0 + i * 34, bx1, by0 + (i + 1) * 34 + 2], fill=shade)
# sea
sea_y = by0 + 158
d.rectangle([bx0, sea_y, bx1, by1], fill=(38, 74, 92))
for wx in range(bx0 + 20, bx1 - 20, 90):  # wave ticks
    d.arc([wx, sea_y + 54, wx + 44, sea_y + 78], 0, 180, fill=(120, 165, 178), width=3)


def tanker(cx, base, scale, flame=True):
    hull_w, hull_h = int(300 * scale), int(46 * scale)
    d.polygon([(cx - hull_w // 2, base - hull_h), (cx + hull_w // 2, base - hull_h),
               (cx + hull_w // 2 - 26 * scale, base), (cx - hull_w // 2 + 26 * scale, base)],
              fill=(24, 26, 30))
    d.rectangle([cx - hull_w // 2 + 14 * scale, base - hull_h - 20 * scale,
                 cx + hull_w // 2 - 60 * scale, base - hull_h], fill=(90, 96, 104))
    d.rectangle([cx + hull_w // 2 - 52 * scale, base - hull_h - 52 * scale,
                 cx + hull_w // 2 - 16 * scale, base - hull_h], fill=(52, 56, 62))
    if flame:
        fx = cx - 30 * scale
        for dx, fh, fw in [(0, 118, 52), (44, 84, 38), (-46, 76, 34)]:
            x0 = fx + dx * scale
            top = base - hull_h - 18 * scale - fh * scale
            d.polygon([(x0 - fw * scale / 2, base - hull_h - 14 * scale),
                       (x0, top), (x0 + fw * scale / 2, base - hull_h - 14 * scale)],
                      fill=(232, 106, 26))
            d.polygon([(x0 - fw * scale / 4, base - hull_h - 14 * scale),
                       (x0, top + fh * scale * 0.38), (x0 + fw * scale / 4, base - hull_h - 14 * scale)],
                      fill=(250, 190, 40))
        # smoke
        for sx, sy, sr in [(-10, -132, 40), (38, -150, 50), (96, -136, 36)]:
            d.ellipse([cx + sx * scale - sr * scale, base - hull_h + sy * scale - sr * scale * 0.6,
                       cx + sx * scale + sr * scale, base - hull_h + sy * scale + sr * scale * 0.6],
                      fill=(88, 84, 80))


tanker(bx0 + 300, by1 - 36, 1.0)
tanker(bx0 + 760, by1 - 30, 0.78)
tanker(bx0 + 1120, by1 - 40, 0.62)
# small jet silhouette + parachute (pilot rescued)
jx, jy = bx0 + 1010, by0 + 52
d.polygon([(jx, jy), (jx + 74, jy + 10), (jx + 30, jy + 20), (jx + 44, jy + 30), (jx + 8, jy + 24)],
          fill=(40, 42, 48))
d.arc([jx + 150, jy + 6, jx + 196, jy + 40], 180, 360, fill=INK, width=3)
d.line([jx + 158, jy + 22, jx + 172, jy + 40], fill=INK, width=2)
d.line([jx + 188, jy + 22, jx + 174, jy + 40], fill=INK, width=2)
d.ellipse([jx + 168, jy + 40, jx + 178, jy + 50], fill=INK)
y += lead_pic_h + 14

f_body = F(SERIF, 27)
y = text_block(MX, y,
               "Iran said five oil tankers caught fire after explosions in the Strait of Hormuz. "
               "A US F-16 went down over the strait; its pilot was rescued.",
               f_body, CW)
y += 10
y = rule(y, 2)
y += 14

# ---------------------------------------------------------------- two-column rows
COLW = (CW - 36) // 2
COL2X = MX + COLW + 36
f_head = 37
f_body_s = F(SERIF, 24)


def story(x, ytop, head, pic_h, draw_pic, body):
    yy = headline(x, ytop, head, f_head, COLW)
    yy += 8
    box = pic_box(x, yy, COLW, pic_h)
    draw_pic(*box)
    yy += pic_h + 10
    yy = text_block(x, yy, body, f_body_s, COLW)
    return yy


def pic_plant(bx0, by0, bx1, by1):
    d.rectangle([bx0, by0, bx1, by1], fill=(196, 210, 198))
    ground = by1 - 34
    d.rectangle([bx0, ground, bx1, by1], fill=(120, 138, 116))
    for cx in (bx0 + 150, bx0 + 330):  # cooling towers
        d.polygon([(cx - 62, ground), (cx - 40, by0 + 46), (cx + 40, by0 + 46), (cx + 62, ground)],
                  fill=(168, 172, 170), outline=INK)
        d.ellipse([cx - 40, by0 + 34, cx + 40, by0 + 58], fill=(226, 228, 224), outline=INK)
    # pylon + lines
    px = bx0 + 520
    d.line([px, ground, px + 34, by0 + 40], fill=INK, width=4)
    d.line([px + 68, ground, px + 34, by0 + 40], fill=INK, width=4)
    d.line([px + 6, by0 + 74, px + 62, by0 + 74], fill=INK, width=4)
    for lx in range(bx0 + 6, bx1 - 40, 6):
        pass
    d.line([bx0 + 8, by0 + 52, px + 8, by0 + 76], fill=INK, width=2)
    d.line([px + 60, by0 + 76, bx1 - 8, by0 + 52], fill=INK, width=2)
    # green "reconnected" bolt
    bx = bx0 + 448
    d.polygon([(bx + 14, by0 + 74), (bx - 8, by0 + 112), (bx + 6, by0 + 112),
               (bx - 4, by0 + 142), (bx + 26, by0 + 100), (bx + 10, by0 + 100)],
              fill=(34, 150, 70))


def pic_ai(bx0, by0, bx1, by1):
    d.rectangle([bx0, by0, bx1, by1], fill=(18, 30, 48))
    f_mono = F(MONO, 20)
    bits = ["10110", "0110", "1101", "0011", "1010", "0101"]
    for i, b in enumerate(bits):
        d.text((bx0 + 22 + (i % 3) * 200, by0 + 16 + (i // 3) * 116), b,
               font=f_mono, fill=(64, 120, 160))
    # circuit traces
    for (x1_, y1_, x2_, y2_) in [(bx0 + 30, by1 - 30, bx0 + 180, by1 - 30),
                                 (bx1 - 200, by0 + 26, bx1 - 30, by0 + 26),
                                 (bx1 - 30, by1 - 90, bx1 - 130, by1 - 90)]:
        d.line([x1_, y1_, x2_, y2_], fill=(64, 120, 160), width=3)
        d.ellipse([x2_ - 5, y2_ - 5, x2_ + 5, y2_ + 5], fill=(120, 190, 230))
    # padlock centre
    cx, cy = (bx0 + bx1) // 2, (by0 + by1) // 2 + 16
    d.arc([cx - 42, cy - 88, cx + 42, cy - 4], 180, 360, fill=(250, 190, 40), width=11)
    d.line([cx - 42, cy - 46, cx - 42, cy - 20], fill=(250, 190, 40), width=11)
    d.line([cx + 42, cy - 46, cx + 42, cy - 20], fill=(250, 190, 40), width=11)
    d.rounded_rectangle([cx - 62, cy - 24, cx + 62, cy + 62], 10, fill=(250, 190, 40))
    d.ellipse([cx - 11, cy + 2, cx + 11, cy + 24], fill=(18, 30, 48))
    d.rectangle([cx - 5, cy + 16, cx + 5, cy + 42], fill=(18, 30, 48))


rowA = y
end1 = story(MX, rowA, "ZAPORIZHZHIA PLANT BACK ON THE GRID", 170, pic_plant,
             "The Zaporizhzhia nuclear plant was reconnected to the grid after repairs "
             "to a power line, the IAEA said.")
end2 = story(COL2X, rowA, "AI LABS PROMPT US ENCRYPTION ALERT", 170, pic_ai,
             "Findings by OpenAI and Anthropic on weaknesses in encryption were "
             "disclosed to the NSA, prompting a US alert.")
y = max(end1, end2) + 12
y = rule(y, 2)
y += 14


def pic_heat(bx0, by0, bx1, by1):
    d.rectangle([bx0, by0, bx1, by1], fill=(250, 226, 178))
    # sun
    cx, cy, r = bx0 + 140, by0 + 96, 56
    for a in range(0, 360, 30):
        x2 = cx + int((r + 26) * math.cos(math.radians(a)))
        y2 = cy + int((r + 26) * math.sin(math.radians(a)))
        x1 = cx + int((r + 6) * math.cos(math.radians(a)))
        y1 = cy + int((r + 6) * math.sin(math.radians(a)))
        d.line([x1, y1, x2, y2], fill=(232, 130, 20), width=6)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(246, 166, 35))
    # thermometer
    tx = bx0 + 330
    d.rounded_rectangle([tx - 16, by0 + 26, tx + 16, by1 - 52], 16, outline=INK, width=4)
    d.rectangle([tx - 8, by0 + 52, tx + 8, by1 - 58], fill=RED)
    d.ellipse([tx - 30, by1 - 84, tx + 30, by1 - 24], fill=RED)
    for i in range(5):
        d.line([tx + 22, by0 + 44 + i * 26, tx + 40, by0 + 44 + i * 26], fill=INK, width=3)
    d.text((tx + 58, by0 + 58), "40°+", font=F(SANS_B, 44), fill=RED)
    # heat waves
    for wx0 in (bx0 + 440, bx0 + 500):
        pts = [(wx0 + int(10 * math.sin(t / 9.0)), by1 - 120 + t) for t in range(0, 90, 6)]
        d.line(pts, fill=(232, 130, 20), width=4)


def pic_flags(bx0, by0, bx1, by1):
    d.rectangle([bx0, by0, bx1, by1], fill=(206, 222, 236))
    ground = by1 - 30
    d.rectangle([bx0, ground, bx1, by1], fill=(140, 156, 140))
    # flag 1: red/blue striped (Korea)
    p1 = bx0 + 120
    d.line([p1, ground, p1, by0 + 26], fill=INK, width=6)
    d.rectangle([p1, by0 + 26, p1 + 168, by0 + 66], fill=(200, 30, 45))
    d.rectangle([p1, by0 + 66, p1 + 168, by0 + 80], fill=(248, 243, 230))
    d.rectangle([p1, by0 + 80, p1 + 168, by0 + 94], fill=(30, 60, 140))
    d.rectangle([p1, by0 + 94, p1 + 168, by0 + 108], fill=(248, 243, 230))
    d.rectangle([p1, by0 + 108, p1 + 168, by0 + 148], fill=(200, 30, 45))
    # flag 2: red with yellow stars (China)
    p2 = bx0 + 400
    d.line([p2, ground, p2, by0 + 26], fill=INK, width=6)
    d.rectangle([p2, by0 + 26, p2 + 168, by0 + 148], fill=(214, 30, 38))
    d.ellipse([p2 + 22, by0 + 44, p2 + 52, by0 + 74], fill=(250, 210, 40))
    for (sx, sy) in [(66, 40), (76, 62), (76, 84), (62, 102)]:
        d.ellipse([p2 + sx, by0 + sy, p2 + sx + 14, by0 + sy + 14], fill=(250, 210, 40))
    # handshake arc between flags
    d.arc([p1 + 116, by0 + 96, p2 + 44, by0 + 158], 20, 160, fill=INK, width=3)


rowB = y
end1 = story(MX, rowB, "AUSTRALIA SWELTERS PAST 40°C", 170, pic_heat,
             "A severe heatwave pushed temperatures past 40°C, with bushfire "
             "warnings issued across several states.")
end2 = story(COL2X, rowB, "KIM TO VISIT CHINA", 170, pic_flags,
             "Kim Jong Un will visit China at the invitation of President "
             "Xi Jinping, state media announced.")
y = max(end1, end2) + 12
y = rule(y, 2)
y += 14

# ---------------------------------------------------------------- story 6 band
y = headline(MX, y, "HAITI DISPLACEMENT HITS RECORD 1.5 MILLION", 40, CW, align="center")
y += 8
haiti_h = 116
bx0, by0, bx1, by1 = pic_box(MX, y, CW, haiti_h)
d.rectangle([bx0, by0, bx1, by1], fill=(232, 222, 198))
ground = by1 - 26
d.rectangle([bx0, ground, bx1, by1], fill=(168, 148, 112))
# row of small houses, some tilted
for i, hx in enumerate(range(bx0 + 40, bx0 + 700, 128)):
    tilt = -4 if i % 3 == 2 else 0
    d.rectangle([hx, ground - 46, hx + 76, ground], fill=(196, 178, 150), outline=INK)
    d.polygon([(hx - 8, ground - 46), (hx + 38, ground - 70 + tilt), (hx + 84, ground - 46)],
              fill=(150, 84, 60), outline=INK)
# walking figures with bundles
for i, fx in enumerate(range(bx0 + 780, bx1 - 60, 92)):
    fy = ground
    d.ellipse([fx - 9, fy - 74, fx + 9, fy - 56], fill=INK)
    d.line([fx, fy - 56, fx, fy - 26], fill=INK, width=5)
    d.line([fx, fy - 26, fx - 12, fy], fill=INK, width=4)
    d.line([fx, fy - 26, fx + 13, fy], fill=INK, width=4)
    d.line([fx, fy - 48, fx + 20, fy - 58], fill=INK, width=4)
    d.ellipse([fx + 14, fy - 76, fx + 34, fy - 58], fill=(163, 22, 33))
y += haiti_h + 10
y = text_block(MX, y,
               "The number of displaced people in Haiti has reached a record 1.5 million, "
               "the UN migration agency said, as gang violence drives families from their homes.",
               f_body_s, CW)
y += 10
y = rule(y, 2)
y += 12

# ---------------------------------------------------------------- small items row
f_small_head = F(SANS_B, 25)
f_small_body = F(SERIF, 22)
half = (CW - 36) // 2
# left item: podium icon
iy = y
d.polygon([(MX + 30, iy + 66), (MX + 96, iy + 66), (MX + 86, iy + 110), (MX + 40, iy + 110)],
          fill=NAVY)
d.line([MX + 63, iy + 66, MX + 63, iy + 34], fill=INK, width=4)
d.line([MX + 63, iy + 34, MX + 84, iy + 22], fill=INK, width=3)
d.ellipse([MX + 82, iy + 16, MX + 94, iy + 28], fill=INK)
tx = MX + 116
yy = text_block(tx, iy, "TRUMP DEFENDS FOREIGN POLICY IN REAGAN LIBRARY SPEECH",
                f_small_head, half - 116)
yy = text_block(tx, yy + 4, "The president defended his foreign policy in an address "
                            "at the Reagan Library.", f_small_body, half - 116)
bot1 = yy
# divider
d.line([MX + half + 18, iy, MX + half + 18, iy + 116], fill=LGREY, width=3)
# right item: corgi icon
cx0 = COL2X
base = iy + 104
d.ellipse([cx0 + 8, base - 52, cx0 + 96, base - 14], fill=(216, 156, 84))       # body
d.rectangle([cx0 + 40, base - 54, cx0 + 66, base - 16], fill=(34, 130, 76))       # jumper
d.ellipse([cx0 + 78, base - 76, cx0 + 116, base - 38], fill=(216, 156, 84))       # head
d.polygon([(cx0 + 84, base - 70), (cx0 + 88, base - 92), (cx0 + 98, base - 72)], fill=(216, 156, 84))
d.polygon([(cx0 + 100, base - 72), (cx0 + 108, base - 92), (cx0 + 112, base - 68)], fill=(216, 156, 84))
d.ellipse([cx0 + 98, base - 58, cx0 + 106, base - 50], fill=INK)                  # eye
for lx in (cx0 + 22, cx0 + 76):
    d.line([lx, base - 16, lx, base], fill=(216, 156, 84), width=7)
# mini Big Ben
bbx = cx0 + 4
d.rectangle([bbx, iy + 6, bbx + 22, iy + 60], fill=(150, 140, 124))
d.polygon([(bbx - 2, iy + 6), (bbx + 11, iy - 12), (bbx + 24, iy + 6)], fill=(90, 86, 78))
d.ellipse([bbx + 5, iy + 14, bbx + 17, iy + 26], outline=INK, width=2)
tx2 = cx0 + 128
yy = text_block(tx2, iy, "CORGIS IN CHRISTMAS JUMPERS STROLL LONDON",
                f_small_head, half - 128)
yy = text_block(tx2, yy + 4, "Dozens of corgis in festive jumpers paraded through "
                             "London in a seasonal stroll.", f_small_body, half - 128)
bot2 = yy
y = max(bot1, bot2) + 16

# ---------------------------------------------------------------- footer
y = rule(y, 5)
y += 12
f_foot = F(SANS, 20)
foot = "THE SUNDAY HERALD  •  Sunday 6 December 2026  •  All the day's world news on one page"
d.text(((W - d.textlength(foot, font=f_foot)) / 2, y), foot, font=f_foot, fill=GREY)
y += 34
print("final content y:", y, "of", H)

img = img.resize((724, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png")
