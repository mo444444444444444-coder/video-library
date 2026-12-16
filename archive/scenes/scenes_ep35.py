#!/usr/bin/env python3
"""scenes_ep35.py - «صَديقُ المَطَر» - a rain episode.

Look: heavy grey clouds that break into rain, wet ground with puddles, a rooftop
where the flour sack sits and later leaks, and a clean morning after. Rain is drawn
as short pale capsules so it reads at a glance without hiding the faces.
"""
import math
import random

import rig
from paperart import Canvas, hx

from scenes_ep24 import (GROUND, BAND_Y, WALL_TOP, _actor, _sun, _birds, _hills,
                         _wall, _crowd, _stones, _seedling)
from scenes_ep25 import _housefront, _palms, room
from scenes_ep27 import yard_a

SALIM = dict(kind="boy", s=1.34)
KARIM = dict(kind="boy", s=1.30, fig=dict(dress=hx("#C7CFD6"), vest=hx("#8A5A4A")))
BASHIR = dict(kind="boy", s=1.28, fig=dict(dress=hx("#D8D2BE"), vest=hx("#4E6A5A")))
UMM = dict(kind="granny", s=1.32, fig=dict(dress=hx("#B9C6BE")))

CLOUD_DARK = (104, 108, 118)
CLOUD_MID = (146, 150, 158)
CLOUD_LIGHT = (198, 202, 208)
WET = (150, 132, 106)
PUDDLE = (168, 182, 190)


def _clouds(cv, seed=2101, n=5, y=(110, 330), dark=True):
    rnd = random.Random(seed)
    lay = cv.layer((-60, 40, 1140, 700))
    for i in range(n):
        cx = rnd.uniform(-40, 1080)
        cy = rnd.uniform(y[0], y[1])
        w = rnd.uniform(150, 260)
        base = CLOUD_DARK if dark else CLOUD_MID
        for k in range(5):
            r = w * rnd.uniform(0.34, 0.58)
            dx = rnd.uniform(-w * 0.45, w * 0.45)
            dy = rnd.uniform(-r * 0.22, r * 0.22)
            lay.ell((cx + dx - r, cy + dy - r * 0.60, cx + dx + r, cy + dy + r * 0.60),
                    base if k % 2 else CLOUD_MID)
        lay.ell((cx - w * 0.30, cy - w * 0.34, cx + w * 0.24, cy - w * 0.02), CLOUD_LIGHT)
        lay.ell((cx - w * 0.10, cy - w * 0.46, cx + w * 0.40, cy - w * 0.16), CLOUD_LIGHT)
    cv.paste(lay)


def _rain(cv, seed=2111, n=170, top=60, bottom=BAND_Y + 20, col=(196, 212, 224)):
    rnd = random.Random(seed)
    lay = cv.layer((-40, -40, 1140, BAND_Y + 60))
    for i in range(n):
        x = rnd.uniform(-20, 1100)
        y = rnd.uniform(top, bottom)
        h = rnd.uniform(28, 58)
        lay.capsule((x, y), (x - 8, y + h), 1.6, col)
    cv.paste(lay)


def _puddles(cv, seed=2121, n=5):
    rnd = random.Random(seed)
    lay = cv.layer((-40, GROUND + 10, 1140, BAND_Y + 20))
    for i in range(n):
        x = rnd.uniform(60, 1020)
        y = rnd.uniform(GROUND + 70, BAND_Y - 40)
        w = rnd.uniform(70, 140)
        lay.ell((x - w, y - w * 0.24, x + w, y + w * 0.24), PUDDLE)
        lay.ell((x - w * 0.7, y - w * 0.16, x + w * 0.6, y + w * 0.12), (196, 208, 214))
    cv.paste(lay)


def _sack(cv, x, base, s=1.0):
    """A flour sack: rounded top, a tied neck, a soft squashed body and a shadow."""
    lay = cv.layer((x - 160 * s, base - 260 * s, x + 160 * s, base + 40 * s))
    lay.ell((x - 110 * s, base - 10 * s, x + 110 * s, base + 26 * s), (120, 104, 84))
    lay.ell((x - 104 * s, base - 190 * s, x + 104 * s, base + 6 * s), (216, 198, 162))
    lay.ell((x - 78 * s, base - 236 * s, x + 78 * s, base - 120 * s), (222, 206, 170))
    lay.rr((x - 34 * s, base - 268 * s, x + 34 * s, base - 214 * s), 16 * s, (198, 180, 144))
    lay.capsule((x - 30 * s, base - 250 * s), (x + 30 * s, base - 250 * s), 7 * s, (150, 120, 88))
    lay.ell((x - 46 * s, base - 120 * s, x + 46 * s, base - 44 * s), (200, 182, 146))
    cv.paste(lay)


