#!/usr/bin/env python3
"""scenes_ep31.py - «الظُّهرُ الَّذي اِستَرحنا فيه» - the field, the ox, the plough and the shade tree.

Fills the upper half of the frame (main, 13 Dec): every plate carries clouds, birds and
palms on the horizon, so the sky is never an empty band. One ground line per decor, one
sun per location, and every ground object (ox, plough, stone wall) has its own contact
shadow.
"""
import math
import random

import rig
from paperart import Canvas, hx

from scenes_ep24 import (GROUND, BAND_Y, WALL_TOP, _actor, _sun, _birds, _hills,
                         _wall, _crowd, _stones, _seedling)
from scenes_ep25 import _housefront, _palms, room
from scenes_ep27 import yard_a, yard_b, yard_c, yard_dusk

SALIM = dict(kind="boy", s=1.34)
RASHID = dict(kind="granny", s=1.40, fig=dict(dress=hx("#C9C0AE")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))

OX = (150, 122, 92)
OX_D = (120, 96, 72)
OX_L = (176, 148, 116)
ROPE = (206, 186, 142)


# ---------------------------------------------------------------- sky fill
def _clouds(cv, box, n=4, seed=11, col=(252, 250, 242), alpha=0.9):
    """Soft paper clouds: a run of overlapping ellipses, pale enough to read as paper."""
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box
    for i in range(n):
        cx = x0 + rnd.uniform(0, max(1, x1 - x0))
        cy = y0 + rnd.uniform(0, max(1, y1 - y0))
        w = rnd.uniform(120, 240)
        h = w * rnd.uniform(0.30, 0.42)
        lay = cv.layer((cx - w, cy - h * 2, cx + w, cy + h * 2))
        for k in range(4):
            f = 0.55 + 0.15 * k
            lay.ell((cx - w * f + k * 12, cy - h * (0.55 + 0.1 * k),
                     cx + w * f - k * 10, cy + h * (0.55 + 0.1 * k)), col)
        cv.paste(lay)


def _ox(cv, x, base, s=1.0, tired=False):
    """A paper ox in profile facing right: barrel body, angled neck, low head, curved
    horns, thick legs with hooves, tail with a tuft, and a yoke across the neck."""
    lay = cv.layer((x - 320 * s, base - 470 * s, x + 340 * s, base + 30))
    lay.ell((x - 200 * s, base - 24 * s, x + 220 * s, base + 16 * s), (128, 108, 84))  # shadow
    # legs: thick, with darker hooves
    for dx, ddx in ((-120, -10), (-70, -4), (60, 4), (112, 10)):
        lay.rr((x + dx * s - 17 * s, base - 200 * s, x + dx * s + 17 * s, base - 30 * s), 12 * s, OX)
        lay.rr((x + ddx * s - 18 * s, base - 34 * s, x + ddx * s + 18 * s, base - 2 * s), 6 * s, (96, 74, 54))
    # body: barrel with a rounded back
    lay.rr((x - 176 * s, base - 372 * s, x + 128 * s, base - 176 * s), 62 * s, OX)
    lay.ell((x - 150 * s, base - 366 * s, x + 60 * s, base - 280 * s), OX_L)   # back light
    # neck + head
    drop = 34 * s if tired else 0
    lay.capsule((x + 96 * s, base - 340 * s), (x + 206 * s, base - 262 * s + drop), 58 * s, OX)
    lay.ell((x + 168 * s, base - 306 * s + drop, x + 292 * s, base - 196 * s + drop), OX)  # head
    lay.ell((x + 254 * s, base - 268 * s + drop, x + 312 * s, base - 216 * s + drop), OX_L)  # muzzle
    lay.ell((x + 296 * s, base - 254 * s + drop, x + 308 * s, base - 244 * s + drop), (86, 62, 48))
    lay.ell((x + 214 * s, base - 292 * s + drop, x + 228 * s, base - 278 * s + drop), (44, 34, 28))
    # ears
    lay.ell((x + 172 * s, base - 330 * s + drop, x + 200 * s, base - 306 * s + drop), OX_D)
    # curved horns
    lay.capsule((x + 198 * s, base - 324 * s + drop), (x + 182 * s, base - 344 * s + drop), 13 * s, (226, 210, 178))
    lay.capsule((x + 248 * s, base - 324 * s + drop), (x + 262 * s, base - 342 * s + drop), 13 * s, (226, 210, 178))
    # tail with tuft
    lay.capsule((x - 172 * s, base - 344 * s), (x - 202 * s, base - 214 * s), 9 * s, OX_D)
    lay.ell((x - 216 * s, base - 224 * s, x - 190 * s, base - 186 * s), OX_D)
    # collar sitting on the neck, where the rope ties
    lay.capsule((x + 112 * s, base - 352 * s), (x + 176 * s, base - 300 * s), 16 * s, (140, 104, 68))
    cv.paste(lay)


