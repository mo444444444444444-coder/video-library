#!/usr/bin/env python3
"""scenes_ep40.py - «الصَّبرُ يُنبِتُ» - a boy waters a seed every day until it grows.

Look: the same neighbourhood as ep36-ep39 plus one garden family of plates: the young
soil patch with its fence and a tiny sprout, the same garden once the shrub is up, and
the garden at sunset.
"""
import random

import rig
from paperart import Canvas, hx

from scenes_ep24 import GROUND, BAND_Y, _actor, _sun, _hills
from scenes_ep25 import _housefront, _palms, room
from scenes_ep36 import (street_morning, street_well, bakery, carpenter, mosque_door,
                         mosque_room, street_sunset, _sky, _ground, _clouds)

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
HUMMAM = dict(kind="boy", s=1.26, fig=dict(dress=hx("#DCD6C0"), vest=hx("#8A5A4A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#D9C7A8")))
ELDER = dict(kind="granny", s=1.36, fig=dict(dress=hx("#C6C0A8")))
CHILD = dict(kind="boy", s=1.04, fig=dict(dress=hx("#E8DFC8"), vest=hx("#5C7E86")))
CHILD2 = dict(kind="boy", s=1.10, fig=dict(dress=hx("#DCD2B8"), vest=hx("#A2694A")))

SOIL = (126, 98, 68)
SOIL_D = (104, 80, 56)
LEAF = (104, 150, 96)
LEAF_D = (84, 128, 78)
CANOPY = (92, 140, 90)


def _garden(kind="young", seed=2501):
    """The yard behind the house: a fenced soil patch, a palm, the house wall."""
    cv = Canvas(R=2.0, seed=seed)
    _sky(cv, "warm" if kind != "sunset" else "sunset")
    _clouds(cv, seed + 3, 2)
    _hills(cv, (180, 190, 172), y=1015, h=150, seed=seed + 5)
    _housefront(cv, 620, 1140, 1010, col=(210, 180, 142), roof=(150, 104, 72), door=900, win=2)
    _palms(cv, (120,), GROUND - 6, h=560, seed=seed + 7)
    _ground(cv)
    lay = cv.layer((120, GROUND - 260, 720, BAND_Y + 30))
    lay.ell((180, GROUND - 20, 660, GROUND + 150), (152, 132, 104))          # bed shadow
    lay.rr((200, GROUND - 40, 640, GROUND + 120), 14, SOIL)                  # soil bed
    lay.rr((200, GROUND - 40, 640, GROUND - 16), 10, SOIL_D)
    for k in range(5):                                                        # furrows
        x = 250 + k * 84
        lay.capsule((x, GROUND - 8), (x + 6, GROUND + 104), 4, SOIL_D)
    # the small fence around the bed
    for k in range(7):
        x = 190 + k * 76
        lay.rr((x, GROUND - 150, x + 10, GROUND + 96), 4, (150, 116, 76))
        lay.ell((x - 10, GROUND + 90, x + 22, GROUND + 116), (140, 108, 70))
    lay.rr((186, GROUND - 120, 646, GROUND - 106), 4, (158, 122, 80))
    lay.rr((186, GROUND - 56, 646, GROUND - 44), 4, (158, 122, 80))
    cv.paste(lay)
    if kind in ("young", "sprout"):
        pass
    if kind == "sprout":
        lay2 = cv.layer((380, GROUND - 180, 480, GROUND + 20))
        lay2.capsule((430, GROUND - 40), (430, GROUND - 96), 4, (96, 132, 88))
        lay2.ell((404, GROUND - 128, 434, GROUND - 100), LEAF)
        lay2.ell((428, GROUND - 132, 460, GROUND - 104), LEAF_D)
        cv.paste(lay2)
    elif kind == "grown":
        # the young tree, its canopy and the shade it throws
        lay2 = cv.layer((300, GROUND - 620, 620, GROUND + 40))
        lay2.ell((320, GROUND - 30, 600, GROUND + 90), (150, 130, 102))
        lay2.rr((436, GROUND - 420, 470, GROUND - 10), 8, (128, 96, 62))
        lay2.capsule((452, GROUND - 300), (392, GROUND - 372), 10, (128, 96, 62))
        lay2.capsule((452, GROUND - 340), (516, GROUND - 408), 10, (120, 90, 58))
        for (cx, cy, r) in ((382, GROUND - 470, 96), (462, GROUND - 512, 112),
                            (546, GROUND - 466, 92), (462, GROUND - 424, 104)):
            lay2.ell((cx - r, cy - r * 0.86, cx + r, cy + r * 0.86), CANOPY)
        for (cx, cy, r) in ((400, GROUND - 500, 58), (492, GROUND - 486, 52),
                            (452, GROUND - 540, 46)):
            lay2.ell((cx - r, cy - r * 0.8, cx + r, cy + r * 0.8), LEAF)
        cv.paste(lay2)
    rig.grass_clusters(cv, (-40, GROUND + 30, 1120, BAND_Y + 8), n=12, h=(32, 88), seed=seed + 11)
    return cv


def garden_young():
    return _garden("young", 2511).img


def garden_sprout():
    return _garden("sprout", 2516).img


def garden_grown():
    return _garden("grown", 2521).img


def garden_sunset():
    return _garden_sunset()