def _sky(cv, kind="heavy"):
    if kind == "heavy":
        cv.fill_grad([(0.0, hx("#6E7886")), (0.30, hx("#9AA3AC")), (0.55, hx("#C3C6C2")),
                      (0.80, hx("#D9D2BE")), (1.0, hx("#C9BC9E"))])
    elif kind == "rain":
        cv.fill_grad([(0.0, hx("#5A6472")), (0.32, hx("#828C96")), (0.60, hx("#AEB2B2")),
                      (0.84, hx("#C4BCA8")), (1.0, hx("#A89C86"))])
    else:                                              # clean morning
        cv.fill_grad([(0.0, hx("#9CC0DA")), (0.30, hx("#CDDCDA")), (0.58, hx("#EFE6C8")),
                      (0.82, hx("#EAD2AA")), (1.0, hx("#D2B78E"))])
        _sun(cv, 740, 360, 78, (252, 232, 186))


def _ground(cv, wet=False):
    lay = cv.layer((-60, GROUND - 30, 1140, BAND_Y + 40))
    lay.rr((-60, GROUND - 30, 1140, BAND_Y + 40), 0, WET if wet else (206, 180, 142))
    lay.rr((-60, GROUND - 30, 1140, GROUND + 20), 0, (138, 118, 92) if wet else (186, 160, 124))
    cv.paste(lay)


def _street(kind, seed, wet=False, rain=False, houses=True):
    cv = Canvas(R=2.0, seed=seed)
    _sky(cv, kind)
    _clouds(cv, seed + 3, 5 if kind != "morning" else 2, dark=(kind != "morning"))
    _hills(cv, (150, 158, 150) if wet else (176, 186, 172), y=1015, h=160, seed=seed + 5)
    if houses:
        _housefront(cv, -60, 470, 1010, col=(196, 168, 132) if wet else (206, 176, 138), door=200)
        _housefront(cv, 600, 1140, 1010, col=(188, 162, 128) if wet else (198, 170, 134),
                    roof=(150, 104, 72), door=800, win=2)
    _palms(cv, (60, 1030), GROUND - 6, h=600, seed=seed + 7)
    _ground(cv, wet=wet)
    if wet:
        _puddles(cv, seed + 9, 6)
    rig.grass_clusters(cv, (-40, GROUND + 30, 1120, BAND_Y + 8), n=12, h=(32, 88), seed=seed + 11)
    if rain:
        _rain(cv, seed + 13)
    return cv.img


def street_clouds():
    return _street("heavy", 2201)


def street_rain():
    return _street("rain", 2211, wet=True, rain=True)


def yard_clouds():
    """The yard behind the house: cart, ladder, the sack waiting on the roof edge."""
    cv = Canvas(R=2.0, seed=2221)
    _sky(cv, "heavy")
    _clouds(cv, 2223, 5)
    _hills(cv, (160, 168, 158), y=1015, h=170, seed=2225)
    _housefront(cv, 420, 1140, 1000, col=(198, 170, 134), roof=(150, 104, 72), door=900)
    _palms(cv, (120,), GROUND - 6, h=560, seed=2227)
    _ground(cv, wet=False)
    lay = cv.layer((120, GROUND - 60, 520, GROUND + 160))
    lay.rr((150, GROUND - 40, 470, GROUND + 60), 10, (168, 132, 84))      # cart bed
    lay.ell((200, GROUND + 40, 300, GROUND + 120), (150, 122, 86))        # wheel
    lay.ell((236, GROUND + 74, 264, GROUND + 88), (96, 76, 54))
    lay.capsule((470, GROUND - 30), (560, GROUND - 90), 6, (120, 92, 60))  # ladder
    lay.capsule((500, GROUND - 10), (590, GROUND - 70), 6, (120, 92, 60))
    for k in range(4):
        lay.capsule((492 + k * 14, GROUND - 26 - k * 15), (582 + k * 14, GROUND - 86 - k * 15), 3, (140, 110, 74))
    cv.paste(lay)
    rig.grass_clusters(cv, (-40, GROUND + 30, 1120, BAND_Y + 8), n=12, h=(32, 88), seed=2229)
    return cv.img


