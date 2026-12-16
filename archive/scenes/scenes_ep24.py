#!/usr/bin/env python3
"""scenes_ep24.py - «وَعْدُ سَليم» - 3 decor sets, one ground line, no bridge.

Ground discipline (learned from ep23): every decor has ONE ground line GROUND;
props, houses and the actor feet all sit on it, and anything that should pass in
front of the figure (a low wall, a rail) is drawn at or below the feet, never
across the chest.
"""
import math
import random

import rig
from paperart import Canvas, hx

GROUND = 1380          # feet line for every actor and prop base
BAND_Y = 1600          # caption band top
WALL_TOP = 1180        # wall band top; buildings sit between WALL_TOP and GROUND

SALIM = dict(kind="boy", s=1.34)
HODA = dict(kind="boy", s=1.28, fig=dict(dress=hx("#E8D6E4"), hair=(58, 40, 34)))
UNCL = dict(kind="granny", s=1.38, fig=dict(dress=hx("#D8D2C0")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#CFD8C6")))


def _actor(base, x, y=GROUND, flip=False, mute=False, arm_l=20, arm_r=26, seed=0.0, amp=12):
    a = dict(base)
    a.update(dict(x=x, y=y, flip=flip, mute=mute, arm_l=arm_l, arm_r=arm_r,
                  seed=seed, arm_amp=amp, arm_hz=0.5))
    return a


def _sun(cv, x, y, r, col):
    """Sun with a soft halo: three pale rings, then the disc (no flat disc allowed)."""
    lay = cv.layer((x - r * 2.1, y - r * 2.1, x + r * 2.1, y + r * 2.1))
    for k in range(9):
        rr = 2.05 - 0.11 * k          # outer ring first, palest
        f = 0.44 - 0.048 * k          # fades to ~0 at the disc, so no hard edge
        c = tuple(int(col[i] * (1 - f) + 253 * f) for i in range(3))
        lay.ell((x - r * rr, y - r * rr, x + r * rr, y + r * rr), c)
    lay.ell((x - r, y - r, x + r, y + r), col)
    cv.paste(lay)


def _birds(cv, box, n=4, seed=3):
    rnd = random.Random(seed)
    lay = cv.layer(box)
    for i in range(n):
        bx = box[0] + rnd.uniform(0, box[2] - box[0] - 60)
        by = box[1] + rnd.uniform(20, box[3] - box[1] - 20)
        s = rnd.uniform(0.6, 1.0)
        lay.capsule((bx, by), (bx + 16 * s, by - 9 * s), 3.0, (86, 62, 52))
        lay.capsule((bx + 16 * s, by - 9 * s), (bx + 32 * s, by), 3.0, (86, 62, 52))
    cv.paste(lay)


def _hills(cv, col, y=1180, h=230, seed=2):
    rnd = random.Random(seed)
    pts = [(-60, y + h)]
    x = -60
    while x < 1140:
        x += rnd.uniform(150, 260)
        pts.append((x, y + rnd.uniform(0, h * 0.55)))
    pts += [(1140, y + h)]
    lay = cv.layer((-60, y - 40, 1140, y + h + 20))
    lay.poly(pts, col)
    cv.paste(lay)


def _wall(cv, y0, y1, col, cap=None, x0=-60, x1=1140):
    lay = cv.layer((x0, y0, x1, y1))
    lay.rr((x0, y0, x1, y1), 0, col)
    if cap:
        lay.rr((x0, y0 - 16, x1, y0 + 10), 4, cap)
    cv.paste(lay)


def _crowd(cv, y, xs, cols=None, s=1.0):
    """Small background villagers on the wall line, for depth (plate, not rig)."""
    cols = cols or [(150, 120, 96), (120, 128, 140), (140, 116, 118), (124, 136, 116)]
    lay = cv.layer((0, y - 210 * s, 1080, y + 12))
    for i, x in enumerate(xs):
        col = cols[i % len(cols)]
        lay.ell((x - 22 * s, y - 200 * s, x + 22 * s, y - 152 * s), (196, 148, 108))
        lay.poly([(x - 30 * s, y - 156 * s), (x + 30 * s, y - 156 * s),
                  (x + 40 * s, y + 4 * s), (x - 40 * s, y + 4 * s)], col)
        lay.ell((x - 24 * s, y - 206 * s, x + 24 * s, y - 168 * s), (96, 74, 60))
    cv.paste(lay)


def _stones(cv, y0, y1, n, seed=1):
    rnd = random.Random(seed)
    lay = cv.layer((-20, y0 - 20, 1100, y1 + 20))
    for i in range(n):
        x = rnd.uniform(0, 1080)
        y = rnd.uniform(y0, y1)
        r = rnd.uniform(6, 16)
        lay.ell((x - r, y - r * 0.62, x + r, y + r * 0.62), (176, 146, 106))
        lay.ell((x - r * 0.6, y - r * 0.4, x + r * 0.5, y + r * 0.3), (192, 164, 122))
    cv.paste(lay)


def _seedling(cv, x, base, h=150, wilt=0.0, seed=1):
    """A young plant; wilt 0 = upright, 1 = bent over."""
    lean = wilt * 46
    lay = cv.layer((x - 90, base - h - 30, x + 90, base + 10))
    lay.capsule((x, base), (x + lean * 0.5, base - h * 0.6), 5, (86, 122, 66))
    lay.capsule((x + lean * 0.5, base - h * 0.6), (x + lean, base - h), 4, (98, 138, 74))
    for sgn in (-1, 1):
        ly = base - h * 0.55
        lay.ell((x + lean * 0.4 + sgn * 26 - 26, ly - 18, x + lean * 0.4 + sgn * 26 + 26, ly + 18),
                (108, 148, 82) if wilt < 0.5 else (150, 152, 88))
    cv.paste(lay)


# ---------------------------------------------------------------- decor 1
def courtyard():
    """Morning: the uncle's yard, seedlings in a row, a well on the right."""
    cv = Canvas(R=2.0, seed=71)
    cv.fill_grad([(0.0, hx("#BFD8DE")), (0.3, hx("#DAE7DA")), (0.55, hx("#F1EFD4")),
                  (0.75, hx("#F7E7C2")), (1.0, hx("#E7D2AA"))])
    _sun(cv, 790, 400, 92, (250, 210, 146))
    _birds(cv, (110, 320, 620, 470), n=4, seed=4)
    _hills(cv, (178, 194, 178), y=980, h=200, seed=5)
    _wall(cv, WALL_TOP, GROUND + 10, (226, 206, 168), cap=(198, 172, 128))
    # house behind the wall (left), base on the same ground line
    lay = cv.layer((60, 760, 470, GROUND + 10))
    lay.rr((90, 900, 440, GROUND + 6), 8, (230, 208, 172))
    lay.poly([(74, 906), (456, 906), (270, 800)], (172, 116, 78))
    lay.rr((300, 796, 336, 860), 4, (150, 96, 62))
    lay.rr((284, 784, 352, 800), 4, (176, 120, 78))
    lay.rr((190, 1010, 300, GROUND + 4), 6, (148, 98, 62))
    for x in (110, 350):
        lay.rr((x, 960, x + 56, 1006), 5, (250, 226, 168))
    cv.paste(lay)
    # well (right), base on the ground line
    lay = cv.layer((800, 1020, 1060, GROUND + 10))
    lay.rr((830, 1240, 1030, GROUND + 4), 10, (196, 190, 172))
    lay.rr((846, 1264, 1014, GROUND), 6, (170, 164, 148))
    lay.capsule((856, 1244), (856, 1096), 9, (140, 100, 66))
    lay.capsule((1004, 1244), (1004, 1096), 9, (140, 100, 66))
    lay.capsule((850, 1104), (1010, 1104), 8, (128, 92, 60))
    lay.capsule((930, 1108), (930, 1200), 3, (168, 150, 116))
    lay.rr((900, 1196, 962, 1240), 6, (150, 110, 70))
    cv.paste(lay)
    # seedlings in a row along the ground line
    _crowd(cv, GROUND - 8, (560, 660, 760), s=0.72)
    for i, x in enumerate((150, 270, 390, 500, 620, 740, 860)):
        _seedling(cv, x, GROUND - 6, h=210 + (i % 3) * 22, wilt=0.0, seed=i)
    rig.grass_clusters(cv, (-40, GROUND - 30, 1120, BAND_Y + 8), n=28, h=(90, 180), seed=19)
    _stones(cv, GROUND + 10, BAND_Y - 20, 18, seed=3)
    return cv.img


# ---------------------------------------------------------------- decor 2
def festival():
    """Midday: the village street with drums, banners and a crowd wall."""
    cv = Canvas(R=2.0, seed=83)
    cv.fill_grad([(0.0, hx("#C9D7E6")), (0.28, hx("#E3E2D2")), (0.5, hx("#F7EBCB")),
                  (0.72, hx("#F8E2B8")), (1.0, hx("#E9D2A6"))])
    _sun(cv, 790, 400, 84, (252, 220, 158))
    _birds(cv, (620, 300, 1060, 450), n=3, seed=9)
    _hills(cv, (176, 190, 174), y=990, h=190, seed=7)
    # street wall with banners
    _wall(cv, WALL_TOP, GROUND + 10, (216, 194, 158), cap=(186, 158, 118))
    lay = cv.layer((0, 860, 1080, 1200))
    for i, x in enumerate((90, 300, 510, 720, 930)):
        col = [(198, 92, 74), (214, 150, 70), (110, 140, 96), (168, 96, 120), (92, 132, 158)][i]
        lay.poly([(x, 900), (x + 120, 900), (x + 120, 1130), (x + 60, 1098), (x, 1130)], col)
        lay.capsule((x + 58, 856), (x + 58, 902), 5, (120, 90, 60))
    cv.paste(lay)
    # drum stand (left, base on ground line) and a low cart (right)
    lay = cv.layer((90, 1120, 360, GROUND + 10))
    lay.rr((120, 1240, 320, GROUND + 4), 8, (150, 108, 68))
    lay.ell((150, 1150, 290, 1250), (196, 150, 96))
    lay.ell((162, 1162, 278, 1238), (226, 186, 128))
    cv.paste(lay)
    lay = cv.layer((700, 1220, 1060, GROUND + 10))
    lay.rr((720, 1290, 1040, GROUND + 2), 8, (166, 118, 74))
    lay.ell((760, 1330, 820, GROUND + 2), (120, 84, 52))
    lay.ell((940, 1330, 1000, GROUND + 2), (120, 84, 52))
    cv.paste(lay)
    _crowd(cv, GROUND - 8, (150, 240, 830, 920, 1000), s=0.76,
           cols=[(190, 120, 100), (120, 132, 150), (150, 140, 110), (176, 110, 130), (110, 140, 120)])
    rig.grass_clusters(cv, (-40, GROUND - 30, 1120, BAND_Y + 8), n=24, h=(84, 170), seed=23)
    _stones(cv, GROUND + 10, BAND_Y - 20, 16, seed=7)
    return cv.img


# ---------------------------------------------------------------- decor 3
def dusk_yard():
    """Dusk: the same yard, wilted seedlings, long shadows."""
    cv = Canvas(R=2.0, seed=97)
    cv.fill_grad([(0.0, hx("#A9B0C4")), (0.26, hx("#C9BFC0")), (0.5, hx("#E8CDAC")),
                  (0.72, hx("#F0CFA2")), (1.0, hx("#D8BC92"))])
    _sun(cv, 790, 430, 78, (238, 176, 128))
    _hills(cv, (162, 166, 158), y=990, h=190, seed=11)
    _wall(cv, WALL_TOP, GROUND + 10, (206, 182, 148), cap=(180, 152, 116))
    lay = cv.layer((60, 760, 470, GROUND + 10))
    lay.rr((90, 900, 440, GROUND + 6), 8, (212, 188, 154))
    lay.poly([(74, 906), (456, 906), (270, 800)], (150, 102, 70))
    lay.rr((300, 796, 336, 860), 4, (132, 86, 56))
    lay.rr((284, 784, 352, 800), 4, (156, 106, 70))
    lay.rr((190, 1010, 300, GROUND + 4), 6, (128, 84, 54))
    for x in (110, 350):
        lay.rr((x, 960, x + 56, 1006), 5, (240, 206, 148))
    cv.paste(lay)
    lay = cv.layer((800, 1020, 1060, GROUND + 10))
    lay.rr((830, 1240, 1030, GROUND + 4), 10, (176, 170, 152))
    lay.rr((846, 1264, 1014, GROUND), 6, (152, 146, 130))
    lay.capsule((856, 1244), (856, 1096), 9, (124, 88, 58))
    lay.capsule((1004, 1244), (1004, 1096), 9, (124, 88, 58))
    lay.capsule((850, 1104), (1010, 1104), 8, (112, 80, 52))
    cv.paste(lay)
    _crowd(cv, GROUND - 8, (600, 700), s=0.70, cols=[(140, 112, 96), (118, 120, 132)])
    for i, x in enumerate((150, 270, 390, 500, 620, 740, 860)):
        _seedling(cv, x, GROUND - 6, h=190 + (i % 3) * 18, wilt=0.7, seed=i)
    rig.grass_clusters(cv, (-40, GROUND - 30, 1120, BAND_Y + 8), n=26, h=(86, 176), seed=29,
                       colours=[(96, 88, 64), (110, 98, 72), (86, 90, 64)])
    _stones(cv, GROUND + 10, BAND_Y - 20, 18, seed=11)
    return cv.img


DECOR = dict(courtyard=courtyard, festival=festival, dusk_yard=dusk_yard)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.06, 1.22), pan=(-0.05, 0.02), y=0.10)
C = dict(z=(1.12, 1.0), pan=(0.03, 0.0), y=0.10)
D = dict(z=(1.0, 1.10), pan=(0.08, -0.04), y=0.12)

