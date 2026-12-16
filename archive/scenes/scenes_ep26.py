#!/usr/bin/env python3
"""scenes_ep26.py - «قِنديلُ الحَيِّ» - 3 new decors (street / storm / lamplit) + the
approved interior. One ground line, depth layers, one sun per location, and a
camera that changes between scenes (no 90s on one framing).
"""
import math
import random

import rig
from paperart import Canvas, hx

from scenes_ep24 import (GROUND, BAND_Y, WALL_TOP, _actor, _sun, _birds, _hills,
                         _wall, _crowd, _stones, _seedling)
from scenes_ep25 import _ladder, _housefront, _palms, room

SALIM = dict(kind="boy", s=1.34)
RASHID = dict(kind="granny", s=1.40, fig=dict(dress=hx("#C9C0AE")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))


def _lamppost(cv, x, base, lit=False, h=820, glass=(196, 214, 206), rim=None):
    """Iron lamp post: pole, bracket, glass housing. lit -> warm glow + light pool."""
    lay = cv.layer((x - 290, base - h - 260, x + 290, base + 60))
    if lit:
        cx, cy = x, base - h + 40
        for k in range(14):
            rr = 238 - k * 15
            f = (k / 13.0) ** 1.5
            c = tuple(int((232, 208, 160)[i] * (1 - f) + (255, 236, 176)[i] * f) for i in range(3))
            lay.ell((cx - rr, cy - rr, cx + rr, cy + rr), c)
        # light pool on the ground
        lay.ell((x - 190, base - 26, x + 190, base + 26), (214, 190, 140))
    lay.rr((x - 7, base - h, x + 7, base), 4, (78, 74, 70))
    lay.ell((x - 54, base - 12, x + 54, base + 16), (150, 130, 100))      # ground shadow
    lay.rr((x - 40, base - 26, x + 40, base + 2), 8, (104, 98, 92))       # stone plinth
    lay.rr((x - 30, base - 44, x + 30, base - 22), 6, (118, 112, 104))
    lay.rr((x - 40, base - h - 6, x + 40, base - h + 8), 5, (78, 74, 70))
    if rim:
        lay.rr((x - 40, base - h - 12, x + 40, base - h + 46), 10, rim)
    lay.rr((x - 34, base - h - 6, x + 34, base - h + 40), 8, (86, 82, 76))
    lay.rr((x - 26, base - h + 40, x + 26, base - h + 118), 8,
           (252, 226, 150) if lit else glass)
    lay.rr((x - 34, base - h + 112, x + 34, base - h + 128), 6, (86, 82, 76))
    cv.paste(lay)


def _rain(cv, n=90, seed=7, slant=26, col=(214, 226, 236)):
    rnd = random.Random(seed)
    lay = cv.layer((-40, -20, 1140, 1920))
    for i in range(n):
        x = rnd.uniform(-30, 1110)
        y = rnd.uniform(0, 1860)
        ln = rnd.uniform(40, 120)
        lay.line([(x, y), (x + slant, y + ln)], 2, col)
    cv.paste(lay)


# ---------------------------------------------------------------- decors
def street():
    """Daytime lane with the lamp post in the mid layer."""
    cv = Canvas(R=2.0, seed=311)
    cv.fill_grad([(0.0, hx("#C3D6DE")), (0.30, hx("#DEE6D6")), (0.56, hx("#F3E7C8")),
                  (0.78, hx("#F0DAB4")), (1.0, hx("#D9C29C"))])
    _sun(cv, 296, 420, 88, (250, 214, 156))
    _birds(cv, (140, 330, 640, 500), n=3, seed=71)
    _hills(cv, (178, 192, 186), y=1010, h=180, seed=73)
    _housefront(cv, -60, 400, 1040, col=(212, 182, 144), door=140)
    _housefront(cv, 700, 1140, 1000, col=(198, 168, 132), door=860)
    _wall(cv, WALL_TOP + 40, GROUND + 10, (188, 164, 126), cap=(160, 134, 100), x0=400, x1=700)
    _crowd(cv, GROUND - 4, (470, 560, 640), s=0.62)
    _lamppost(cv, 560, GROUND - 2, lit=False)
    for i, x in enumerate((210, 300, 980)):
        _seedling(cv, x, GROUND - 6, h=120 + (i % 2) * 18, wilt=0.0, seed=75 + i)
    _stones(cv, GROUND - 50, GROUND + 6, 8, seed=77)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=20, h=(40, 116), seed=79)
    return cv.img


