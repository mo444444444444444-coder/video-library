#!/usr/bin/env python3
"""scenes_ep43.py - «أُحاوِلُ مَرَّةً أُخْرى» - the shelf that took two tries.

Look: the same neighbourhood as ep36-ep42. No new plates: the carpenter's bench,
his room, the street and the sunset street.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor
from scenes_ep25 import room
from scenes_ep36 import street_morning, carpenter, street_sunset, bakery, mosque_door

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
HUMMAM = dict(kind="boy", s=1.26, fig=dict(dress=hx("#DCD6C0"), vest=hx("#8A5A4A")))
CARP = dict(kind="granny", s=1.33, fig=dict(dress=hx("#B7AC94")))

DECOR = dict(carpenter=carpenter, room=room, street_morning=street_morning,
             street_sunset=street_sunset)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="street_morning", cam=A, actors=[_actor(ADIL, 640, seed=1.1, arm_l=74, arm_r=46)]),
    2: dict(decor="carpenter", cam=B, actors=[_actor(CARP, 500, seed=1.5, arm_l=64, arm_r=48),
                                              _actor(ADIL, 820, flip=True, seed=1.9, arm_l=56, arm_r=58)]),
    3: dict(decor="carpenter", cam=C, actors=[_actor(CARP, 620, seed=1.3, arm_l=70, arm_r=46)]),
    4: dict(decor="carpenter", cam=D, actors=[_actor(ADIL, 640, seed=1.7, arm_l=48, arm_r=52)]),
    5: dict(decor="carpenter", cam=E, actors=[_actor(ADIL, 620, seed=2.0, arm_l=56, arm_r=54)]),
    6: dict(decor="carpenter", cam=F, actors=[_actor(ADIL, 640, seed=1.2, arm_l=58, arm_r=52)]),
    7: dict(decor="carpenter", cam=A, actors=[_actor(CARP, 620, seed=1.8, arm_l=62, arm_r=48)]),
    8: dict(decor="carpenter", cam=B, actors=[_actor(ADIL, 640, seed=1.4, arm_l=54, arm_r=56)]),
    9: dict(decor="carpenter", cam=C, actors=[_actor(CARP, 620, seed=1.1, arm_l=66, arm_r=46)]),
    10: dict(decor="carpenter", cam=D, actors=[_actor(ADIL, 640, seed=1.6, arm_l=50, arm_r=52)]),
    11: dict(decor="carpenter", cam=E, actors=[_actor(ADIL, 620, seed=1.9, arm_l=72, arm_r=44)]),
    12: dict(decor="carpenter", cam=F, actors=[_actor(ADIL, 640, seed=1.3, arm_l=76, arm_r=44)]),
    13: dict(decor="carpenter", cam=A, actors=[_actor(ADIL, 620, seed=2.1, arm_l=58, arm_r=54)]),
    14: dict(decor="carpenter", cam=B, actors=[]),
    15: dict(decor="carpenter", cam=C, actors=[_actor(CARP, 620, seed=1.5, arm_l=74, arm_r=44)]),
    16: dict(decor="carpenter", cam=D, actors=[_actor(CARP, 500, seed=1.2, arm_l=66, arm_r=48),
                                              _actor(ADIL, 820, flip=True, seed=1.8, arm_l=58, arm_r=54)]),
    17: dict(decor="street_morning", cam=E, actors=[_actor(ADIL, 640, seed=1.4, arm_l=76, arm_r=44)]),
    18: dict(decor="room", cam=F, actors=[_actor(ADIL, 640, seed=1.9, arm_l=78, arm_r=44)]),
    19: dict(decor="room", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=72, arm_r=46)]),
    20: dict(decor="room", cam=B, actors=[_actor(ADIL, 640, seed=1.6, arm_l=56, arm_r=58)]),
    21: dict(decor="room", cam=C, actors=[_actor(ADIL, 640, seed=2.0, arm_l=58, arm_r=52)]),
    22: dict(decor="room", cam=D, actors=[_actor(ADIL, 520, seed=1.3, arm_l=60, arm_r=50),
                                        _actor(HUMMAM, 820, flip=True, seed=1.7, arm_l=58, arm_r=54)]),
    23: dict(decor="room", cam=E, actors=[_actor(HUMMAM, 640, seed=1.5, arm_l=74, arm_r=44)]),
    24: dict(decor="room", cam=F, actors=[_actor(ADIL, 640, seed=1.2, arm_l=58, arm_r=54)]),
    25: dict(decor="room", cam=A, actors=[_actor(ADIL, 520, seed=1.9, arm_l=62, arm_r=48),
                                        _actor(HUMMAM, 820, flip=True, seed=1.1, arm_l=62, arm_r=48)]),
    26: dict(decor="street_sunset", cam=B, actors=[]),
    27: dict(decor="street_sunset", cam=C, actors=[]),
}


def title_card():
    return carpenter()


def moral_card():
    return street_sunset()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep43/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