def _garden_sunset():
    cv = Canvas(R=2.0, seed=2531)
    _sky(cv, "sunset")
    _clouds(cv, 2533, 3)
    _hills(cv, (170, 172, 158), y=1015, h=150, seed=2535)
    _housefront(cv, 620, 1140, 1010, col=(196, 166, 132), roof=(140, 96, 66), door=900, win=2)
    _palms(cv, (120,), GROUND - 6, h=560, seed=2537)
    _ground(cv)
    lay = cv.layer((300, GROUND - 620, 620, GROUND + 40))
    lay.ell((320, GROUND - 30, 600, GROUND + 90), (150, 130, 102))
    lay.rr((436, GROUND - 420, 470, GROUND - 10), 8, (118, 88, 58))
    lay.capsule((452, GROUND - 300), (392, GROUND - 372), 10, (118, 88, 58))
    lay.capsule((452, GROUND - 340), (516, GROUND - 408), 10, (110, 82, 54))
    for (cx, cy, r) in ((382, GROUND - 470, 96), (462, GROUND - 512, 112),
                        (546, GROUND - 466, 92), (462, GROUND - 424, 104)):
        lay.ell((cx - r, cy - r * 0.86, cx + r, cy + r * 0.86), (86, 128, 84))
    for (cx, cy, r) in ((400, GROUND - 500, 58), (492, GROUND - 486, 52),
                        (452, GROUND - 540, 46)):
        lay.ell((cx - r, cy - r * 0.8, cx + r, cy + r * 0.8), (100, 140, 92))
    cv.paste(lay)
    rig.grass_clusters(cv, (-40, GROUND + 30, 1120, BAND_Y + 8), n=12, h=(32, 88), seed=2539)
    return cv.img


DECOR = dict(garden_young=garden_young, garden_sprout=garden_sprout, garden_grown=garden_grown,
             garden_sunset=garden_sunset,
             street_morning=street_morning, street_sunset=street_sunset, room=room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="garden_young", cam=A, actors=[_actor(ADIL, 640, seed=1.1, arm_l=64, arm_r=44)]),
    2: dict(decor="garden_young", cam=B, actors=[_actor(ADIL, 640, seed=1.6, arm_l=76, arm_r=46)]),
    3: dict(decor="garden_young", cam=C, actors=[_actor(ADIL, 640, seed=1.9, arm_l=58, arm_r=54)]),
    4: dict(decor="garden_young", cam=D, actors=[_actor(ADIL, 520, seed=1.3, arm_l=56, arm_r=58),
                                                _actor(HUMMAM, 820, flip=True, seed=2.0, arm_l=58, arm_r=52)]),
    5: dict(decor="garden_young", cam=E, actors=[_actor(ADIL, 640, seed=1.5, arm_l=58, arm_r=56)]),
    6: dict(decor="garden_young", cam=F, actors=[_actor(UMM, 660, seed=1.8, arm_l=62, arm_r=48)]),
    7: dict(decor="garden_young", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=74, arm_r=46)]),
    8: dict(decor="garden_young", cam=B, actors=[_actor(ADIL, 660, seed=1.7, arm_l=60, arm_r=52)]),
    9: dict(decor="garden_young", cam=C, actors=[]),
    10: dict(decor="garden_young", cam=D, actors=[_actor(ADIL, 640, seed=1.4, arm_l=66, arm_r=44)]),
    11: dict(decor="garden_young", cam=E, actors=[_actor(ADIL, 520, seed=1.1, arm_l=64, arm_r=46),
                                                 _actor(HUMMAM, 820, flip=True, seed=1.9, arm_l=76, arm_r=44)]),
    12: dict(decor="garden_young", cam=F, actors=[]),
    13: dict(decor="garden_sprout", cam=A, actors=[_actor(ADIL, 660, seed=2.0, arm_l=58, arm_r=54)]),
    14: dict(decor="garden_sprout", cam=B, actors=[_actor(ADIL, 620, seed=1.3, arm_l=84, arm_r=44)]),
    15: dict(decor="garden_sprout", cam=C, actors=[_actor(UMM, 560, seed=1.7, arm_l=62, arm_r=48),
                                                 _actor(ADIL, 820, flip=True, seed=1.1, arm_l=58, arm_r=56)]),
    16: dict(decor="garden_grown", cam=D, actors=[_actor(ADIL, 660, seed=1.5, arm_l=62, arm_r=50)]),
    17: dict(decor="garden_grown", cam=E, actors=[_actor(CHILD, 440, seed=1.9, arm_l=60, arm_r=52),
                                                 _actor(CHILD2, 660, seed=1.2, arm_l=58, arm_r=54),
                                                 _actor(ADIL, 880, flip=True, seed=2.1, arm_l=56, arm_r=58)]),
    18: dict(decor="garden_grown", cam=F, actors=[_actor(ELDER, 620, seed=1.6, arm_l=72, arm_r=44)]),
    19: dict(decor="garden_grown", cam=A, actors=[_actor(ADIL, 640, seed=1.0, arm_l=64, arm_r=46)]),
    20: dict(decor="garden_grown", cam=B, actors=[]),
    21: dict(decor="garden_grown", cam=C, actors=[_actor(ADIL, 660, seed=1.8, arm_l=76, arm_r=44)]),
    22: dict(decor="garden_grown", cam=D, actors=[_actor(ADIL, 640, seed=1.4, arm_l=58, arm_r=54)]),
    23: dict(decor="garden_grown", cam=E, actors=[_actor(HUMMAM, 620, seed=1.1, arm_l=58, arm_r=52)]),
    24: dict(decor="garden_grown", cam=F, actors=[_actor(ADIL, 640, seed=1.9, arm_l=60, arm_r=52)]),
    25: dict(decor="garden_grown", cam=A, actors=[]),
    26: dict(decor="garden_sunset", cam=B, actors=[_actor(ADIL, 640, seed=1.3, arm_l=56, arm_r=58)]),
    27: dict(decor="garden_sunset", cam=C, actors=[]),
}


def title_card():
    return garden_young()


def moral_card():
    return garden_sunset()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep40/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