def _plow(cv, x, base, s=1.0):
    """Wooden plough sitting in the furrow: beam, upright handle and the iron share."""
    lay = cv.layer((x - 220 * s, base - 240 * s, x + 240 * s, base + 40))
    lay.ell((x - 150 * s, base - 20 * s, x + 170 * s, base + 16 * s), (126, 104, 80))
    lay.capsule((x - 120 * s, base - 104 * s), (x + 96 * s, base - 132 * s), 15 * s, (150, 112, 74))
    lay.capsule((x - 96 * s, base - 108 * s), (x - 150 * s, base - 208 * s), 13 * s, (150, 112, 74))
    lay.poly([(x + 56 * s, base - 138 * s), (x + 116 * s, base - 122 * s),
              (x + 104 * s, base + 6 * s), (x + 52 * s, base - 2 * s)], (112, 108, 106))
    lay.poly([(x + 104 * s, base + 6 * s), (x + 52 * s, base - 2 * s),
              (x + 60 * s, base + 18 * s), (x + 100 * s, base + 20 * s)], (84, 80, 78))
    cv.paste(lay)


def _rope(cv, p1, p2, w=8):
    lay = cv.layer((min(p1[0], p2[0]) - 40, min(p1[1], p2[1]) - 40,
                    max(p1[0], p2[0]) + 40, max(p1[1], p2[1]) + 40))
    lay.capsule(p1, p2, w, ROPE)
    cv.paste(lay)


# ---------------------------------------------------------------- decors
def _field(tone="day", ox=False, tired=False, plow=False, furrow=False, sown=False, seed=301):
    """Open field: wide sky filled with clouds, birds and palms, a stone wall, furrows."""
    skies = {
        "dawn": [(0.0, hx("#9FB6C6")), (0.30, hx("#D9DCCE")), (0.55, hx("#F6E3BE")),
                 (0.78, hx("#F2CFA0")), (1.0, hx("#D3B58A"))],
        "day": [(0.0, hx("#8FB4D2")), (0.32, hx("#C6DCE4")), (0.58, hx("#F1E8CB")),
                (0.80, hx("#EFD9B0")), (1.0, hx("#D8BE96"))],
        "noon": [(0.0, hx("#8CB0CE")), (0.28, hx("#CFDCD8")), (0.54, hx("#F5E7C6")),
                 (0.78, hx("#F2D8A8")), (1.0, hx("#DCC196"))],
        "dusk": [(0.0, hx("#6E7C9A")), (0.26, hx("#B7A6AE")), (0.52, hx("#EBC39A")),
                 (0.76, hx("#E7A97E")), (1.0, hx("#B98A66"))],
    }
    cv = Canvas(R=2.0, seed=seed)
    cv.fill_grad(skies[tone])
    sun = dict(dawn=(250, 224, 170), day=(252, 226, 168), noon=(255, 244, 206), dusk=(246, 186, 138))[tone]
    _clouds(cv, (-40, 150, 1120, 520), n=4, seed=seed + 1,
            col=(252, 250, 244) if tone != "dusk" else (238, 214, 206))
    _sun(cv, 320 if tone != "dusk" else 800, 430, 96, sun)
    _birds(cv, (150, 250, 940, 520), n=5, seed=seed + 2)
    _hills(cv, (176, 186, 176) if tone != "dusk" else (150, 132, 130), y=1010, h=180, seed=seed + 3)
    _palms(cv, (40, 1030), GROUND - 8, h=700, seed=seed + 4)
    _wall(cv, GROUND - 120, GROUND + 10, (176, 154, 118), cap=(148, 124, 92), x0=-60, x1=360)
    _wall(cv, GROUND - 120, GROUND + 10, (176, 154, 118), cap=(148, 124, 92), x0=820, x1=1140)
    if furrow:
        for i in range(7):
            y = GROUND - 40 + i * 34
            lay = cv.layer((-60, y - 14, 1140, y + 16))
            lay.rr((-60, y - 6, 1140, y + 8), 6, (150, 122, 88))
            cv.paste(lay)
    if sown:
        for row in range(3):
            for i, x in enumerate(range(-30, 1120, 96)):
                _seedling(cv, x, GROUND - 40 + row * 46, h=64 + row * 26, wilt=0.0,
                          seed=seed + 10 + row * 7 + i)
    _stones(cv, GROUND - 46, GROUND + 6, 8, seed=seed + 5)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=22, h=(44, 124), seed=seed + 6)
    if plow:
        _plow(cv, 520, GROUND - 6, s=1.0)
    if ox:
        _ox(cv, 250, GROUND - 4, s=1.0, tired=tired)
    if plow and ox:
        _rope(cv, (408, GROUND - 322), (462, GROUND - 100), w=9)
    return cv.img


