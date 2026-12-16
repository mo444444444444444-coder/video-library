#!/usr/bin/env python3
"""scenes_ep41.py - «أَشكُرُ ما عِندي» - a boy counts what he has and finds it plenty.

Look: the same neighbourhood as ep36-ep40. No new plates: his room, the street, the
bakery, the carpenter's bench and the sunset street.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor
from scenes_ep25 import room
from scenes_ep36 import (street_morning, street_well, bakery, carpenter, mosque_door,
                         mosque_room, street_sunset)

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
HUMMAM = dict(kind="boy", s=1.26, fig=dict(dress=hx("#DCD6C0"), vest=hx("#8A5A4A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#D9C7A8")))
CARP = dict(kind="granny", s=1.33, fig=dict(dress=hx("#B7AC94")))
WORKER = dict(kind="granny", s=1.32, fig=dict(dress=hx("#C3B79C")))
COBBLER = dict(kind="granny", s=1.35, fig=dict(dress=hx("#B9AE96")))
CHILD = dict(kind="boy", s=1.04, fig=dict(dress=hx("#E8DFC8"), vest=hx("#5C7E86")))

DECOR = dict(room=room, street_morning=street_morning, bakery=bakery, carpenter=carpenter,
             street_sunset=street_sunset, mosque_door=mosque_door)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="room", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=54)]),
    2: dict(decor="room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=62, arm_r=46)]),
    3: dict(decor="room", cam=C, actors=[_actor(UMM, 520, seed=1.3, arm_l=58, arm_r=52),
                                        _actor(ADIL, 800, flip=True, seed=1.9, arm_l=56, arm_r=58)]),
    4: dict(decor="street_morning", cam=D, actors=[_actor(WORKER, 520, seed=1.5, arm_l=74, arm_r=44),
                                                  _actor(ADIL, 820, flip=True, seed=1.0, arm_l=56, arm_r=58)]),
    5: dict(decor="street_morning", cam=E, actors=[_actor(CHILD, 560, seed=1.8, arm_l=64, arm_r=46),
                                                  _actor(ADIL, 820, flip=True, seed=1.2, arm_l=56, arm_r=58)]),
    6: dict(decor="street_morning", cam=F, actors=[_actor(COBBLER, 540, seed=1.4, arm_l=70, arm_r=46),
                                                  _actor(ADIL, 820, flip=True, seed=2.1, arm_l=54, arm_r=58)]),
    7: dict(decor="street_morning", cam=A, actors=[_actor(ADIL, 660, seed=1.7, arm_l=50, arm_r=52)]),
    8: dict(decor="street_morning", cam=B, actors=[_actor(ADIL, 660, seed=1.1, arm_l=54, arm_r=56)]),
    9: dict(decor="room", cam=C, actors=[_actor(UMM, 660, seed=1.9, arm_l=60, arm_r=50)]),
    10: dict(decor="room", cam=D, actors=[_actor(ADIL, 660, seed=1.3, arm_l=58, arm_r=54)]),
    11: dict(decor="room", cam=E, actors=[_actor(UMM, 660, seed=1.5, arm_l=62, arm_r=48)]),
    12: dict(decor="room", cam=F, actors=[_actor(ADIL, 660, seed=2.0, arm_l=58, arm_r=52)]),
    13: dict(decor="room", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=56, arm_r=58)]),
    14: dict(decor="room", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=72, arm_r=44)]),
    15: dict(decor="room", cam=C, actors=[_actor(ADIL, 660, seed=1.8, arm_l=76, arm_r=44)]),
    16: dict(decor="room", cam=D, actors=[_actor(ADIL, 700, seed=1.1, arm_l=84, arm_r=42)]),
    17: dict(decor="room", cam=E, actors=[_actor(UMM, 620, seed=1.4, arm_l=60, arm_r=52)]),
    18: dict(decor="room", cam=F, actors=[_actor(UMM, 640, seed=1.9, arm_l=58, arm_r=54)]),
    19: dict(decor="room", cam=A, actors=[_actor(ADIL, 640, seed=1.3, arm_l=58, arm_r=56)]),
    20: dict(decor="street_morning", cam=B, actors=[_actor(ADIL, 560, seed=1.5, arm_l=76, arm_r=44),
                                                   _actor(COBBLER, 840, flip=True, seed=1.0, arm_l=56, arm_r=58)]),
    21: dict(decor="bakery", cam=C, actors=[_actor(ADIL, 560, seed=1.8, arm_l=66, arm_r=44),
                                           _actor(UMM, 840, flip=True, seed=1.2, arm_l=58, arm_r=54)]),
    22: dict(decor="street_morning", cam=D, actors=[_actor(ADIL, 560, seed=1.4, arm_l=72, arm_r=44),
                                                   _actor(COBBLER, 840, flip=True, seed=2.0, arm_l=58, arm_r=54)]),
    23: dict(decor="street_morning", cam=E, actors=[_actor(COBBLER, 640, seed=1.7, arm_l=64, arm_r=48)]),
    24: dict(decor="street_morning", cam=F, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=54)]),
    25: dict(decor="street_morning", cam=A, actors=[_actor(ADIL, 540, seed=1.6, arm_l=56, arm_r=58),
                                                   _actor(HUMMAM, 820, flip=True, seed=1.9, arm_l=58, arm_r=52)]),
    26: dict(decor="street_morning", cam=B, actors=[_actor(ADIL, 660, seed=1.2, arm_l=60, arm_r=52)]),
    27: dict(decor="street_sunset", cam=C, actors=[]),
}


def title_card():
    return room()


def moral_card():
    return street_sunset()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep41/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
