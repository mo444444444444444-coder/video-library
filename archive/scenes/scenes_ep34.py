#!/usr/bin/env python3
"""scenes_ep34.py - «الطَّريقُ الَّذي أَصلَحَهُ الحَي» - a daylight episode.

Look: a village lane with a broken dirt road, houses and palms on both sides. The
road is the subject, so the lane fills the lower-middle of the frame; the holes are
big enough to read at a glance and the repaired patches are visibly smoother.
"""
import math
import random

import rig
from paperart import Canvas, hx

from scenes_ep24 import (GROUND, BAND_Y, WALL_TOP, _actor, _sun, _birds, _hills,
                         _wall, _crowd, _stones, _seedling)
from scenes_ep25 import _housefront, _palms, room
from scenes_ep27 import yard_a, yard_b

SALIM = dict(kind="boy", s=1.34)
RASHID = dict(kind="granny", s=1.40, fig=dict(dress=hx("#C9C0AE")))
UMM = dict(kind="granny", s=1.30, fig=dict(dress=hx("#B9C6BE")))
OLD = dict(kind="granny", s=1.22, fig=dict(dress=hx("#8E8A96")))
VENDOR = dict(kind="granny", s=1.32, fig=dict(dress=hx("#B7A98C")))

ROAD = (196, 168, 126)
ROAD_DARK = (168, 138, 100)
HOLE = (96, 74, 54)
HOLE_RIM = (150, 118, 84)
STONE = (156, 150, 142)
SAND = (214, 190, 152)


def _sky(cv, dusk=False, sun=(300, 380, 84)):
    if dusk:
        cv.fill_grad([(0.0, hx("#6E6E92")), (0.30, hx("#B99A9A")), (0.55, hx("#E7C08E")),
                      (0.80, hx("#EFD3A2")), (1.0, hx("#D8B98E"))])
        _sun(cv, 320, 470, 92, (250, 206, 148))
    else:
        cv.fill_grad([(0.0, hx("#9FC0DA")), (0.30, hx("#CBD9D8")), (0.58, hx("#EFE3C4")),
                      (0.82, hx("#EAD0A6")), (1.0, hx("#D2B78E"))])
        _sun(cv, sun[0], sun[1], sun[2], (252, 232, 186))


def _clouds(cv, seed=1101, n=3, y=(150, 300)):
    rnd = random.Random(seed)
    lay = cv.layer((-40, 60, 1120, 620))
    for i in range(n):
        cx = rnd.uniform(60, 1020)
        cy = rnd.uniform(y[0], y[1])
        w = rnd.uniform(120, 210)
        for k in range(4):
            r = w * rnd.uniform(0.30, 0.52)
            dx = rnd.uniform(-w * 0.4, w * 0.4)
            dy = rnd.uniform(-r * 0.2, r * 0.2)
            lay.ell((cx + dx - r, cy + dy - r * 0.62, cx + dx + r, cy + dy + r * 0.62),
                    (250, 250, 244))
    cv.paste(lay)