def field_dawn():
    return _field("dawn", ox=True, plow=True, seed=301)


def field_day():
    return _field("day", ox=True, plow=True, seed=311)


def field_noon_tired():
    return _field("noon", ox=True, tired=True, plow=True, furrow=True, seed=321)


def field_furrows():
    return _field("noon", furrow=True, seed=331)


def field_dusk():
    return _field("dusk", furrow=True, seed=341)


def field_sown():
    return _field("day", sown=True, seed=351)


def shade_tree():
    """The tree where the ox rests: wide canopy, deep shade, sky filled behind it."""
    cv = Canvas(R=2.0, seed=361)
    cv.fill_grad([(0.0, hx("#9CB4CC")), (0.30, hx("#D6DCCC")), (0.56, hx("#F3E6C6")),
                  (0.78, hx("#EFD5AC")), (1.0, hx("#D6BC94"))])
    _clouds(cv, (-40, 140, 1120, 470), n=3, seed=363)
    _sun(cv, 840, 400, 92, (252, 232, 180))
    _birds(cv, (120, 230, 900, 460), n=4, seed=365)
    _hills(cv, (178, 188, 176), y=1020, h=170, seed=367)
    _palms(cv, (60, 1010), GROUND - 8, h=620, seed=369)
    lay = cv.layer((-60, GROUND - 900, 1140, GROUND + 30))
    lay.ell((250, GROUND - 120, 830, GROUND + 20), (140, 120, 92))         # canopy shadow
    lay.rr((520, GROUND - 620, 556, GROUND + 4), 10, (120, 88, 62))        # trunk
    for dx, dy, r in ((-150, -700, 210), (60, -760, 240), (250, -690, 200), (-40, -640, 180)):
        lay.ell((520 + dx - r, GROUND + dy - r * 0.7, 520 + dx + r, GROUND + dy + r * 0.7),
                (108, 140, 96) if dy % 2 else (126, 156, 106))
    cv.paste(lay)
    _stones(cv, GROUND - 40, GROUND + 6, 6, seed=371)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(40, 110), seed=373)
    return cv.img


def yard():
    return yard_a()


def home():
    """The house yard at the end of the day, with the wall and a palm behind."""
    cv = Canvas(R=2.0, seed=381)
    cv.fill_grad([(0.0, hx("#9FB0C4")), (0.28, hx("#DCDCCE")), (0.54, hx("#F4E6C4")),
                  (0.78, hx("#EFD3A8")), (1.0, hx("#D2B78E"))])
    _clouds(cv, (-40, 140, 1120, 480), n=3, seed=383)
    _sun(cv, 300, 420, 88, (250, 226, 176))
    _birds(cv, (150, 240, 920, 470), n=4, seed=385)
    _hills(cv, (178, 186, 176), y=1015, h=170, seed=387)
    _housefront(cv, -60, 420, 1040, col=(206, 176, 138), door=160)
    _palms(cv, (60, 1030), GROUND - 6, h=660, seed=389)
    _stones(cv, GROUND - 40, GROUND + 6, 6, seed=391)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=16, h=(36, 100), seed=393)
    return cv.img