SCENES = {
    1: dict(decor="courtyard", cam=C, actors=[_actor(UNCL, 430, seed=0.4, arm_l=44, arm_r=52)]),
    2: dict(decor="courtyard", cam=A, actors=[_actor(UNCL, 380, seed=0.8, arm_l=36, arm_r=44),
                                              _actor(SALIM, 640, flip=True, seed=1.3, mute=True)]),
    3: dict(decor="courtyard", cam=B, actors=[_actor(SALIM, 470, seed=1.1, arm_l=34, arm_r=46)]),
    4: dict(decor="courtyard", cam=C, actors=[_actor(UNCL, 520, seed=2.0, arm_l=28, arm_r=36)]),
    5: dict(decor="courtyard", cam=A, actors=[_actor(SALIM, 400, seed=0.6, arm_l=30, arm_r=40)]),
    6: dict(decor="festival", cam=D, actors=[_actor(SALIM, 430, seed=1.5, arm_l=48, arm_r=54)]),
    7: dict(decor="festival", cam=B, actors=[_actor(SALIM, 380, seed=0.9, arm_l=52, arm_r=40),
                                             _actor(HODA, 620, flip=True, seed=1.8, mute=True)]),
    8: dict(decor="festival", cam=C, actors=[_actor(SALIM, 340, seed=1.2), _actor(HODA, 540, flip=True, seed=2.1)]),
    9: dict(decor="festival", cam=A, actors=[_actor(SALIM, 470, seed=2.3, arm_l=30, arm_r=38)]),
    10: dict(decor="courtyard", cam=B, actors=[_actor(SALIM, 460, seed=0.7, arm_l=44, arm_r=52)]),
    11: dict(decor="dusk_yard", cam=D, actors=[_actor(SALIM, 430, seed=1.4, arm_l=18, arm_r=22)]),
    12: dict(decor="dusk_yard", cam=B, actors=[_actor(SALIM, 470, seed=0.5, arm_l=40, arm_r=46)]),
    13: dict(decor="courtyard", cam=C, actors=[_actor(SALIM, 380, seed=1.7, arm_l=36, arm_r=44)]),
    14: dict(decor="courtyard", cam=A, actors=[_actor(SALIM, 440, seed=0.8, arm_l=28, arm_r=34)]),
    15: dict(decor="dusk_yard", cam=D, actors=[_actor(SALIM, 450, seed=2.0, arm_l=16, arm_r=20)]),
    16: dict(decor="dusk_yard", cam=B, actors=[_actor(SALIM, 380, seed=1.0),
                                              _actor(HODA, 640, flip=True, seed=1.9, arm_l=32, arm_r=38)]),
    17: dict(decor="courtyard", cam=A, actors=[_actor(SALIM, 460, seed=1.6, arm_l=30, arm_r=36)]),
    18: dict(decor="dusk_yard", cam=C, actors=[_actor(SALIM, 430, seed=0.6, arm_l=26, arm_r=32)]),
    19: dict(decor="dusk_yard", cam=B, actors=[_actor(SALIM, 470, seed=1.3, arm_l=54, arm_r=58)]),
    20: dict(decor="dusk_yard", cam=D, actors=[_actor(UNCL, 430, seed=2.2, arm_l=24, arm_r=30)]),
    21: dict(decor="dusk_yard", cam=A, actors=[_actor(UNCL, 400, seed=0.7, arm_l=20, arm_r=26),
                                              _actor(SALIM, 660, flip=True, seed=1.5, mute=True)]),
    22: dict(decor="dusk_yard", cam=B, actors=[_actor(SALIM, 450, seed=1.8, arm_l=34, arm_r=40)]),
    23: dict(decor="dusk_yard", cam=C, actors=[_actor(UNCL, 460, seed=0.9, arm_l=40, arm_r=46)]),
    24: dict(decor="courtyard", cam=A, actors=[_actor(UNCL, 380, seed=1.4, arm_l=44, arm_r=50),
                                              _actor(SALIM, 640, flip=True, seed=2.0, mute=True)]),
    25: dict(decor="courtyard", cam=D, actors=[_actor(SALIM, 450, seed=0.5, arm_l=28, arm_r=34)]),
    26: dict(decor="courtyard", cam=B, actors=[_actor(SALIM, 470, seed=1.1, arm_l=22, arm_r=28)]),
    27: dict(decor="courtyard", cam=C, actors=[_actor(SALIM, 440, seed=1.9, arm_l=32, arm_r=38),
                                              _actor(UMM, 700, flip=True, seed=0.8, mute=True)]),
}