def _lane(cv, holes=0, patches=0, tools=False, cart=False, rubble=0, seed=1111):
    """The road surface across the lower half, plus whatever is on it."""
    top = GROUND - 40
    lay = cv.layer((-60, top - 20, 1140, BAND_Y + 40))
    lay.rr((-60, top, 1140, BAND_Y + 40), 0, ROAD)
    lay.rr((-60, top, 1140, top + 26), 0, ROAD_DARK)
    rnd = random.Random(seed)
    for k in range(90):                                     # grit
        gx, gy = rnd.uniform(-20, 1100), rnd.uniform(top + 20, BAND_Y)
        r = rnd.uniform(1.6, 3.4)
        lay.ell((gx - r, gy - r * 0.7, gx + r, gy + r * 0.7),
                (182, 154, 114) if k % 2 else (208, 182, 142))
    xs = [170, 420, 690, 930]
    for i in range(holes):
        hx_ = xs[i % len(xs)] + rnd.uniform(-26, 26)
        hy = top + 90 + i * 78 + rnd.uniform(-10, 10)
        w = rnd.uniform(78, 104)
        h = w * 0.46
        lay.ell((hx_ - w, hy - h, hx_ + w, hy + h), HOLE_RIM)
        lay.ell((hx_ - w * 0.86, hy - h * 0.82, hx_ + w * 0.86, hy + h * 0.82), HOLE)
        lay.ell((hx_ - w * 0.5, hy - h * 0.2, hx_ + w * 0.2, hy + h * 0.7), (74, 56, 40))
    for i in range(patches):
        px_ = xs[i % len(xs)] + rnd.uniform(-20, 20)
        py = top + 90 + i * 78
        w = rnd.uniform(84, 108)
        lay.ell((px_ - w, py - w * 0.34, px_ + w, py + w * 0.34), (186, 160, 122))
        for k in range(9):                                  # packed stones in the patch
            sx = px_ + rnd.uniform(-w * 0.8, w * 0.8)
            sy = py + rnd.uniform(-w * 0.22, w * 0.22)
            r = rnd.uniform(7, 12)
            lay.ell((sx - r, sy - r * 0.7, sx + r, sy + r * 0.7), STONE)
    if rubble:
        for k in range(rubble):
            sx = rnd.uniform(80, 1000)
            sy = top + rnd.uniform(40, 260)
            r = rnd.uniform(8, 15)
            lay.ell((sx - r, sy - r * 0.7, sx + r, sy + r * 0.7), STONE)
    cv.paste(lay)
    if tools:
        lay2 = cv.layer((560, top + 30, 900, top + 200))
        lay2.capsule((600, top + 120), (660, top + 40), 5.0, (120, 92, 60))     # pick handle
        lay2.ell((640, top + 18, 700, top + 52), (150, 150, 144))               # pick head
        lay2.rr((740, top + 96, 800, top + 130), 8, (140, 112, 74))             # bucket
        lay2.rr((742, top + 70, 798, top + 96), 6, (110, 88, 58))
        cv.paste(lay2)
    if cart:
        lay3 = cv.layer((700, top - 60, 1080, top + 210))
        lay3.ell((760, top + 96, 880, top + 176), (150, 122, 86))               # wheel
        lay3.ell((792, top + 128, 848, top + 144), (96, 76, 54))
        lay3.rr((740, top + 10, 1020, top + 100), 10, (168, 132, 84))           # cart body
        for k in range(6):
            lay3.ell((760 + k * 40, top - 16, 800 + k * 40, top + 24), (150, 176, 96))
        cv.paste(lay3)


def _street(seed, dusk=False, holes=0, patches=0, tools=False, cart=False, rubble=0, sun=None):
    cv = Canvas(R=2.0, seed=seed)
    _sky(cv, dusk=dusk, sun=sun or (300, 380, 84))
    _clouds(cv, seed + 3, 3)
    _hills(cv, (176, 186, 172), y=1015, h=160, seed=seed + 5)
    _housefront(cv, -60, 470, 1010, col=(206, 176, 138), door=200)
    _housefront(cv, 600, 1140, 1010, col=(198, 170, 134), roof=(150, 104, 72), door=800, win=2)
    _palms(cv, (60, 1030), GROUND - 6, h=620, seed=seed + 7)
    _lane(cv, holes=holes, patches=patches, tools=tools, cart=cart, rubble=rubble, seed=seed + 9)
    rig.grass_clusters(cv, (-40, GROUND + 40, 1120, BAND_Y + 8), n=14, h=(34, 92), seed=seed + 11)
    return cv.img


# ---------------------------------------------------------------- decors
def road_broken():
    return _street(1201, holes=4)


def road_broken_b():
    return _street(1211, holes=4, rubble=7, sun=(760, 360, 80))


def road_one_hole():
    return _street(1221, holes=1, sun=(360, 380, 82))


def road_work():
    return _street(1231, holes=2, patches=1, tools=True)


def road_work_b():
    return _street(1241, holes=1, patches=2, tools=True, rubble=5, sun=(700, 370, 80))


def road_fixed():
    return _street(1251, patches=4)


def road_fixed_b():
    return _street(1261, patches=4, cart=True, sun=(740, 350, 78))


def road_dusk():
    return _street(1271, patches=4, dusk=True)


def home_morning():
    cv = Canvas(R=2.0, seed=1281)
    _sky(cv)
    _clouds(cv, 1283, 2)
    _hills(cv, (178, 188, 176), y=1015, h=170, seed=1285)
    _housefront(cv, -60, 470, 1010, col=(206, 176, 138), door=200)
    _housefront(cv, 600, 1140, 1010, col=(198, 170, 134), roof=(150, 104, 72), door=800, win=2)
    _palms(cv, (60, 1030), GROUND - 6, h=650, seed=1287)
    _stones(cv, GROUND - 40, GROUND + 6, 6, seed=1289)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=16, h=(36, 100), seed=1291)
    return cv.img


