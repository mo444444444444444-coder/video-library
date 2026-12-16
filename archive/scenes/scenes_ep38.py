#!/usr/bin/env python3
"""scenes_ep38.py - «الظِّلُّ الَّذي صَنَعناه» - two boys stretch a cloth into shade.

Look: the same warm neighbourhood as ep36/ep37, but the sun is high and hard. One new
plate: the street with the cloth stretched between two posts, its shade on the ground.
"""
import random

import rig
from paperart import hx

from paperart import Canvas

from scenes_ep24 import GROUND, BAND_Y, _actor, _sun, _hills
from scenes_ep25 import _housefront, _palms, room
from scenes_ep36 import (street_morning, street_well, bakery, carpenter, mosque_door,
                         mosque_room, street_sunset, _sky, _ground, _clouds)

YASIR = dict(kind="boy", s=1.27, fig=dict(dress=hx("#F0E8D2"), vest=hx("#5C7E86")))
HUDHUD = dict(kind="boy", s=1.24, fig=dict(dress=hx("#E2DAC4"), vest=hx("#8A5A4A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#D9C7A8")))
ELDER = dict(kind="granny", s=1.36, fig=dict(dress=hx("#C6C0A8")))
CARP = dict(kind="granny", s=1.33, fig=dict(dress=hx("#B7AC94")))
CHILD = dict(kind="boy", s=1.04, fig=dict(dress=hx("#E8DFC8"), vest=hx("#7A8C5A")))
CHILD2 = dict(kind="boy", s=1.10, fig=dict(dress=hx("#DCD2B8"), vest=hx("#A2694A")))
MAN = dict(kind="granny", s=1.30, fig=dict(dress=hx("#CFC3A6")))

CLOTH = (206, 186, 150)
CLOTH_D = (176, 152, 116)


def street_shade():
    """The street with the cloth stretched between two posts: poles, a sagging cloth
    with a fold shadow, and the patch of shade it throws on the ground."""
    cv = _base_hot()
    top = GROUND - 790
    lay = cv.layer((-60, top - 80, 1140, BAND_Y + 40))
    # the two posts the cloth is tied to
    lay.rr((150, top + 40, 182, GROUND + 10), 6, (140, 108, 72))
    lay.rr((898, top + 40, 930, GROUND + 10), 6, (140, 108, 72))
    lay.ell((132, GROUND - 6, 210, GROUND + 34), (154, 132, 104))
    lay.ell((880, GROUND - 6, 958, GROUND + 34), (154, 132, 104))
    # the cloth, a wide sheet sagging between the two posts
    top_pts = [(160, top + 40), (470, top + 120), (920, top + 40)]
    bot_pts = [(920, top + 250), (470, top + 330), (160, top + 250)]
    lay.poly(top_pts + bot_pts, CLOTH)
    lay.poly([(160, top + 236), (470, top + 316), (920, top + 236),
              (920, top + 250), (470, top + 330), (160, top + 250)], CLOTH_D)
    for k in range(4):                                    # folds
        x = 250 + k * 175
        lay.capsule((x, top + 62), (x + 6, top + 250), 3, (188, 166, 128))
    # the shade it throws on the ground
    lay.ell((190, GROUND - 40, 890, BAND_Y - 30), (174, 150, 118))
    lay.ell((240, GROUND - 10, 840, BAND_Y - 70), (166, 142, 110))
    cv.paste(lay)
    return cv.img


def _base_hot():
    cv = Canvas(R=2.0, seed=2401)
    _sky(cv, "warm")
    _clouds(cv, 2401, 2)
    _hills(cv, (186, 194, 172), y=1015, h=160, seed=2405)
    _housefront(cv, -60, 470, 1010, col=(216, 186, 146), door=200)
    _housefront(cv, 600, 1140, 1010, col=(208, 180, 142), roof=(150, 104, 72), door=800, win=2)
    _palms(cv, (60, 1030), GROUND - 6, h=600, seed=2407)
    _ground(cv)
    rig.grass_clusters(cv, (-40, GROUND + 30, 1120, BAND_Y + 8), n=12, h=(32, 88), seed=2411)
    return cv