def roof_rain():
    """On the roof: a tall parapet with a crack in it, the boy reaching the crack,
    the flour sack and real tools resting on the parapet cap, wet roof underfoot."""
    cv = Canvas(R=2.0, seed=2231)
    _sky(cv, "rain")
    _clouds(cv, 2233, 5)
    _hills(cv, (128, 134, 132), y=1010, h=150, seed=2234)
    top = GROUND - 330
    lay = cv.layer((-60, top - 60, 1140, BAND_Y + 40))
    lay.rr((-60, GROUND - 20, 1140, BAND_Y + 40), 0, (152, 134, 110))       # roof deck
    lay.rr((-60, GROUND - 44, 1140, GROUND - 12), 0, (126, 110, 90))
    lay.rr((-60, top, 1140, GROUND + 12), 0, (198, 170, 134))               # parapet face
    lay.rr((-60, top - 34, 1140, top + 2), 0, (150, 104, 72))               # cap
    for k in range(6):                                                      # wall courses
        y = top + 40 + k * 46
        lay.rr((-60, y, 1140, y + 4), 2, (186, 158, 124))
    cv.paste(lay)
    # the crack in the parapet, with fresh mortar over its lower half
    lay2 = cv.layer((580, GROUND - 340, 820, GROUND + 20))
    lay2.rr((632, GROUND - 266, 752, GROUND - 62), 12, (192, 166, 128))
    pts = [(668, GROUND - 330), (702, GROUND - 272), (660, GROUND - 216),
           (710, GROUND - 148), (668, GROUND - 82), (704, GROUND - 14)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        lay2.capsule((x0, y0), (x1, y1), 6.6, (82, 64, 50))
    cv.paste(lay2)
    # flour sack sitting on the cap
    _sack(cv, 350, top - 12, s=0.62)
    # tools resting on the cap, each with its own shadow
    tools = cv.layer((560, GROUND - 330, 800, GROUND - 170))
    blade = [(650, GROUND - 260), (714, GROUND - 242), (706, GROUND - 196), (654, GROUND - 216)]
    sh = [(x + 5, y + 6) for x, y in blade]
    tools.poly(sh, (150, 128, 104))                                          # shadow on the wall
    tools.capsule((592, GROUND - 270), (652, GROUND - 256), 7, (96, 66, 40)) # dark wooden handle
    tools.poly(blade, (186, 190, 196))                                       # steel blade
    tools.line([(654, GROUND - 256), (710, GROUND - 239)], 2.4, (224, 228, 234))
    cv.paste(tools)
    tools2 = cv.layer((180, top - 90, 340, top + 30))
    tools2.ell((196, top - 16, 312, top + 6), (150, 130, 104))
    tools2.rr((206, top - 78, 300, top - 10), 10, (140, 112, 74))           # mortar bucket
    tools2.ell((212, top - 84, 294, top - 62), (186, 168, 140))
    cv.paste(tools2)
    _puddles(cv, 2236, 4)
    _rain(cv, 2235, 190)
    return cv.img


def room_rain():
    """A room under a leaking roof: a real ceiling slab with planks and a crack, the
    damp stain growing below it, a chain of drips into a pot on a big rug, wet floor,
    lamp, window with rain outside and a flour sack in the corner."""
    cv = Canvas(R=2.0, seed=2241)
    cv.fill_grad([(0.0, hx("#4E4A42")), (0.45, hx("#6E6254")), (1.0, hx("#87765F"))])
    lay = cv.layer((-60, -60, 1140, BAND_Y + 40))
    lay.rr((-60, 300, 1140, GROUND + 40), 0, (124, 112, 98))                # wall
    lay.rr((-60, -60, 1140, 296), 0, (84, 76, 68))                          # ceiling slab
    lay.rr((-60, 292, 1140, 320), 0, (66, 60, 54))                          # ceiling edge
    for k in range(5):                                                       # plank lines
        y = 10 + k * 58
        lay.rr((-60, y, 1140, y + 5), 2, (68, 62, 56))
    for k in range(4):                                                       # plank joints
        x = 120 + k * 260
        lay.rr((x, -60, x + 5, 296), 2, (72, 66, 60))
    lay.rr((-60, GROUND - 120, 1140, GROUND + 40), 0, (136, 114, 88))       # floor
    lay.rr((-60, GROUND - 134, 1140, GROUND - 110), 6, (100, 84, 66))
    cv.paste(lay)
    # the crack on the ceiling, with the damp stain spreading below it
    lay2 = cv.layer((380, 40, 780, GROUND))
    lay2.ell((470, 236, 690, 420), (106, 94, 82))
    lay2.ell((498, 262, 662, 396), (96, 86, 76))
    lay2.ell((524, 288, 636, 372), (88, 78, 70))
    pts = [(556, 46), (588, 104), (548, 158), (596, 208), (560, 262), (600, 300)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        lay2.capsule((x0, y0), (x1, y1), 5.0, (44, 38, 34))
    cv.paste(lay2)
    # window with rain outside
    lay3 = cv.layer((800, 380, 1040, 800))
    lay3.rr((786, 366, 1054, 814), 10, (86, 74, 62))
    lay3.rr((800, 380, 1040, 800), 8, (84, 96, 108))
    for k in range(26):
        rnd = random.Random(3100 + k)
        x = rnd.uniform(806, 1034)
        y = rnd.uniform(388, 760)
        lay3.capsule((x, y), (x - 5, y + 26), 1.4, (186, 200, 212))
    lay3.rr((912, 380, 928, 800), 4, (86, 74, 62))
    lay3.rr((800, 578, 1040, 592), 4, (86, 74, 62))
    cv.paste(lay3)
    # hanging lamp
    lay4 = cv.layer((200, 290, 380, 620))
    lay4.capsule((286, 296), (286, 486), 3.0, (70, 62, 54))
    lay4.rr((240, 486, 332, 560), 12, (198, 168, 108))
    lay4.ell((252, 552, 320, 582), (250, 232, 176))
    cv.paste(lay4)
    # a big rug under the pot
    lay5 = cv.layer((100, GROUND - 80, 940, GROUND + 120))
    lay5.rr((130, GROUND - 58, 910, GROUND + 92), 18, (116, 80, 72))
    lay5.rr((176, GROUND - 40, 866, GROUND + 70), 14, (146, 104, 92))
    lay5.rr((240, GROUND - 22, 800, GROUND + 46), 10, (168, 122, 104))
    cv.paste(lay5)
    # the pot, its water, ripples, the wet ring and splashes
    px_ = 566
    lay6 = cv.layer((px_ - 260, GROUND - 150, px_ + 260, GROUND + 130))
    lay6.ell((px_ - 236, GROUND - 34, px_ + 236, GROUND + 66), (104, 92, 74))
    lay6.ell((px_ - 160, GROUND - 16, px_ + 160, GROUND + 44), (120, 106, 84))
    lay6.rr((px_ - 96, GROUND - 116, px_ + 96, GROUND + 6), 20, (152, 122, 94))
    lay6.rr((px_ - 108, GROUND - 132, px_ + 108, GROUND - 100), 12, (130, 104, 80))
    lay6.ell((px_ - 88, GROUND - 124, px_ + 88, GROUND - 96), (118, 138, 146))
    for r in (24, 44, 64):
        lay6.ell((px_ - r, GROUND - 118 - r * 0.16, px_ + r, GROUND - 118 + r * 0.16),
                 (152, 170, 178))
    for k in range(10):                                                     # splashes
        rnd = random.Random(3200 + k)
        sx = px_ + rnd.uniform(-150, 150)
        sy = GROUND - 132 + rnd.uniform(-18, 10)
        r = rnd.uniform(3, 6)
        lay6.ell((sx - r, sy - r, sx + r, sy + r), (176, 192, 200))
    cv.paste(lay6)
    # a continuous chain of drops from the crack down to the water
    lay7 = cv.layer((px_ - 40, 300, px_ + 40, GROUND - 110))
    y = 306
    while y < GROUND - 128:
        lay7.ell((px_ - 9, y, px_ + 9, y + 34), (198, 212, 220))
        y += 52
    cv.paste(lay7)
    # the flour sack in the corner
    _sack(cv, 210, GROUND + 4, s=0.72)
    return cv.img


def morning_after():
    return _street("morning", 2251, wet=True)


def home_morning():
    return _street("morning", 2261)


DECOR = dict(street_clouds=street_clouds, street_rain=street_rain, yard_clouds=yard_clouds,
             roof_rain=roof_rain, room_rain=room_rain, morning_after=morning_after,
             home_morning=home_morning, room=room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="street_clouds", cam=A, actors=[]),
    2: dict(decor="room", cam=B, actors=[_actor(UMM, 720, seed=0.4, arm_l=56, arm_r=60)]),
    3: dict(decor="roof_rain", cam=C, actors=[]),
    4: dict(decor="street_clouds", cam=D, actors=[_actor(SALIM, 560, seed=1.1, arm_l=58, arm_r=62),
                                                  _actor(KARIM, 800, flip=True, seed=1.6, arm_l=60, arm_r=54)]),
    5: dict(decor="street_clouds", cam=E, actors=[_actor(KARIM, 640, seed=2.0, arm_l=64, arm_r=44)]),
    6: dict(decor="home_morning", cam=F, actors=[_actor(SALIM, 700, seed=0.8, arm_l=54, arm_r=58)]),
    7: dict(decor="street_clouds", cam=A, actors=[_actor(KARIM, 640, seed=1.4, arm_l=62, arm_r=46)]),
    8: dict(decor="street_clouds", cam=B, actors=[_actor(SALIM, 560, seed=1.9, arm_l=58, arm_r=62),
                                                  _actor(KARIM, 800, flip=True, seed=2.2, arm_l=60, arm_r=52)]),
    9: dict(decor="street_clouds", cam=C, actors=[_actor(BASHIR, 660, seed=1.0, arm_l=54, arm_r=58)]),
    10: dict(decor="street_clouds", cam=D, actors=[_actor(BASHIR, 660, seed=1.7, arm_l=60, arm_r=50)]),
    11: dict(decor="yard_clouds", cam=E, actors=[_actor(SALIM, 700, seed=1.2, arm_l=62, arm_r=44),
                                                 _actor(BASHIR, 880, flip=True, seed=2.1, arm_l=60, arm_r=48)]),
    12: dict(decor="yard_clouds", cam=F, actors=[_actor(SALIM, 700, seed=1.8, arm_l=64, arm_r=42),
                                                 _actor(BASHIR, 880, flip=True, seed=0.9, arm_l=58, arm_r=52)]),
    13: dict(decor="street_rain", cam=A, actors=[_actor(SALIM, 560, seed=2.2, arm_l=60, arm_r=50),
                                                 _actor(BASHIR, 800, flip=True, seed=1.3, arm_l=58, arm_r=52)]),
    14: dict(decor="room_rain", cam=B, actors=[_actor(SALIM, 700, seed=1.5, arm_l=56, arm_r=60),
                                               _actor(BASHIR, 880, flip=True, seed=2.0, arm_l=54, arm_r=58)]),
    15: dict(decor="room_rain", cam=C, actors=[_actor(UMM, 700, seed=1.0, arm_l=54, arm_r=58)]),
    16: dict(decor="room_rain", cam=D, actors=[]),
    17: dict(decor="room_rain", cam=E, actors=[_actor(SALIM, 720, seed=1.6, arm_l=52, arm_r=56)]),
    18: dict(decor="room_rain", cam=F, actors=[_actor(BASHIR, 700, seed=2.3, arm_l=62, arm_r=44)]),
    19: dict(decor="roof_rain", cam=A, actors=[_actor(BASHIR, 512, seed=1.1, arm_l=112, arm_r=106)]),
    20: dict(decor="roof_rain", cam=B, actors=[_actor(BASHIR, 528, seed=1.9, arm_l=100, arm_r=92)]),
    21: dict(decor="morning_after", cam=C, actors=[_actor(KARIM, 640, seed=1.4, arm_l=60, arm_r=50)]),
    22: dict(decor="morning_after", cam=D, actors=[_actor(KARIM, 560, seed=2.0, arm_l=62, arm_r=46),
                                                  _actor(SALIM, 800, flip=True, seed=1.2, arm_l=56, arm_r=60)]),
    23: dict(decor="morning_after", cam=E, actors=[_actor(SALIM, 700, seed=1.8, arm_l=58, arm_r=62)]),
    24: dict(decor="morning_after", cam=F, actors=[_actor(KARIM, 700, seed=0.7, arm_l=52, arm_r=56)]),
    25: dict(decor="morning_after", cam=A, actors=[_actor(BASHIR, 680, seed=1.5, arm_l=58, arm_r=54)]),
    26: dict(decor="morning_after", cam=B, actors=[_actor(UMM, 700, seed=2.1, arm_l=54, arm_r=58)]),
    27: dict(decor="morning_after", cam=C, actors=[_actor(SALIM, 720, seed=1.0, arm_l=54, arm_r=58)]),
}


def title_card():
    return street_clouds()


def moral_card():
    return morning_after()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep35/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