# render_anim looks the decor up by module-level function name
DECOR = dict(field_dawn=field_dawn, field_day=field_day, field_noon_tired=field_noon_tired,
             field_furrows=field_furrows, field_dusk=field_dusk, field_sown=field_sown,
             shade_tree=shade_tree, yard=yard, home=home)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="field_dawn", cam=A, actors=[_actor(SALIM, 780, flip=True, seed=0.4, arm_l=52, arm_r=60)]),
    2: dict(decor="field_dawn", cam=B, actors=[_actor(SALIM, 760, flip=True, seed=1.1, arm_l=54, arm_r=58)]),
    3: dict(decor="field_dawn", cam=C, actors=[_actor(SALIM, 780, flip=True, seed=1.6, arm_l=54, arm_r=58)]),
    4: dict(decor="field_day", cam=D, actors=[_actor(SALIM, 800, flip=True, seed=2.0, arm_l=60, arm_r=56)]),
    5: dict(decor="field_day", cam=E, actors=[_actor(SALIM, 800, flip=True, seed=0.8, arm_l=56, arm_r=64)]),
    6: dict(decor="field_day", cam=F, actors=[_actor(RASHID, 760, seed=1.4, arm_l=54, arm_r=58)]),
    7: dict(decor="field_day", cam=A, actors=[_actor(RASHID, 740, seed=1.9, arm_l=54, arm_r=58)]),
    8: dict(decor="field_day", cam=C, actors=[_actor(SALIM, 800, flip=True, seed=1.2, arm_l=54, arm_r=58)]),
    9: dict(decor="field_noon_tired", cam=B, actors=[_actor(SALIM, 820, flip=True, seed=2.2, arm_l=50, arm_r=58)]),
    10: dict(decor="field_furrows", cam=D, actors=[_actor(SALIM, 700, flip=True, seed=1.0, arm_l=56, arm_r=64)]),
    11: dict(decor="field_noon_tired", cam=F, actors=[_actor(SALIM, 800, flip=True, seed=1.7, arm_l=54, arm_r=58)]),
    12: dict(decor="field_noon_tired", cam=C, actors=[_actor(SALIM, 790, flip=True, seed=0.6, arm_l=54, arm_r=58)]),
    13: dict(decor="field_furrows", cam=A, actors=[_actor(SALIM, 560, y=GROUND - 90, seed=1.5, arm_l=54, arm_r=58)]),
    14: dict(decor="field_noon_tired", cam=E, actors=[_actor(RASHID, 760, seed=2.1, arm_l=54, arm_r=58)]),
    15: dict(decor="field_furrows", cam=B, actors=[_actor(RASHID, 740, seed=1.3, arm_l=54, arm_r=58)]),
    16: dict(decor="shade_tree", cam=C, actors=[_actor(SALIM, 640, seed=0.9, arm_l=60, arm_r=56)]),
    17: dict(decor="shade_tree", cam=D, actors=[_actor(SALIM, 660, seed=1.8, arm_l=54, arm_r=62)]),
    18: dict(decor="field_day", cam=F, actors=[_actor(SALIM, 800, flip=True, seed=2.3, arm_l=52, arm_r=58)]),
    19: dict(decor="field_day", cam=A, actors=[_actor(SALIM, 780, flip=True, seed=1.1, arm_l=58, arm_r=54)]),
    20: dict(decor="field_day", cam=C, actors=[_actor(RASHID, 720, seed=1.6, arm_l=54, arm_r=58),
                                               _actor(SALIM, 900, flip=True, seed=0.7, arm_l=52, arm_r=60)]),
    21: dict(decor="field_dusk", cam=B, actors=[_actor(SALIM, 780, flip=True, seed=2.0, arm_l=56, arm_r=64)]),
    22: dict(decor="yard", cam=D, actors=[_actor(SALIM, 430, seed=1.4, arm_l=54, arm_r=58)]),
    23: dict(decor="home", cam=E, actors=[_actor(UMM, 640, seed=1.0, arm_l=54, arm_r=58),
                                         _actor(SALIM, 380, seed=1.9, arm_l=52, arm_r=60)]),
    24: dict(decor="field_sown", cam=F, actors=[_actor(SALIM, 780, flip=True, seed=0.8, arm_l=54, arm_r=58),
                                               _actor(RASHID, 560, seed=2.1, arm_l=60, arm_r=56)]),
    25: dict(decor="field_sown", cam=A, actors=[_actor(SALIM, 760, flip=True, seed=1.3, arm_l=56, arm_r=64)]),
    26: dict(decor="field_sown", cam=C, actors=[_actor(RASHID, 720, seed=1.7, arm_l=54, arm_r=58)]),
    27: dict(decor="field_dusk", cam=D, actors=[_actor(SALIM, 700, flip=True, seed=2.2, arm_l=54, arm_r=62)]),
}


# ---------------------------------------------------------------- cards
def title_card():
    return _field("dawn", ox=True, plow=True, seed=301)


def moral_card():
    return _field("dusk", furrow=True, seed=341)


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep31/images")
    out.mkdir(parents=True, exist_ok=True)
    if "--cards" in sys.argv:
        title_card().convert("RGB").save(out / "title.png")
        moral_card().convert("RGB").save(out / "moral.png")
        print("cards written to", out)