def storm():
    """Night storm: dark sky, rain, the lamp glass dark, wet ground."""
    cv = Canvas(R=2.0, seed=313)
    cv.fill_grad([(0.0, hx("#243044")), (0.26, hx("#3A4A62")), (0.50, hx("#5E6C82")),
                  (0.66, hx("#7C8698")), (0.80, hx("#59616E")), (1.0, hx("#3A3F49"))])
    _hills(cv, (46, 54, 68), y=1010, h=180, seed=81)
    _housefront(cv, -60, 400, 1040, col=(96, 88, 84), roof=(72, 66, 62), door=140, win=2)
    _housefront(cv, 700, 1140, 1000, col=(88, 82, 78), roof=(66, 60, 58), door=860, win=1)
    _wall(cv, WALL_TOP + 40, GROUND + 10, (74, 74, 76), cap=(58, 58, 62), x0=400, x1=700)
    _lamppost(cv, 560, GROUND - 2, lit=False, glass=(58, 66, 78), rim=(96, 106, 122))
    _stones(cv, GROUND - 50, GROUND + 6, 8, seed=83)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(36, 104), seed=85,
                       colours=[(52, 60, 52), (44, 52, 46)])
    _rain(cv, n=110, seed=87)
    return cv.img


def lamplit():
    """Evening: the lamp is lit, warm pool of light, crowd gathered."""
    cv = Canvas(R=2.0, seed=317)
    cv.fill_grad([(0.0, hx("#6E7FA0")), (0.28, hx("#9A93A2")), (0.54, hx("#C9A98C")),
                  (0.76, hx("#C79B72")), (1.0, hx("#A87C55"))])
    _sun(cv, 168, 706, 46, (238, 196, 158))
    _birds(cv, (150, 330, 600, 470), n=3, seed=89)
    _hills(cv, (96, 96, 108), y=1010, h=180, seed=91)
    _housefront(cv, -60, 400, 1040, col=(140, 120, 104), roof=(104, 82, 64), door=140, win=2)
    _housefront(cv, 700, 1140, 1000, col=(128, 110, 96), roof=(96, 76, 60), door=860, win=1)
    _wall(cv, WALL_TOP + 40, GROUND + 10, (118, 102, 88), cap=(96, 82, 70), x0=400, x1=700)
    _crowd(cv, GROUND - 4, (440, 500, 620, 680), cols=[(72, 70, 84), (86, 78, 88), (64, 66, 80)],
           s=0.60)
    _lamppost(cv, 560, GROUND - 2, lit=True)
    _stones(cv, GROUND - 50, GROUND + 6, 8, seed=93)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(34, 96), seed=95,
                       colours=[(74, 72, 52), (60, 62, 48)])
    return cv.img


DECOR = dict(street=street, storm=storm, lamplit=lamplit, room=room)

