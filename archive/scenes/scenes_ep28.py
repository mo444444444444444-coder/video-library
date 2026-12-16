#!/usr/bin/env python3
"""scenes_ep28.py - «خُبزُ الفَجر» - 3 new decors (pre-dawn bakery street / the same
street by day / the bakery interior) plus the approved interior room.

House rules now in force (parent, 2026-12-12):
  * no bird arcs or any stray marks in the sky - the sun is a clean halo disc
  * no tree trunk or palm behind a figure: trees only at the frame edges, tall
  * one ground line, depth layers, camera changes every scene
"""
import math
import random

import rig
from paperart import Canvas, hx

from scenes_ep24 import (GROUND, BAND_Y, WALL_TOP, _actor, _sun, _hills,
                         _wall, _crowd, _stones, _seedling)
from scenes_ep25 import _housefront, _palms, room

SALIM = dict(kind="boy", s=1.34)
RASHID = dict(kind="man", s=1.40, fig=dict(age="elder", robe=hx("#3E4A5E"), vest=hx("#4A3A2A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))


# ---------------------------------------------------------------- props
def _tandoor(cv, x, base, lit=True, glow=(250, 190, 110)):
    """Clay bread oven: brick base, clay dome, dark mouth. lit -> a tight warm glow
    at the mouth only, never a halo around the whole oven."""
    lay = cv.layer((x - 260, base - 400, x + 260, base + 40))
    lay.ell((x - 146, base - 20, x + 146, base + 22), (140, 120, 94))
    lay.rr((x - 122, base - 116, x + 122, base - 4), 12, (146, 106, 76))      # brick base
    for k in range(5):
        bx = x - 92 + k * 46
        lay.rr((bx - 17, base - 112, bx + 17, base - 8), 4,
               (158, 118, 86) if k % 2 else (134, 98, 70))
    lay.ell((x - 122, base - 250, x + 122, base - 84), (172, 120, 84))        # dome
    lay.ell((x - 92, base - 234, x + 92, base - 112), (190, 140, 100))
    lay.ell((x - 44, base - 150, x + 44, base - 96), (48, 34, 26))            # mouth
    if lit:
        for k in range(6):
            rr = 92 - k * 12
            f = (k / 5.0) ** 1.3
            c = tuple(int(glow[i] * (1 - f) + 255 * f) for i in range(3))
            lay.ell((x - rr, base - 132 - rr * 0.8, x + rr, base - 132 + rr * 0.8), c)
        lay.ell((x - 30, base - 142, x + 30, base - 106), (252, 214, 150))
    cv.paste(lay)


def _sack(cv, x, base, w=96, h=126, col=(226, 210, 178)):
    lay = cv.layer((x - w, base - h - 40, x + w, base + 26))
    lay.ell((x - w * 0.85, base - 12, x + w * 0.85, base + 18), (140, 120, 94))
    lay.ell((x - w / 2, base - h, x + w / 2, base), col)
    lay.rr((x - w / 2, base - h * 0.55, x + w / 2, base - 6), 10, col)
    lay.rr((x - w / 2 + 6, base - h + 10, x + w / 2 - 6, base - h + 26), 6,
           tuple(max(0, c - 40) for c in col))
    cv.paste(lay)


def _bread_shelf(cv, x, base, w=230, h=150, col=(150, 112, 78)):
    lay = cv.layer((x - w, base - h - 40, x + w, base + 24))
    lay.ell((x - w * 0.9, base - 10, x + w * 0.9, base + 16), (140, 120, 94))
    lay.rr((x - w / 2, base - h, x + w / 2, base - 8), 8, col)
    for r in range(2):
        yy = base - h + 34 + r * 56
        lay.rr((x - w / 2 + 8, yy, x + w / 2 - 8, yy + 12), 4,
               tuple(max(0, c - 26) for c in col))
        for k in range(4):
            bx = x - w / 2 + 34 + k * 52
            lay.ell((bx - 22, yy - 26, bx + 22, yy + 6), (222, 178, 112))
    cv.paste(lay)


def _lantern(cv, x, y, lit=True):
    lay = cv.layer((x - 200, y - 200, x + 200, y + 220))
    if lit:
        for k in range(9):
            rr = 132 - k * 12
            f = (k / 8.0) ** 1.4
            c = tuple(int((236, 198, 128)[i] * (1 - f) + 255 * f) for i in range(3))
            lay.ell((x - rr, y - rr, x + rr, y + rr), c)
    lay.line([(x, y - 150), (x, y - 52)], 4, (86, 78, 70))
    lay.rr((x - 34, y - 60, x + 34, y + 34), 8, (94, 84, 74))
    lay.rr((x - 24, y - 50, x + 24, y + 22), 6, (250, 214, 140) if lit else (150, 160, 166))
    lay.rr((x - 40, y - 70, x + 40, y - 54), 5, (78, 70, 62))
    cv.paste(lay)


def _stars(cv, n=0):
    return


# ---------------------------------------------------------------- decors
def _street(seed, dawn=True):
    """The lane with the bakery on the right and the tandoor beside the door."""
    cv = Canvas(R=2.0, seed=seed)
    if dawn:
        cv.fill_grad([(0.0, hx("#243356")), (0.26, hx("#3B4A6E")), (0.50, hx("#6E6480")),
                      (0.70, hx("#A8848A")), (0.86, hx("#C99A82")), (1.0, hx("#8E7258"))])
    else:
        cv.fill_grad([(0.0, hx("#BFD3DC")), (0.30, hx("#DEE6D6")), (0.56, hx("#F3E7C8")),
                      (0.78, hx("#F0DAB4")), (1.0, hx("#D9C29C"))])
    if not dawn:
        _sun(cv, 300, 430, 84, (250, 214, 156))
    _hills(cv, (54, 62, 78) if dawn else (176, 190, 184), y=1010, h=180, seed=seed + 3)
    _housefront(cv, -60, 420, 1040, col=(84, 86, 108) if dawn else (208, 178, 140), door=150)
    # bakery front
    lay = cv.layer((520, 700, 1140, GROUND + 40))
    body = (96, 92, 104) if dawn else (196, 166, 130)
    lay.rr((600, 830, 1130, GROUND + 6), 10, body)
    lay.rr((640, 700, 1130, 830), 8, (78, 74, 86) if dawn else (168, 140, 108))
    lay.rr((700, 900, 900, GROUND + 4), 8, (58, 52, 56))               # doorway
    if dawn:
        lay.rr((704, 904, 896, GROUND), 8, (226, 170, 104))            # warm doorway light
    for k in range(6):                                                  # sign board
        lay.rr((930 + k * 26, 872, 950 + k * 26, 940), 4,
               (188, 150, 104) if k % 2 else (150, 116, 78))
    cv.paste(lay)
    _tandoor(cv, 470, GROUND - 4, lit=dawn)
    _bread_shelf(cv, 1010, GROUND - 6, w=200, h=140,
                 col=(120, 90, 66) if dawn else (150, 112, 78))
    _sack(cv, 330, GROUND - 6, w=92, h=120, col=(206, 192, 164) if dawn else (226, 210, 178))
    if dawn:
        _lantern(cv, 250, 900, lit=True)
    _palms(cv, (60, 1040), GROUND - 4, h=680, seed=seed + 7)
    _stones(cv, GROUND - 50, GROUND + 6, 6, seed=seed + 11)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(36, 104), seed=seed + 13,
                       colours=[(58, 66, 58), (48, 56, 50)] if dawn else None)
    return cv.img


def furn_dawn():
    return _street(501, dawn=True)


def furn_day():
    return _street(503, dawn=False)


def furn_interior():
    """Inside the bakery: clay oven on the left, dough table, bread shelves, lantern."""
    cv = Canvas(R=2.0, seed=511)
    cv.fill_grad([(0.0, hx("#3A2E2A")), (0.35, hx("#5C463A")), (0.66, hx("#7A5C46")),
                  (1.0, hx("#8C6A50"))])
    lay = cv.layer((-40, 300, 1140, GROUND + 60))
    lay.rr((-40, 300, 1140, GROUND + 40), 0, (128, 96, 74))            # back wall
    for k in range(9):                                                  # wall courses
        lay.rr((-40, 320 + k * 118, 1140, 336 + k * 118), 0, (140, 106, 82))
    cv.paste(lay)
    _tandoor(cv, 330, GROUND - 6, lit=True)
    # dough table
    lay = cv.layer((520, 900, 1140, GROUND + 40))
    lay.ell((560, GROUND - 12, 1080, GROUND + 22), (96, 70, 54))
    lay.rr((600, GROUND - 230, 1040, GROUND - 196), 8, (162, 120, 84))
    lay.rr((620, GROUND - 200, 648, GROUND - 6), 6, (132, 96, 66))
    lay.rr((992, GROUND - 200, 1020, GROUND - 6), 6, (132, 96, 66))
    for k in range(3):
        lay.ell((680 + k * 110, GROUND - 268, 760 + k * 110, GROUND - 214), (232, 214, 176))
    cv.paste(lay)
    _bread_shelf(cv, 900, GROUND - 350, w=190, h=130, col=(132, 96, 66))
    _sack(cv, 560, GROUND - 8, w=86, h=110)
    _lantern(cv, 780, 640, lit=True)
    lay = cv.layer((-40, GROUND - 40, 1140, BAND_Y + 60))
    lay.rr((-40, GROUND - 16, 1140, BAND_Y + 40), 0, (110, 82, 62))          # packed earth floor
    for k in range(14):
        lay.rr((-40 + k * 88, GROUND - 14, 30 + k * 88, GROUND - 4), 3, (126, 94, 70))
    cv.paste(lay)
    return cv.img




def room_night():
    """The same home interior at night: dark blue window panes, a dim wall, and the
    only warm light coming from the hanging lantern (parent note, 2026-12-12)."""
    cv = Canvas(R=2.0, seed=219)
    FLOOR_Y = 1248
    cv.fill_grad([(0.0, hx("#3B332C")), (0.28, hx("#4A4038")), (0.60, hx("#413830")),
                  (0.648, hx("#3C332B")), (0.66, hx("#33281E")), (1.0, hx("#241B14"))])
    lay = cv.layer((-40, FLOOR_Y - 6, 1140, FLOOR_Y + 60))
    lay.rr((-40, FLOOR_Y - 6, 1140, FLOOR_Y + 24), 0, (72, 52, 34))
    lay.rr((-40, FLOOR_Y + 24, 1140, FLOOR_Y + 31), 0, (84, 60, 40))
    cv.paste(lay)
    lay = cv.layer((-40, FLOOR_Y + 54, 1140, 1920))
    for i, y in enumerate(range(FLOOR_Y + 96, 1920, 92)):
        lay.rr((-40, y, 1140, y + 5), 0, (62, 44, 28) if i % 2 else (52, 36, 22))
    cv.paste(lay)
    # window: night sky panes with a faint cold glow, wooden frame
    lay = cv.layer((120, 470, 620, 1100))
    lay.rr((150, 500, 590, 1080), 8, (64, 44, 30))
    lay.rr((178, 528, 562, 1052), 4, (26, 38, 66))
    lay.rr((196, 546, 544, 1034), 4, (34, 48, 82))
    lay.rr((356, 528, 384, 1052), 0, (64, 44, 30))
    lay.rr((178, 776, 562, 804), 0, (64, 44, 30))
    lay.rr((132, 480, 608, 508), 6, (86, 60, 40))
    lay.rr((132, 1072, 608, 1100), 6, (86, 60, 40))
    cv.paste(lay)
    # hanging lantern: the one warm light in the room
    lay = cv.layer((600, 340, 1040, 940))
    cx, cy = 820, 620
    for k in range(16):
        rr = 210 - k * 11
        f = (k / 15.0) ** 1.6
        c = tuple(int((78, 62, 46)[i] * (1 - f) + (250, 206, 128)[i] * f) for i in range(3))
        lay.ell((cx - rr, cy - rr, cx + rr, cy + rr), c)
    lay.rr((814, 340, 826, 540), 4, (52, 38, 26))
    lay.rr((760, 536, 880, 704), 14, (252, 214, 138))
    lay.rr((744, 522, 896, 546), 6, (72, 52, 34))
    lay.rr((744, 696, 896, 720), 6, (72, 52, 34))
    lay.rr((814, 470, 826, 536), 3, (96, 70, 46))
    cv.paste(lay)
    # dakka and carpet, same geometry as the day room
    lay = cv.layer((690, 1300, 1140, 1640))
    lay.rr((720, 1430, 1120, 1490), 8, (104, 76, 50))
    lay.rr((720, 1420, 1120, 1440), 6, (124, 92, 62))
    for x in (742, 1058):
        lay.rr((x, 1486, x + 34, 1606), 4, (86, 62, 42))
    lay.rr((720, 1484, 1120, 1502), 4, (98, 72, 48))
    cv.paste(lay)
    lay = cv.layer((60, 1480, 1040, 1830))
    lay.poly([(200, 1500), (880, 1500), (1010, 1810), (60, 1810)], (74, 40, 34))
    lay.poly([(238, 1522), (842, 1522), (958, 1786), (110, 1786)], (104, 58, 48))
    for i in range(6):
        x0 = 300 + i * 96
        lay.poly([(x0, 1534), (x0 + 44, 1534), (x0 + 56, 1774), (x0 + 8, 1774)],
                 (128, 84, 66) if i % 2 else (76, 42, 36))
    cv.paste(lay)
    lay = cv.layer((880, 1640, 1140, 1920))
    lay.rr((908, 1688, 1120, 1744), 12, (92, 66, 44))
    lay.rr((908, 1680, 1120, 1696), 8, (108, 78, 52))
    for x in (926, 1074):
        lay.rr((x, 1740, x + 22, 1920), 4, (72, 52, 34))
    cv.paste(lay)
    return cv.img


DECOR = dict(furn_dawn=furn_dawn, furn_day=furn_day, furn_interior=furn_interior,
             room=room, room_night=room_night)

# six camera setups so consecutive scenes never share a framing
A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="furn_dawn", cam=A, actors=[_actor(dict(RASHID, s=1.15), 813, seed=0.4, arm_l=34, arm_r=40)]),
    2: dict(decor="furn_dawn", cam=C, actors=[_actor(dict(RASHID, s=1.15), 700, seed=0.9, arm_l=28, arm_r=34)]),
    3: dict(decor="furn_dawn", cam=E, actors=[_actor(SALIM, 760, flip=True, seed=1.2, arm_l=44, arm_r=50),
                                             _actor(RASHID, 940, flip=True, seed=1.7, mute=True)]),
    4: dict(decor="furn_dawn", cam=B, actors=[_actor(dict(RASHID, s=1.15), 620, seed=1.6, arm_l=38, arm_r=44)]),
    5: dict(decor="room_night", cam=D, actors=[_actor(SALIM, 470, y=1450, seed=1.8, arm_l=22, arm_r=28)]),
    6: dict(decor="room_night", cam=F, actors=[_actor(SALIM, 430, y=1450, seed=0.7, arm_l=18, arm_r=24)]),
    7: dict(decor="furn_day", cam=A, actors=[_actor(SALIM, 780, flip=True, seed=1.1, arm_l=30, arm_r=36)]),
    8: dict(decor="furn_day", cam=C, actors=[_actor(SALIM, 760, flip=True, seed=0.6, arm_l=26, arm_r=32),
                                            _actor(RASHID, 940, flip=True, seed=2.0, mute=True)]),
    9: dict(decor="furn_day", cam=E, actors=[_actor(RASHID, 700, seed=0.8, arm_l=34, arm_r=40)]),
    10: dict(decor="room_night", cam=B, actors=[_actor(SALIM, 470, y=1450, seed=1.5, arm_l=24, arm_r=30)]),
    11: dict(decor="room_night", cam=D, actors=[_actor(SALIM, 430, y=1450, seed=2.1, arm_l=40, arm_r=46),
                                         _actor(UMM, 720, y=1600, flip=True, seed=1.3, mute=True)]),
    12: dict(decor="room_night", cam=A, actors=[_actor(SALIM, 520, y=1450, seed=1.0, arm_l=26, arm_r=32)]),
    13: dict(decor="furn_dawn", cam=C, actors=[_actor(SALIM, 640, seed=1.7, arm_l=36, arm_r=42)]),
    14: dict(decor="furn_dawn", cam=F, actors=[_actor(SALIM, 700, flip=True, seed=0.5, arm_l=48, arm_r=54),
                                              _actor(RASHID, 900, flip=True, seed=1.4, mute=True)]),
    15: dict(decor="furn_interior", cam=B, actors=[_actor(RASHID, 560, seed=0.9, arm_l=40, arm_r=46)]),
    16: dict(decor="furn_interior", cam=E, actors=[_actor(SALIM, 620, seed=2.2, arm_l=52, arm_r=58)]),
    17: dict(decor="furn_interior", cam=A, actors=[_actor(RASHID, 700, flip=True, seed=1.2, arm_l=34, arm_r=40)]),
    18: dict(decor="furn_interior", cam=C, actors=[_actor(SALIM, 640, seed=0.7, arm_l=46, arm_r=52)]),
    19: dict(decor="furn_interior", cam=F, actors=[_actor(SALIM, 700, seed=1.9, arm_l=42, arm_r=48)]),
    20: dict(decor="furn_dawn", cam=D, actors=[_actor(SALIM, 700, flip=True, seed=1.1, arm_l=38, arm_r=44)],
             crowd=(300, 360)),
    21: dict(decor="furn_dawn", cam=A, actors=[_actor(SALIM, 760, flip=True, seed=0.6, arm_l=50, arm_r=56)]),
    22: dict(decor="furn_dawn", cam=E, actors=[_actor(SALIM, 700, flip=True, seed=1.5, arm_l=34, arm_r=40),
                                              _actor(UMM, 500, seed=2.3, mute=True)]),
    23: dict(decor="furn_day", cam=C, actors=[_actor(dict(RASHID, s=1.15), 760, flip=True, seed=1.8, arm_l=44, arm_r=50)]),
    24: dict(decor="furn_day", cam=B, actors=[_actor(SALIM, 700, seed=0.9, arm_l=38, arm_r=44)]),
    25: dict(decor="furn_day", cam=F, actors=[_actor(SALIM, 640, seed=1.3, arm_l=42, arm_r=48)]),
    26: dict(decor="furn_day", cam=A, actors=[_actor(SALIM, 720, flip=True, seed=2.0, arm_l=46, arm_r=52),
                                             _actor(UMM, 900, flip=True, seed=1.0, mute=True)]),
    27: dict(decor="furn_day", cam=D, actors=[_actor(SALIM, 700, seed=1.6, arm_l=40, arm_r=46),
                                             _actor(RASHID, 900, flip=True, seed=0.8, mute=True)]),
}