DECOR = dict(street_morning=street_morning, street_well=street_well, bakery=bakery,
             carpenter=carpenter, mosque_door=mosque_door, mosque_room=mosque_room,
             street_sunset=street_sunset, street_shade=street_shade, room=room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="street_morning", cam=A, actors=[]),
    2: dict(decor="street_morning", cam=B, actors=[_actor(MAN, 480, seed=1.2, arm_l=58, arm_r=54),
                                                   _actor(CHILD, 780, flip=True, seed=1.7, arm_l=54, arm_r=58)]),
    3: dict(decor="street_morning", cam=C, actors=[_actor(UMM, 640, seed=1.5, arm_l=62, arm_r=44)]),
    4: dict(decor="street_morning", cam=D, actors=[_actor(ELDER, 660, seed=1.9, arm_l=70, arm_r=46)]),
    5: dict(decor="street_morning", cam=E, actors=[_actor(YASIR, 540, seed=1.1, arm_l=56, arm_r=58),
                                                   _actor(HUDHUD, 800, flip=True, seed=1.6, arm_l=58, arm_r=54)]),
    6: dict(decor="street_morning", cam=F, actors=[_actor(YASIR, 540, seed=2.0, arm_l=58, arm_r=52),
                                                   _actor(HUDHUD, 800, flip=True, seed=1.3, arm_l=56, arm_r=58)]),
    7: dict(decor="carpenter", cam=A, actors=[_actor(CARP, 460, seed=1.4, arm_l=64, arm_r=46),
                                              _actor(YASIR, 780, flip=True, seed=2.1, arm_l=56, arm_r=58)]),
    8: dict(decor="carpenter", cam=B, actors=[_actor(CARP, 480, seed=1.8, arm_l=76, arm_r=44),
                                              _actor(HUDHUD, 800, flip=True, seed=1.2, arm_l=58, arm_r=54)]),
    9: dict(decor="street_morning", cam=C, actors=[_actor(UMM, 560, seed=1.0, arm_l=66, arm_r=44),
                                                   _actor(YASIR, 820, flip=True, seed=1.9, arm_l=58, arm_r=56)]),
    10: dict(decor="street_shade", cam=D, actors=[_actor(YASIR, 520, seed=1.5, arm_l=92, arm_r=48),
                                                  _actor(HUDHUD, 820, flip=True, seed=2.0, arm_l=90, arm_r=46)]),
    11: dict(decor="street_shade", cam=E, actors=[]),
    12: dict(decor="street_shade", cam=F, actors=[_actor(ELDER, 640, seed=1.3, arm_l=56, arm_r=58)]),
    13: dict(decor="street_shade", cam=A, actors=[_actor(UMM, 560, seed=1.7, arm_l=60, arm_r=52),
                                                  _actor(CHILD, 780, flip=True, seed=1.1, arm_l=54, arm_r=56)]),
    14: dict(decor="street_shade", cam=B, actors=[_actor(MAN, 460, seed=1.4, arm_l=58, arm_r=54),
                                                  _actor(CHILD, 700, flip=True, seed=2.2, arm_l=54, arm_r=58),
                                                  _actor(CHILD2, 900, flip=True, seed=1.0, arm_l=56, arm_r=52)]),
    15: dict(decor="street_shade", cam=C, actors=[_actor(CHILD, 420, seed=1.8, arm_l=62, arm_r=48),
                                                  _actor(CHILD2, 620, seed=1.2, arm_l=58, arm_r=54),
                                                  _actor(CHILD, 840, flip=True, seed=2.1, arm_l=56, arm_r=58)]),
    16: dict(decor="street_shade", cam=D, actors=[_actor(MAN, 640, seed=1.6, arm_l=74, arm_r=44)]),
    17: dict(decor="street_shade", cam=E, actors=[_actor(MAN, 520, seed=1.1, arm_l=58, arm_r=54),
                                                  _actor(UMM, 800, flip=True, seed=1.9, arm_l=56, arm_r=58)]),
    18: dict(decor="carpenter", cam=F, actors=[_actor(CARP, 640, seed=1.5, arm_l=62, arm_r=50)]),
    19: dict(decor="street_shade", cam=A, actors=[]),
    20: dict(decor="street_shade", cam=B, actors=[]),
    21: dict(decor="street_shade", cam=C, actors=[_actor(YASIR, 540, seed=1.3, arm_l=60, arm_r=52),
                                                  _actor(HUDHUD, 800, flip=True, seed=2.0, arm_l=58, arm_r=54)]),
    22: dict(decor="street_shade", cam=D, actors=[_actor(HUDHUD, 560, seed=1.7, arm_l=64, arm_r=46),
                                                  _actor(YASIR, 820, flip=True, seed=1.2, arm_l=56, arm_r=58)]),
    23: dict(decor="street_shade", cam=E, actors=[_actor(CHILD, 440, seed=1.0, arm_l=58, arm_r=54),
                                                  _actor(CHILD2, 660, seed=1.9, arm_l=56, arm_r=58),
                                                  _actor(CHILD, 880, flip=True, seed=1.4, arm_l=54, arm_r=56)]),
    24: dict(decor="street_shade", cam=F, actors=[_actor(CARP, 520, seed=1.6, arm_l=72, arm_r=44),
                                                  _actor(YASIR, 800, flip=True, seed=1.1, arm_l=56, arm_r=58)]),
    25: dict(decor="street_shade", cam=A, actors=[_actor(UMM, 560, seed=1.8, arm_l=62, arm_r=48),
                                                  _actor(CHILD, 800, flip=True, seed=1.3, arm_l=52, arm_r=54)]),
    26: dict(decor="street_sunset", cam=B, actors=[]),
    27: dict(decor="street_sunset", cam=C, actors=[]),
}


def title_card():
    return street_shade()


def moral_card():
    return street_sunset()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep38/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