# ---------------------------------------------------------------- cards
def title_card():
    cv = Canvas(R=2.0, seed=101)
    cv.fill_grad([(0.0, hx("#C7DAE0")), (0.3, hx("#E0E7D6")), (0.55, hx("#F5EBC8")),
                  (0.75, hx("#F3DDB4")), (1.0, hx("#DCC49C"))])
    _sun(cv, 790, 480, 96, (250, 206, 146))
    _birds(cv, (120, 360, 700, 540), n=4, seed=14)
    _hills(cv, (182, 192, 178), y=990, h=200, seed=17)
    _wall(cv, WALL_TOP, GROUND + 10, (208, 184, 142), cap=(184, 156, 118))
    for i, x in enumerate((280, 400, 520, 640, 760)):
        _seedling(cv, x, GROUND - 6, h=150 + (i % 3) * 14, wilt=0.0, seed=i)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=20, h=(30, 90), seed=31)
    return cv.img


def moral_card():
    cv = Canvas(R=2.0, seed=103)
    cv.fill_grad([(0.0, hx("#7E8CA4")), (0.3, hx("#A8AEC0")), (0.55, hx("#CBBFB0")),
                  (0.75, hx("#D6C4A6")), (1.0, hx("#BCAB90"))])
    _sun(cv, 790, 470, 74, (232, 186, 146))
    _hills(cv, (150, 156, 148), y=1000, h=190, seed=19)
    _wall(cv, WALL_TOP, GROUND + 10, (168, 150, 120), cap=(148, 128, 100))
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(26, 76), seed=37,
                       colours=[(92, 84, 62), (108, 96, 70), (84, 88, 62)])
    return cv.img


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep24/images")
    out.mkdir(parents=True, exist_ok=True)
    if "--cards" in sys.argv:
        title_card().convert("RGB").save(out / "title.png")
        moral_card().convert("RGB").save(out / "moral.png")
        print("cards written to", out)