# ---------------------------------------------------------------- cards
def title_card():
    cv = Canvas(R=2.0, seed=521)
    cv.fill_grad([(0.0, hx("#243356")), (0.26, hx("#3B4A6E")), (0.50, hx("#6E6480")),
                  (0.70, hx("#A8848A")), (0.86, hx("#C99A82")), (1.0, hx("#8E7258"))])
    _hills(cv, (54, 62, 78), y=990, h=180, seed=523)
    _housefront(cv, -60, 420, 1040, col=(84, 86, 108), door=150)
    lay = cv.layer((520, 700, 1140, GROUND + 40))
    lay.rr((600, 830, 1130, GROUND + 6), 10, (96, 92, 104))
    lay.rr((640, 700, 1130, 830), 8, (78, 74, 86))
    lay.rr((700, 900, 900, GROUND + 4), 8, (226, 170, 104))
    cv.paste(lay)
    _tandoor(cv, 470, GROUND - 4, lit=True)
    _lantern(cv, 250, 900, lit=True)
    _sack(cv, 330, GROUND - 6, w=92, h=120, col=(206, 192, 164))
    _palms(cv, (60, 1040), GROUND - 4, h=680, seed=525)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(34, 96), seed=527,
                       colours=[(58, 66, 58), (48, 56, 50)])
    return cv.img


def moral_card():
    cv = Canvas(R=2.0, seed=531)
    cv.fill_grad([(0.0, hx("#BFD3DC")), (0.30, hx("#DEE6D6")), (0.56, hx("#F3E7C8")),
                  (0.78, hx("#F0DAB4")), (1.0, hx("#D9C29C"))])
    _sun(cv, 300, 430, 84, (250, 214, 156))
    _hills(cv, (176, 190, 184), y=1000, h=170, seed=533)
    _housefront(cv, -60, 420, 1040, col=(208, 178, 140), door=150)
    _tandoor(cv, 470, GROUND - 4, lit=False)
    _bread_shelf(cv, 1010, GROUND - 6, w=200, h=140, col=(150, 112, 78))
    _palms(cv, (60, 1040), GROUND - 4, h=680, seed=535)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(30, 84), seed=537)
    return cv.img


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep28/images")
    out.mkdir(parents=True, exist_ok=True)
    if "--cards" in sys.argv:
        title_card().convert("RGB").save(out / "title.png")
        moral_card().convert("RGB").save(out / "moral.png")
        print("cards written to", out)
