#!/usr/bin/env python3
"""Render entry.png: a tiny earnest robot proudly holding a lopsided sourdough.

Drawn with Pillow at 4x and downscaled to 1024x1024 for smooth edges.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 4
W = H = 1024 * S
random.seed(7)

img = Image.new("RGB", (W, H), (253, 231, 199))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ellipse(x0, y0, x1, y1, **kw):
    d.ellipse(box(x0, y0, x1, y1), **kw)


def rrect(x0, y0, x1, y1, r, **kw):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), **kw)


def line(pts, fill, width):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=int(sc(width)),
           joint="curve")


def poly(pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


def arc(x0, y0, x1, y1, a0, a1, fill, width):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=int(sc(width)))


def font(size, bold=True):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, int(sc(size)))
        except OSError:
            continue
    return ImageFont.load_default()


# ---------- background: warm kitchen wall ----------
for y in range(0, 1024, 4):
    t = y / 1024
    r = int(254 - 26 * t)
    g = int(233 - 52 * t)
    b = int(196 - 62 * t)
    d.rectangle([0, sc(y), W, sc(y + 4)], fill=(r, g, b))

# soft radial glow behind the robot
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse(box(90, 60, 934, 900), fill=(255, 246, 214, 120))
glow = glow.filter(ImageFilter.GaussianBlur(sc(70)))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# wall tiles (subtle, lower half)
for row in range(6):
    y = 560 + row * 62
    off = 60 if row % 2 else 0
    for col in range(-1, 10):
        x = col * 124 + off
        rrect(x + 3, y + 3, x + 121, y + 59, 8, fill=(247, 214, 171, 90))

# arched window, right, morning light
rrect(716, 96, 952, 470, 110, fill=(146, 96, 64))
rrect(732, 112, 936, 454, 96, fill=(255, 226, 160))
ellipse(788, 150, 884, 246, fill=(255, 190, 92))          # sun
ellipse(800, 162, 872, 234, fill=(255, 214, 120))
for (x, y, w) in [(752, 300, 90), (838, 262, 80), (770, 368, 110)]:
    ellipse(x, y, x + w, y + w * 0.34, fill=(255, 248, 230, 220))
line([(834, 112), (834, 454)], (146, 96, 64), 10)
line([(732, 290), (936, 290)], (146, 96, 64), 10)
rrect(700, 452, 968, 482, 12, fill=(128, 82, 54))          # sill
# little plant on the sill
poly([(884, 452), (928, 452), (920, 408), (892, 408)], fill=(196, 96, 66))
for ang in (-50, -25, 0, 25, 50):
    ex = 906 + 44 * math.sin(math.radians(ang))
    ey = 408 - 52 * math.cos(math.radians(ang))
    line([(906, 410), (ex, ey)], (84, 148, 92), 7)
    ellipse(ex - 13, ey - 13, ex + 13, ey + 13, fill=(104, 172, 106))

# bunting across the top-left
pts = []
for i in range(41):
    x = -10 + i * 17
    y = 40 + 66 * math.sin(i / 40 * math.pi)
    pts.append((x, y))
line(pts, (160, 104, 70), 4)
flag_cols = [(226, 96, 84), (244, 178, 84), (96, 168, 158), (240, 140, 160)]
for i in range(8):
    x = 26 + i * 78
    y = 40 + 66 * math.sin((x + 10) / 680 * math.pi)
    poly([(x, y), (x + 52, y + 4), (x + 26, y + 58)], fill=flag_cols[i % 4])

# floor
d.rectangle(box(0, 880, 1024, 1024), fill=(176, 118, 76))
for i in range(7):
    x = i * 160 - 60
    line([(x, 1024), (x + 90, 880)], (152, 98, 62), 5)
line([(0, 880), (1024, 880)], (140, 90, 56), 6)

# rug under robot
ellipse(196, 856, 760, 986, fill=(196, 84, 74))
ellipse(232, 872, 724, 970, fill=(226, 116, 96))
ellipse(272, 886, 684, 954, fill=(240, 150, 116))

# ---------- oven, left background ----------
rrect(36, 520, 268, 884, 26, fill=(104, 128, 140))
rrect(36, 520, 268, 884, 26, outline=(74, 96, 108), width=int(sc(6)))
rrect(62, 612, 242, 796, 20, fill=(58, 52, 58))
rrect(74, 624, 230, 784, 16, fill=(255, 150, 64))          # fire glow
ellipse(96, 690, 208, 772, fill=(255, 196, 92))
ellipse(122, 714, 182, 762, fill=(255, 232, 160))
for cx in (84, 140, 196):                                   # knobs
    ellipse(cx - 17, 548, cx + 17, 582, fill=(66, 84, 96))
    ellipse(cx - 6, 556, cx + 6, 568, fill=(210, 224, 230))
rrect(62, 812, 242, 846, 10, fill=(84, 106, 120))
line([(66, 600), (238, 600)], (210, 224, 230), 9)           # handle
# towel hanging on oven handle
poly([(196, 600), (238, 600), (234, 716), (200, 716)], fill=(250, 246, 238))
for yy in (636, 664, 692):
    line([(199, yy), (236, yy)], (226, 96, 84), 6)

# flour sack, right foreground
poly([(806, 884), (966, 884), (946, 716), (826, 716)], fill=(238, 222, 196))
poly([(806, 884), (966, 884), (946, 716), (826, 716)], outline=(196, 168, 132),
     width=int(sc(5)))
ellipse(818, 692, 954, 744, fill=(255, 252, 246))           # flour mound
rrect(842, 776, 930, 836, 10, fill=(226, 96, 84))
d.text((sc(886), sc(806)), "FLOUR", font=font(25), anchor="mm",
       fill=(255, 246, 230))
# wheat sprigs leaning on the sack: grains angled along each stem
for lean in (-20, -4, 12):
    bx, by = 952, 884
    tx, ty = 952 + lean * 2.4, 648
    line([(bx, by), (tx, ty)], (206, 158, 72), 5)
    for k in range(6):
        t = k / 6
        gx = tx + (bx - tx) * t * 0.35
        gy = ty + k * 26
        for sx in (-1, 1):
            ex = gx + sx * 26
            ey = gy - 30
            line([(gx, gy), (ex, ey)], (222, 168, 78), 13)
            ellipse(ex - 9, ey - 12, ex + 9, ey + 8, fill=(236, 188, 98))

# rolling pin on the floor, angled in the foreground
line([(64, 972), (268, 928)], (206, 154, 102), 36)
line([(64, 966), (268, 922)], (236, 196, 142), 22)
line([(34, 978), (68, 971)], (158, 106, 64), 15)
line([(264, 929), (298, 922)], (158, 106, 64), 15)
ellipse(52, 954, 80, 986, fill=(226, 178, 124))
ellipse(252, 910, 280, 942, fill=(226, 178, 124))

# ---------- robot ----------
CX = 478
# ground shadow
ellipse(CX - 210, 884, CX + 210, 946, fill=(120, 70, 44, 90))

# legs + shoes
rrect(CX - 92, 800, CX - 30, 884, 26, fill=(96, 140, 152))
rrect(CX + 30, 800, CX + 92, 884, 26, fill=(96, 140, 152))
ellipse(CX - 128, 862, CX - 8, 912, fill=(70, 104, 120))
ellipse(CX + 8, 862, CX + 128, 912, fill=(70, 104, 120))
ellipse(CX - 112, 868, CX - 40, 892, fill=(120, 164, 178))
ellipse(CX + 24, 868, CX + 96, 892, fill=(120, 164, 178))

# body
rrect(CX - 148, 596, CX + 148, 832, 84, fill=(168, 216, 208))
rrect(CX - 148, 596, CX + 148, 832, 84, outline=(96, 150, 146),
      width=int(sc(6)))
ellipse(CX - 132, 616, CX - 30, 716, fill=(204, 238, 230, 160))  # sheen
# apron
poly([(CX - 104, 640), (CX + 104, 640), (CX + 126, 824), (CX - 126, 824)],
     fill=(255, 250, 240))
poly([(CX - 104, 640), (CX + 104, 640), (CX + 126, 824), (CX - 126, 824)],
     outline=(214, 196, 172), width=int(sc(5)))
line([(CX - 104, 640), (CX - 60, 596)], (255, 250, 240), 20)
line([(CX + 104, 640), (CX + 60, 596)], (255, 250, 240), 20)
rrect(CX - 58, 742, CX + 58, 812, 14, fill=(250, 240, 222))
rrect(CX - 58, 742, CX + 58, 812, 14, outline=(214, 196, 172),
      width=int(sc(4)))
# heart on apron pocket
hx, hy = CX, 772
ellipse(hx - 26, hy - 22, hx, hy + 6, fill=(232, 96, 104))
ellipse(hx, hy - 22, hx + 26, hy + 6, fill=(232, 96, 104))
poly([(hx - 24, hy - 2), (hx + 24, hy - 2), (hx, hy + 30)], fill=(232, 96, 104))
# chest light above apron
ellipse(CX - 16, 606, CX + 16, 638, fill=(255, 196, 92))
ellipse(CX - 8, 612, CX + 8, 628, fill=(255, 230, 160))

# arms raised, holding the tray up
line([(CX - 128, 648), (CX - 238, 520), (CX - 252, 428)], (96, 140, 152), 46)
line([(CX + 128, 648), (CX + 238, 520), (CX + 252, 428)], (96, 140, 152), 46)
line([(CX - 128, 648), (CX - 238, 520), (CX - 252, 428)], (140, 192, 200), 30)
line([(CX + 128, 648), (CX + 238, 520), (CX + 252, 428)], (140, 192, 200), 30)
for sx in (-1, 1):  # shoulder joints + mitt hands
    ellipse(CX + sx * 128 - 34, 614, CX + sx * 128 + 34, 682, fill=(120, 172, 184))
    ellipse(CX + sx * 252 - 40, 392, CX + sx * 252 + 40, 456, fill=(255, 214, 120))
    ellipse(CX + sx * 252 - 40, 392, CX + sx * 252 + 40, 456,
            outline=(214, 164, 80), width=int(sc(5)))

# head
rrect(CX - 176, 330, CX + 176, 612, 118, fill=(196, 232, 224))
rrect(CX - 176, 330, CX + 176, 612, 118, outline=(96, 150, 146),
      width=int(sc(6)))
ellipse(CX - 158, 352, CX - 40, 452, fill=(228, 248, 242, 170))
# ear dials
for sx in (-1, 1):
    ellipse(CX + sx * 176 - 30, 452, CX + sx * 176 + 30, 524, fill=(244, 178, 84))
    ellipse(CX + sx * 176 - 30, 452, CX + sx * 176 + 30, 524,
            outline=(206, 140, 60), width=int(sc(5)))
    ellipse(CX + sx * 176 - 12, 470, CX + sx * 176 + 12, 506, fill=(196, 110, 66))
# face screen
rrect(CX - 138, 386, CX + 138, 576, 84, fill=(38, 74, 84))
ellipse(CX - 118, 402, CX - 20, 470, fill=(86, 140, 148, 120))
# happy closed eyes (arcs)
arc(CX - 104, 440, CX - 34, 506, 200, 340, (150, 240, 220), 13)
arc(CX + 34, 440, CX + 104, 506, 200, 340, (150, 240, 220), 13)
# proud open smile
d.pieslice(box(CX - 52, 478, CX + 52, 574), 15, 165, fill=(255, 240, 220))
d.pieslice(box(CX - 34, 512, CX + 34, 570), 0, 180, fill=(240, 130, 130))
# rosy cheeks
ellipse(CX - 128, 500, CX - 72, 540, fill=(255, 150, 140, 200))
ellipse(CX + 72, 500, CX + 128, 540, fill=(255, 150, 140, 200))
# antenna with star
line([(CX, 336), (CX, 288)], (96, 150, 146), 10)
star = []
for i in range(10):
    ang = -math.pi / 2 + i * math.pi / 5
    rad = 30 if i % 2 == 0 else 13
    star.append((CX + rad * math.cos(ang), 262 + rad * math.sin(ang)))
poly(star, fill=(255, 204, 92))
poly(star, outline=(222, 164, 66), width=int(sc(4)))

# chef hat, tilted, perched on head left
hat = Image.new("RGBA", (sc(340), sc(260)), (0, 0, 0, 0))
hd = ImageDraw.Draw(hat)
for (x, y, r) in [(90, 120, 74), (170, 84, 88), (252, 120, 74), (130, 140, 70),
                  (214, 140, 70)]:
    hd.ellipse([sc(x - r), sc(y - r), sc(x + r), sc(y + r)], fill=(255, 253, 248, 255))
hd.rounded_rectangle([sc(58), sc(150), sc(282), sc(228)], radius=sc(26),
                     fill=(255, 253, 248, 255))
hd.rounded_rectangle([sc(58), sc(196), sc(282), sc(228)], radius=sc(14),
                     fill=(238, 230, 216, 255))
hat = hat.resize((int(hat.width * 0.52), int(hat.height * 0.52)),
                 Image.LANCZOS)
hat = hat.rotate(-16, resample=Image.BICUBIC, expand=True)

# flour dust on robot: splats + speckles
for (x, y, r) in [(CX - 150, 380, 30), (CX + 140, 560, 24), (CX - 120, 700, 20),
                  (CX + 96, 660, 16), (CX - 60, 348, 18)]:
    for k in range(7):
        ang = k * 2.4
        ellipse(x + r * 0.7 * math.cos(ang) - r * 0.55,
                y + r * 0.7 * math.sin(ang) - r * 0.55,
                x + r * 0.7 * math.cos(ang) + r * 0.55,
                y + r * 0.7 * math.sin(ang) + r * 0.55,
                fill=(255, 255, 255, 215))
for _ in range(90):
    x = random.uniform(CX - 260, CX + 260)
    y = random.uniform(300, 860)
    r = random.uniform(2, 6)
    ellipse(x - r, y - r, x + r, y + r, fill=(255, 255, 255, 200))

# ---------- the lopsided loaf on a tray, held high ----------
# tray
ellipse(CX - 300, 372, CX + 300, 428, fill=(150, 160, 168))
ellipse(CX - 300, 372, CX + 300, 428, outline=(108, 120, 130), width=int(sc(5)))
ellipse(CX - 262, 380, CX + 262, 418, fill=(196, 206, 212))

loaf = Image.new("RGBA", (sc(640), sc(420)), (0, 0, 0, 0))
ld = ImageDraw.Draw(loaf)


def lell(x0, y0, x1, y1, **kw):
    ld.ellipse([sc(x0), sc(y0), sc(x1), sc(y1)], **kw)


# lopsided body: one huge bulging side, one squashed side
lell(60, 130, 470, 380, fill=(214, 140, 66, 255))       # main mass
lell(330, 60, 620, 330, fill=(226, 156, 76, 255))       # big bulge, high right
lell(40, 210, 300, 385, fill=(204, 128, 58, 255))       # squashed left toe
lell(120, 120, 430, 300, fill=(238, 176, 96, 255))      # top sheen
lell(380, 84, 580, 240, fill=(246, 194, 112, 255))
# darker crust patches, warm and soft
for (x, y, w, h) in [(170, 262, 96, 44), (440, 238, 110, 52), (110, 312, 70, 34),
                     (516, 168, 66, 38)]:
    lell(x, y, x + w, y + h, fill=(196, 116, 52, 110))
# scoring slashes: tapered leaf shapes that open along the crust
for (x, y, ln, ang) in [(185, 198, 118, -22), (315, 158, 138, -22),
                        (452, 134, 118, -22)]:
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    vx, vy = -uy, ux
    for wid, col in [(17, (244, 214, 168, 255)), (10, (253, 238, 204, 255))]:
        pts = []
        for i in range(21):
            t = i / 20 - 0.5
            wdt = wid * math.cos(t * math.pi)
            pts.append((sc(x + ux * ln * t + vx * wdt),
                        sc(y + uy * ln * t + vy * wdt)))
        for i in range(20, -1, -1):
            t = i / 20 - 0.5
            wdt = wid * math.cos(t * math.pi)
            pts.append((sc(x + ux * ln * t - vx * wdt),
                        sc(y + uy * ln * t - vy * wdt)))
        ld.polygon(pts, fill=col)
# flour dusting on top
for _ in range(120):
    x = random.uniform(90, 580)
    y = random.uniform(80, 230)
    r = random.uniform(2, 7)
    lell(x - r, y - r, x + r, y + r, fill=(255, 252, 244, 190))
# a comical extra bump with a face-like knot
lell(520, 250, 616, 340, fill=(232, 164, 84, 255))
lell(552, 282, 584, 312, fill=(196, 116, 52, 255))
loaf = loaf.rotate(-7, resample=Image.BICUBIC, expand=True)
img.paste(loaf, (int(sc(CX - 330)), int(sc(6))), loaf)
# the chef hat has landed on the loaf's big bulge
img.paste(hat, (int(sc(CX + 150)), int(sc(-6))), hat)
d = ImageDraw.Draw(img, "RGBA")

# steam curls
for sx, ph in [(-150, 0), (-30, 1.6), (100, 3.1), (210, 4.4)]:
    pts = []
    for i in range(31):
        t = i / 30
        x = CX + sx + 26 * math.sin(t * 5.2 + ph)
        y = 96 - t * 78
        pts.append((x, y))
    line(pts, (255, 255, 255, 190), 11)

# sparkles around the loaf
for (x, y, r) in [(CX - 320, 150, 26), (CX + 330, 110, 30), (CX + 300, 300, 20),
                  (CX - 350, 320, 18), (CX + 60, 40, 20)]:
    poly([(x, y - r), (x + r * 0.28, y - r * 0.28), (x + r, y),
          (x + r * 0.28, y + r * 0.28), (x, y + r), (x - r * 0.28, y + r * 0.28),
          (x - r, y), (x - r * 0.28, y - r * 0.28)], fill=(255, 214, 92))

# TA-DA! burst, top-left
bx, by = 168, 168
burst = []
for i in range(24):
    ang = i * math.pi / 12
    rad = 118 if i % 2 == 0 else 88
    burst.append((bx + rad * math.cos(ang), by + rad * math.sin(ang) * 0.78))
poly(burst, fill=(226, 96, 84))
poly(burst, outline=(188, 66, 56), width=int(sc(5)))
d.text((sc(bx), sc(by)), "TA-DA!", font=font(46), anchor="mm",
       fill=(255, 248, 230))

# falling flour puffs near hands
for (x, y, r) in [(CX - 300, 470, 22), (CX + 306, 452, 18), (CX - 268, 560, 14),
                  (CX + 276, 548, 15)]:
    ellipse(x - r, y - r * 0.7, x + r, y + r * 0.7, fill=(255, 255, 255, 170))

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("wrote entry.png", out.size)
