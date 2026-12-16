#!/usr/bin/env python3
"""scenes_ep33.py - «بَيتُ النَّملِ المُهدَّم» - a daylight episode.

Look: warm morning sky, a mud-brick wall with the ant house at its foot, ants in
trails carrying grains. Nobody is ever hurt: in the ruined scenes the ants are
already running outward, away from the boy, and no ant sits under a foot.
"""
import math
import random

import rig
from paperart import Canvas, hx

from scenes_ep24 import (GROUND, BAND_Y, WALL_TOP, _actor, _sun, _birds, _hills,
                         _wall, _crowd, _stones, _seedling)
from scenes_ep25 import _housefront, _palms, room
from scenes_ep27 import yard_a, yard_b, yard_c, yard_dusk as _yard_dusk

SALIM = dict(kind="boy", s=1.34)
BOY2 = dict(kind="boy", s=1.26, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
RASHID = dict(kind="granny", s=1.40, fig=dict(dress=hx("#C9C0AE")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))

ANT = (74, 52, 38)
ANT_DARK = (56, 38, 28)
DIRT = (176, 138, 96)
DIRT_LIGHT = (198, 162, 116)
DIRT_DARK = (146, 110, 74)
GRAIN = (226, 190, 120)


# ---------------------------------------------------------------- helpers
def _base(fn, seed=0):
    """Start from an approved decor image and keep drawing on a real Canvas."""
    cv = Canvas(R=2.0, seed=seed)
    cv.img = fn().convert("RGB")
    return cv


def _clouds(cv, seed=711, n=3, y=(150, 300)):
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


def _ant(lay, x, y, s=1.0, ang=0.0, grain=False):
    """One ant: three body segments and three legs a side. s=1 is a full-frame ant."""
    ca, sa = math.cos(ang), math.sin(ang)

    def put(dx, dy, rx, ry, col):
        cx, cy = x + dx * s, y + dy * s
        lay.ell((cx - rx * s, cy - ry * s, cx + rx * s, cy + ry * s), col)

    for dx in (-2.6, -4.2, -5.6):
        for side in (-1, 1):
            lx, ly = dx * ca - side * 0.6 * sa, dx * sa + side * 0.6 * ca
            lay.capsule((x + lx * s, y + ly * s),
                        (x + (dx - 1.1) * ca - side * 2.6 * sa,
                         y + (dx - 1.1) * sa + side * 2.6 * ca), 0.34 * s, ANT_DARK)
    put(-4.6, 0, 2.1, 1.7, ANT_DARK)      # abdomen
    put(-2.2, 0, 1.3, 1.1, ANT)           # thorax
    put(0, 0, 1.5, 1.3, ANT)              # head
    for side in (-1, 1):                  # antennae
        lay.capsule((x + 1.2 * s, y + side * 0.4 * s),
                    (x + 2.9 * s * ca, y + side * 1.9 * s), 0.24 * s, ANT_DARK)
    if grain:
        put(-4.9, -2.6, 1.25, 0.95, GRAIN)


def _trail(cv, xs, y, n=6, s=1.0, seed=721, grain=True):
    rnd = random.Random(seed)
    lay = cv.layer((min(xs) - 60, y - 60, max(xs) + 60, y + 60))
    for i in range(n):
        t = (i + 0.5) / n
        x = xs[0] + (xs[1] - xs[0]) * t + rnd.uniform(-8, 8)
        yy = y + rnd.uniform(-4, 4)
        ang = math.pi if (i % 2) else 0.0
        _ant(lay, x, yy, s=s, ang=ang, grain=(grain and i % 2 == 0))
    cv.paste(lay)


def _fleeing(cv, cx, cy, n=9, s=1.0, seed=731):
    """Ants already running outward in every direction - none under a foot."""
    rnd = random.Random(seed)
    lay = cv.layer((cx - 300, cy - 200, cx + 300, cy + 200))
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        d = rnd.uniform(70, 250)
        x, y = cx + math.cos(a) * d, cy + math.sin(a) * d * 0.45
        _ant(lay, x, y, s=s, ang=a, grain=False)
    cv.paste(lay)


def _mound(cv, x, y, w=150, h=96, hole=True, col=DIRT):
    """A smooth cone of earth: many thin slices so the silhouette has no scallops,
    a lit left face, grains on the slope and one arched entrance at the foot."""
    lay = cv.layer((x - w * 1.3, y - h - 40, x + w * 1.3, y + 50))
    lay.ell((x - w * 1.02, y - 4, x + w * 1.02, y + 30), (150, 116, 80))
    n = 90
    for i in range(n):
        t = i / (n - 1.0)
        half = w * (1.0 - t) ** 0.72
        cy = y - h * t
        th = max(1.6, h * 0.030)
        lay.ell((x - half, cy - th, x + half, cy + th), col)
    for i in range(n):                                  # lit left face, hugging the edge
        t = i / (n - 1.0)
        half = w * (1.0 - t) ** 0.72
        cy = y - h * t
        th = max(1.4, h * 0.022)
        lay.ell((x - half * 0.97, cy - th, x - half * 0.42, cy + th), DIRT_LIGHT)
    rnd = random.Random(900)
    for k in range(30):
        gx = x + rnd.uniform(-w * 0.88, w * 0.88)
        gy = y - rnd.uniform(0, h * 0.80) * (1.0 - abs(gx - x) / (w * 1.02)) ** 0.5
        r = rnd.uniform(2.0, 4.4)
        lay.ell((gx - r, gy - r * 0.8, gx + r, gy + r * 0.8),
                DIRT_DARK if k % 3 else DIRT_LIGHT)
    if hole:
        hw, hh = w * 0.115, h * 0.22
        lay.ell((x - hw, y - hh - hh * 0.55, x + hw, y - hh * 0.55), (58, 40, 30))
        lay.rr((x - hw, y - hh, x + hw, y + 4), hw * 0.5, (58, 40, 30))
        lay.ell((x - hw * 0.74, y - hh * 0.92, x + hw * 0.74, y - hh * 0.50), (34, 24, 18))
        lay.rr((x - hw * 0.74, y - hh * 0.72, x + hw * 0.74, y + 2), hw * 0.4, (34, 24, 18))
    cv.paste(lay)


def _ruin(cv, x, y, w=150):
    """The same spot after the kick: a flat patch of scattered earth, no mound."""
    lay = cv.layer((x - w * 1.3, y - 70, x + w * 1.3, y + 50))
    lay.ell((x - w * 1.05, y - 10, x + w * 1.05, y + 30), (154, 120, 84))
    rnd = random.Random(940)
    for k in range(46):
        gx = x + rnd.uniform(-w * 1.25, w * 1.25)
        gy = y - rnd.uniform(0, 34)
        r = rnd.uniform(2.2, 5.2)
        lay.ell((gx - r, gy - r * 0.8, gx + r, gy + r * 0.8),
                DIRT_DARK if k % 3 else DIRT_LIGHT)
    cv.paste(lay)


def _leaf_roof(cv, x, y, w=110):
    lay = cv.layer((x - w, y - 90, x + w, y + 40))
    lay.capsule((x - w * 0.30, y - 6), (x - w * 0.10, y - 74), 3.2, (96, 78, 44))
    lay.capsule((x + w * 0.30, y - 6), (x + w * 0.10, y - 74), 3.2, (96, 78, 44))
    lay.ell((x - w, y - 96, x + w, y - 44), (120, 154, 84))
    lay.ell((x - w * 0.72, y - 90, x + w * 0.72, y - 56), (146, 176, 100))
    cv.paste(lay)


def _stones_ring(cv, x, y, n=7, w=120):
    rnd = random.Random(951)
    lay = cv.layer((x - w - 40, y - 40, x + w + 40, y + 40))
    for i in range(n):
        a = math.pi * (i + 0.5) / n
        sx = x + math.cos(a) * w
        sy = y + math.sin(a) * 26
        r = rnd.uniform(9, 14)
        lay.ell((sx - r, sy - r * 0.7, sx + r, sy + r * 0.7), (150, 146, 138))
        lay.ell((sx - r * 0.6, sy - r * 0.6, sx + r * 0.6, sy - r * 0.1), (176, 172, 164))
    cv.paste(lay)


def _rain(cv, seed=961, n=120):
    rnd = random.Random(seed)
    lay = cv.layer((-40, -40, 1120, BAND_Y + 40))
    for i in range(n):
        x = rnd.uniform(-20, 1100)
        y = rnd.uniform(0, BAND_Y)
        h = rnd.uniform(26, 54)
        lay.capsule((x, y), (x - 7, y + h), 1.5, (206, 220, 232))
    cv.paste(lay)


# ---------------------------------------------------------------- decors
def yard_day():
    """The courtyard: housefront, palms, and the wall with the ant house at its foot."""
    cv = _base(lambda: yard_a(), seed=801)
    _clouds(cv, 803, 3)
    _mound(cv, 250, GROUND - 8, w=142, h=92)
    _trail(cv, (140, 380), GROUND + 26, n=7, s=1.5, seed=805)
    return cv.img


def yard_ruined():
    """Same courtyard after the kick: flat earth, ants already running outward."""
    cv = _base(lambda: yard_a(), seed=811)
    _clouds(cv, 813, 3)
    _ruin(cv, 250, GROUND - 8, w=140)
    _fleeing(cv, 250, GROUND - 6, n=12, s=2.3, seed=815)
    _fleeing(cv, 250, GROUND + 44, n=5, s=3.0, seed=817)
    return cv.img


def ant_close():
    """Close on the ant house: the mound fills the middle of the frame."""
    cv = _base(lambda: yard_b(), seed=821)
    _clouds(cv, 823, 2, y=(120, 240))
    _mound(cv, 540, 1310, w=430, h=300)
    _trail(cv, (250, 840), 1392, n=9, s=3.0, seed=825)
    return cv.img


def ant_close_ruined():
    cv = _base(lambda: yard_b(), seed=831)
    _clouds(cv, 833, 2, y=(120, 240))
    _ruin(cv, 540, 1310, w=420)
    _fleeing(cv, 540, 1306, n=10, s=3.2, seed=835)
    return cv.img


def ant_new():
    """The rebuilt house: firmer mound, a leaf roof, a clean entrance."""
    cv = _base(lambda: yard_a(), seed=841)
    _clouds(cv, 843, 3)
    _mound(cv, 250, GROUND - 8, w=150, h=104, col=(188, 148, 104))
    _leaf_roof(cv, 250, GROUND - 96, w=96)
    _trail(cv, (140, 380), GROUND + 26, n=7, s=1.5, seed=845)
    return cv.img


def yard_dusk():
    cv = _base(lambda: _yard_dusk(), seed=851)
    _mound(cv, 250, GROUND - 8, w=150, h=104, col=(178, 140, 100))
    _leaf_roof(cv, 250, GROUND - 96, w=96)
    _trail(cv, (140, 380), GROUND + 26, n=8, s=1.5, seed=853)
    return cv.img


def yard_rain():
    cv = _base(lambda: _yard_dusk(), seed=861)
    cv.fill_grad([(0.0, hx("#4A5468")), (0.4, hx("#6E7580")), (0.72, hx("#8E8A84")),
                  (1.0, hx("#6A6660"))])
    _mound(cv, 250, GROUND - 8, w=150, h=104, col=(150, 118, 84))
    _leaf_roof(cv, 250, GROUND - 96, w=96)
    _rain(cv, 863, 150)
    return cv.img


def home_morning():
    cv = Canvas(R=2.0, seed=601)
    cv.fill_grad([(0.0, hx("#A9C0D2")), (0.32, hx("#DDE2D2")), (0.6, hx("#F4E7C8")),
                  (0.82, hx("#EFD6AE")), (1.0, hx("#D6BC96"))])
    _sun(cv, 300, 420, 88, (252, 230, 180))
    _clouds(cv, 605, 2)
    _hills(cv, (178, 188, 176), y=1015, h=170, seed=607)
    _housefront(cv, -60, 420, 1040, col=(206, 176, 138), door=160)
    _palms(cv, (60, 1030), GROUND - 6, h=650, seed=609)
    _stones(cv, GROUND - 40, GROUND + 6, 6, seed=611)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=16, h=(36, 100), seed=613)
    return cv.img