# six camera setups so consecutive scenes never share a framing
A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="street", cam=A, actors=[_actor(RASHID, 300, seed=0.4, arm_l=34, arm_r=40)]),
    2: dict(decor="room", cam=B, actors=[_actor(SALIM, 470, y=1600, seed=0.9, arm_l=22, arm_r=28)]),
    3: dict(decor="storm", cam=C, actors=[_actor(SALIM, 330, seed=1.2, arm_l=48, arm_r=54)]),
    4: dict(decor="storm", cam=E, actors=[_actor(RASHID, 700, flip=True, seed=1.6, arm_l=30, arm_r=36)]),
    5: dict(decor="storm", cam=A, actors=[_actor(SALIM, 420, seed=0.7, arm_l=26, arm_r=30)]),
    6: dict(decor="room", cam=F, actors=[_actor(SALIM, 430, y=1600, seed=1.8, arm_l=18, arm_r=22)]),
    7: dict(decor="street", cam=D, actors=[_actor(SALIM, 380, seed=1.1, arm_l=44, arm_r=48)]),
    8: dict(decor="street", cam=C, actors=[_actor(SALIM, 620, flip=True, seed=0.6, arm_l=58, arm_r=62)]),
    9: dict(decor="street", cam=B, actors=[_actor(SALIM, 400, seed=1.5, arm_l=36, arm_r=40),
                                          _actor(UMM, 700, flip=True, seed=2.0, mute=True)]),
    10: dict(decor="street", cam=E, actors=[_actor(RASHID, 360, seed=0.8, arm_l=28, arm_r=34)]),
    11: dict(decor="street", cam=A, actors=[_actor(SALIM, 420, seed=2.1, arm_l=40, arm_r=46),
                                           _actor(RASHID, 700, flip=True, seed=1.3, mute=True)]),
    12: dict(decor="street", cam=C, actors=[_actor(RASHID, 380, seed=1.0, arm_l=20, arm_r=26)]),
    13: dict(decor="street", cam=F, actors=[_actor(RASHID, 460, seed=1.7, arm_l=46, arm_r=52)]),
    14: dict(decor="street", cam=D, actors=[_actor(RASHID, 340, seed=0.5, arm_l=38, arm_r=44)]),
    15: dict(decor="street", cam=B, actors=[_actor(RASHID, 380, seed=1.4, arm_l=42, arm_r=48),
                                           _actor(SALIM, 690, flip=True, seed=0.9, mute=True)]),
    16: dict(decor="street", cam=E, actors=[_actor(SALIM, 560, seed=2.2, arm_l=62, arm_r=66)]),
    17: dict(decor="street", cam=A, actors=[_actor(RASHID, 400, seed=1.2, arm_l=34, arm_r=38)]),
    18: dict(decor="street", cam=C, actors=[_actor(SALIM, 470, seed=0.7, arm_l=48, arm_r=52)]),
    19: dict(decor="street", cam=F, actors=[_actor(SALIM, 430, seed=1.9, arm_l=44, arm_r=50)]),
    20: dict(decor="lamplit", cam=B, actors=[_actor(SALIM, 420, seed=1.1, arm_l=52, arm_r=58)]),
    21: dict(decor="lamplit", cam=D, actors=[_actor(SALIM, 460, seed=0.6, arm_l=44, arm_r=48)]),
    22: dict(decor="room", cam=C, actors=[_actor(UMM, 450, y=1600, seed=1.5, arm_l=30, arm_r=36)]),
    23: dict(decor="street", cam=E, actors=[_actor(SALIM, 380, seed=1.8, arm_l=38, arm_r=42)]),
    24: dict(decor="street", cam=A, actors=[_actor(SALIM, 430, seed=0.9, arm_l=46, arm_r=50),
                                           _actor(UMM, 720, flip=True, seed=1.4, mute=True)]),
    25: dict(decor="lamplit", cam=F, actors=[_actor(SALIM, 470, seed=1.3, arm_l=40, arm_r=44)]),
    26: dict(decor="lamplit", cam=C, actors=[_actor(SALIM, 400, seed=2.0, arm_l=34, arm_r=40),
                                            _actor(RASHID, 680, flip=True, seed=1.0, mute=True)]),
    27: dict(decor="street", cam=B, actors=[_actor(SALIM, 420, seed=1.6, arm_l=44, arm_r=48),
                                           _actor(RASHID, 700, flip=True, seed=0.8, mute=True)]),
}


# ---------------------------------------------------------------- cards
def title_card():
    cv = Canvas(R=2.0, seed=321)
    cv.fill_grad([(0.0, hx("#6E7FA0")), (0.28, hx("#9A93A2")), (0.54, hx("#C9A98C")),
                  (0.76, hx("#C79B72")), (1.0, hx("#A87C55"))])
    _sun(cv, 168, 706, 46, (238, 196, 158))
    _birds(cv, (150, 360, 640, 520), n=4, seed=97)
    _hills(cv, (96, 96, 108), y=990, h=180, seed=99)
    _housefront(cv, -60, 420, 1040, col=(140, 120, 104), roof=(104, 82, 64), door=160)
    _housefront(cv, 720, 1140, 1000, col=(128, 110, 96), roof=(96, 76, 60), door=880)
    _lamppost(cv, 560, GROUND - 2, lit=True)
    for i, x in enumerate((230, 330, 1010)):
        _seedling(cv, x, GROUND - 6, h=130 + (i % 2) * 16, wilt=0.0, seed=101 + i)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=20, h=(34, 96), seed=103)
    return cv.img


def moral_card():
    cv = Canvas(R=2.0, seed=323)
    cv.fill_grad([(0.0, hx("#6E7FA0")), (0.28, hx("#9A93A2")), (0.54, hx("#C9A98C")),
                  (0.76, hx("#C79B72")), (1.0, hx("#A87C55"))])
    _sun(cv, 168, 706, 44, (238, 196, 158))
    _hills(cv, (96, 96, 108), y=1000, h=170, seed=105)
    _housefront(cv, -60, 420, 1040, col=(140, 120, 104), roof=(104, 82, 64), door=160)
    _lamppost(cv, 560, GROUND - 2, lit=True)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(30, 84), seed=107,
                       colours=[(74, 72, 52), (60, 62, 48)])
    return cv.img


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep26/images")
    out.mkdir(parents=True, exist_ok=True)
    if "--cards" in sys.argv:
        title_card().convert("RGB").save(out / "title.png")
        moral_card().convert("RGB").save(out / "moral.png")
        print("cards written to", out)