DECOR = dict(road_broken=road_broken, road_broken_b=road_broken_b,
             road_one_hole=road_one_hole, road_work=road_work, road_work_b=road_work_b,
             road_fixed=road_fixed, road_fixed_b=road_fixed_b, road_dusk=road_dusk,
             home_morning=home_morning, room=room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="road_broken", cam=A, actors=[]),
    2: dict(decor="road_broken", cam=B, actors=[_actor(SALIM, 780, seed=0.4, arm_l=54, arm_r=58)]),
    3: dict(decor="road_broken_b", cam=C, actors=[_actor(UMM, 700, seed=1.1, arm_l=56, arm_r=60)]),
    4: dict(decor="road_broken_b", cam=D, actors=[_actor(VENDOR, 720, seed=1.6, arm_l=58, arm_r=62)]),
    5: dict(decor="road_broken", cam=E, actors=[_actor(SALIM, 740, seed=2.0, arm_l=60, arm_r=52)]),
    6: dict(decor="road_broken", cam=F, actors=[_actor(OLD, 500, seed=0.8, arm_l=54, arm_r=58),
                                                _actor(SALIM, 800, flip=True, seed=1.4, arm_l=56, arm_r=60)]),
    7: dict(decor="road_one_hole", cam=A, actors=[_actor(SALIM, 720, seed=1.9, arm_l=52, arm_r=56)]),
    8: dict(decor="road_one_hole", cam=B, actors=[_actor(SALIM, 700, seed=1.2, arm_l=64, arm_r=44)]),
    9: dict(decor="road_work", cam=C, actors=[_actor(SALIM, 680, seed=2.2, arm_l=66, arm_r=40)]),
    10: dict(decor="road_work", cam=D, actors=[_actor(RASHID, 560, seed=1.0, arm_l=60, arm_r=54),
                                               _actor(SALIM, 800, flip=True, seed=1.7, arm_l=62, arm_r=46)]),
    11: dict(decor="road_work", cam=E, actors=[_actor(RASHID, 620, seed=1.3, arm_l=58, arm_r=62)]),
    12: dict(decor="road_work_b", cam=F, actors=[_actor(RASHID, 560, seed=1.8, arm_l=64, arm_r=44),
                                                 _actor(SALIM, 800, flip=True, seed=2.3, arm_l=62, arm_r=46)]),
    13: dict(decor="road_work_b", cam=A, actors=[_actor(UMM, 520, seed=1.1, arm_l=58, arm_r=62),
                                                 _actor(SALIM, 780, flip=True, seed=0.9, arm_l=60, arm_r=50)]),
    14: dict(decor="road_work_b", cam=B, actors=[_actor(VENDOR, 540, seed=1.4, arm_l=60, arm_r=54),
                                                 _actor(RASHID, 800, flip=True, seed=1.9, arm_l=62, arm_r=46)]),
    15: dict(decor="road_fixed", cam=C, actors=[_actor(RASHID, 520, seed=0.5, arm_l=62, arm_r=48),
                                                _actor(SALIM, 700, seed=1.2, arm_l=60, arm_r=50),
                                                _actor(VENDOR, 900, flip=True, seed=2.1, arm_l=58, arm_r=54)]),
    16: dict(decor="road_fixed", cam=D, actors=[_actor(OLD, 540, seed=1.7, arm_l=58, arm_r=62)]),
    17: dict(decor="road_fixed", cam=E, actors=[_actor(VENDOR, 600, seed=2.2, arm_l=58, arm_r=62)]),
    18: dict(decor="road_fixed", cam=F, actors=[]),
    19: dict(decor="road_fixed_b", cam=A, actors=[]),
    20: dict(decor="road_fixed_b", cam=B, actors=[]),
    21: dict(decor="road_fixed_b", cam=C, actors=[_actor(UMM, 700, seed=1.5, arm_l=54, arm_r=58)]),
    22: dict(decor="road_fixed", cam=D, actors=[_actor(RASHID, 560, seed=1.0, arm_l=58, arm_r=62)]),
    23: dict(decor="road_fixed", cam=E, actors=[_actor(SALIM, 720, seed=1.6, arm_l=56, arm_r=60)]),
    24: dict(decor="road_dusk", cam=F, actors=[_actor(RASHID, 520, seed=1.3, arm_l=58, arm_r=62),
                                               _actor(SALIM, 700, seed=2.0, arm_l=56, arm_r=60),
                                               _actor(VENDOR, 900, flip=True, seed=0.7, arm_l=58, arm_r=54)]),
    25: dict(decor="road_dusk", cam=A, actors=[_actor(VENDOR, 620, seed=1.9, arm_l=56, arm_r=60)]),
    26: dict(decor="road_dusk", cam=B, actors=[_actor(SALIM, 700, seed=1.1, arm_l=54, arm_r=58)]),
    27: dict(decor="road_dusk", cam=C, actors=[_actor(SALIM, 720, seed=1.8, arm_l=54, arm_r=58)]),
}


def title_card():
    return road_broken()


def moral_card():
    return road_fixed()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep34/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