DECOR = dict(yard_day=yard_day, yard_ruined=yard_ruined, ant_close=ant_close,
             ant_close_ruined=ant_close_ruined, ant_new=ant_new, yard_dusk=yard_dusk,
             yard_rain=yard_rain, home_morning=home_morning, room=room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="yard_day", cam=A, actors=[_actor(SALIM, 760, seed=0.4, arm_l=54, arm_r=58)]),
    2: dict(decor="ant_close", cam=C, actors=[]),
    3: dict(decor="ant_close", cam=B, actors=[]),
    4: dict(decor="yard_day", cam=D, actors=[_actor(SALIM, 700, seed=1.1, arm_l=64, arm_r=40)]),
    5: dict(decor="yard_ruined", cam=E, actors=[]),
    6: dict(decor="home_morning", cam=F, actors=[_actor(RASHID, 520, seed=1.6, arm_l=56, arm_r=60)]),
    7: dict(decor="home_morning", cam=A, actors=[_actor(SALIM, 700, flip=True, seed=2.0, arm_l=58, arm_r=62)]),
    8: dict(decor="home_morning", cam=B, actors=[_actor(RASHID, 540, seed=0.8, arm_l=60, arm_r=56)]),
    9: dict(decor="room", cam=C, actors=[_actor(RASHID, 620, seed=1.4, arm_l=58, arm_r=62)]),
    10: dict(decor="room", cam=D, actors=[_actor(SALIM, 700, flip=True, seed=1.9, arm_l=56, arm_r=60)]),
    11: dict(decor="room", cam=E, actors=[_actor(SALIM, 720, flip=True, seed=2.2, arm_l=52, arm_r=56)]),
    12: dict(decor="yard_ruined", cam=F, actors=[_actor(SALIM, 740, seed=1.0, arm_l=54, arm_r=58)]),
    13: dict(decor="yard_ruined", cam=A, actors=[_actor(SALIM, 660, seed=1.7, arm_l=62, arm_r=40)]),
    14: dict(decor="ant_new", cam=B, actors=[_actor(SALIM, 660, seed=0.6, arm_l=62, arm_r=44)]),
    15: dict(decor="ant_new", cam=C, actors=[_actor(SALIM, 680, seed=1.5, arm_l=60, arm_r=46)]),
    16: dict(decor="ant_new", cam=D, actors=[_actor(SALIM, 700, seed=2.1, arm_l=58, arm_r=52)]),
    17: dict(decor="ant_new", cam=E, actors=[_actor(SALIM, 760, seed=1.3, arm_l=54, arm_r=58)]),
    18: dict(decor="yard_dusk", cam=F, actors=[]),
    19: dict(decor="yard_dusk", cam=A, actors=[]),
    20: dict(decor="yard_dusk", cam=B, actors=[_actor(RASHID, 520, seed=1.8, arm_l=56, arm_r=60)]),
    21: dict(decor="yard_dusk", cam=C, actors=[_actor(RASHID, 540, seed=2.3, arm_l=58, arm_r=62)]),
    22: dict(decor="yard_dusk", cam=D, actors=[_actor(SALIM, 700, flip=True, seed=1.1, arm_l=56, arm_r=60)]),
    23: dict(decor="yard_rain", cam=E, actors=[]),
    24: dict(decor="ant_new", cam=F, actors=[_actor(SALIM, 720, seed=1.6, arm_l=56, arm_r=60)]),
    25: dict(decor="ant_new", cam=A, actors=[_actor(SALIM, 660, seed=2.0, arm_l=60, arm_r=44)]),
    26: dict(decor="home_morning", cam=B, actors=[_actor(RASHID, 540, seed=0.7, arm_l=56, arm_r=60)]),
    27: dict(decor="yard_day", cam=D, actors=[_actor(SALIM, 700, seed=1.4, arm_l=54, arm_r=58)]),
}


# ---------------------------------------------------------------- cards
def title_card():
    return yard_day()


def moral_card():
    return ant_new()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep33/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        fn = DECOR[name]
        fn().save(out / (name + ".png"))
        print("drew", name)
