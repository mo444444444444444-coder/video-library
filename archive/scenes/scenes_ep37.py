#!/usr/bin/env python3
"""scenes_ep37.py - «خُبزٌ لِلجَميع» - the baker's boy shares the day's bread.

Look: the same warm old neighbourhood as ep36 (street, bakery with the bread counter,
well, mosque door, sunset). No new decor: this episode reuses the ep36 plates.
"""
import rig
from paperart import hx

from scenes_ep24 import _actor
from scenes_ep36 import (street_morning, street_well, bakery, carpenter, mosque_door,
                         mosque_room, street_sunset, room, _sky, _base, _ground)

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#D9C7A8")))
RASHID = dict(kind="granny", s=1.36, fig=dict(dress=hx("#C6C0A8")))
CHILD = dict(kind="boy", s=1.06, fig=dict(dress=hx("#E4DCC6"), vest=hx("#8A6A4A")))
CHILD2 = dict(kind="boy", s=1.10, fig=dict(dress=hx("#DCD2B8"), vest=hx("#5C7E86")))

DECOR = dict(street_morning=street_morning, street_well=street_well, bakery=bakery,
             carpenter=carpenter, mosque_door=mosque_door, mosque_room=mosque_room,
             street_sunset=street_sunset, room=room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="street_morning", cam=A, actors=[]),
    2: dict(decor="bakery", cam=B, actors=[_actor(ADIL, 420, seed=1.1, arm_l=58, arm_r=60),
                                           _actor(UMM, 760, flip=True, seed=1.6, arm_l=60, arm_r=54)]),
    3: dict(decor="bakery", cam=C, actors=[_actor(UMM, 700, seed=1.4, arm_l=62, arm_r=48)]),
    4: dict(decor="bakery", cam=D, actors=[_actor(UMM, 700, seed=1.9, arm_l=64, arm_r=46)]),
    5: dict(decor="bakery", cam=E, actors=[_actor(RASHID, 520, seed=1.2, arm_l=66, arm_r=44),
                                           _actor(UMM, 800, flip=True, seed=2.0, arm_l=58, arm_r=52)]),
    6: dict(decor="bakery", cam=F, actors=[_actor(CHILD, 380, seed=1.7, arm_l=52, arm_r=58),
                                           _actor(UMM, 700, flip=True, seed=1.1, arm_l=58, arm_r=54),
                                           _actor(CHILD2, 900, flip=True, seed=2.2, arm_l=54, arm_r=56)]),
    7: dict(decor="bakery", cam=A, actors=[_actor(ADIL, 620, seed=1.5, arm_l=56, arm_r=58)]),
    8: dict(decor="bakery", cam=B, actors=[_actor(UMM, 700, seed=1.8, arm_l=58, arm_r=56)]),
    9: dict(decor="street_morning", cam=C, actors=[_actor(ADIL, 520, seed=2.1, arm_l=56, arm_r=58),
                                                   _actor(CHILD, 820, flip=True, seed=1.3, arm_l=54, arm_r=56)]),
    10: dict(decor="bakery", cam=D, actors=[_actor(CHILD, 660, seed=1.0, arm_l=50, arm_r=54)]),
    11: dict(decor="bakery", cam=E, actors=[_actor(ADIL, 620, seed=1.6, arm_l=72, arm_r=44)]),
    12: dict(decor="bakery", cam=F, actors=[_actor(UMM, 700, seed=2.3, arm_l=58, arm_r=52)]),
    13: dict(decor="bakery", cam=A, actors=[_actor(UMM, 700, seed=1.2, arm_l=60, arm_r=54)]),
    14: dict(decor="bakery", cam=B, actors=[_actor(ADIL, 620, seed=1.9, arm_l=62, arm_r=58)]),
    15: dict(decor="street_morning", cam=C, actors=[_actor(CHILD, 460, seed=1.4, arm_l=78, arm_r=56),
                                                    _actor(ADIL, 720, flip=True, seed=2.0, arm_l=58, arm_r=54),
                                                    _actor(CHILD2, 900, flip=True, seed=1.1, arm_l=56, arm_r=52)]),
    16: dict(decor="bakery", cam=D, actors=[_actor(RASHID, 520, seed=1.7, arm_l=76, arm_r=44),
                                           _actor(ADIL, 800, flip=True, seed=1.3, arm_l=56, arm_r=58)]),
    17: dict(decor="street_morning", cam=E, actors=[]),
    18: dict(decor="street_morning", cam=F, actors=[_actor(ADIL, 600, seed=1.5, arm_l=56, arm_r=60)]),
    19: dict(decor="street_morning", cam=A, actors=[_actor(RASHID, 640, seed=2.1, arm_l=70, arm_r=46)]),
    20: dict(decor="street_morning", cam=B, actors=[_actor(RASHID, 480, seed=1.2, arm_l=64, arm_r=52),
                                                    _actor(ADIL, 760, flip=True, seed=1.8, arm_l=62, arm_r=48)]),
    21: dict(decor="street_morning", cam=C, actors=[_actor(RASHID, 620, seed=1.6, arm_l=58, arm_r=54)]),
    22: dict(decor="bakery", cam=D, actors=[_actor(UMM, 700, seed=1.1, arm_l=62, arm_r=50)]),
    23: dict(decor="bakery", cam=E, actors=[]),
    24: dict(decor="bakery", cam=F, actors=[_actor(UMM, 520, seed=1.9, arm_l=66, arm_r=44),
                                           _actor(ADIL, 800, flip=True, seed=1.4, arm_l=58, arm_r=56)]),
    25: dict(decor="street_morning", cam=A, actors=[_actor(ADIL, 520, seed=2.2, arm_l=76, arm_r=46),
                                                    _actor(CHILD, 800, flip=True, seed=1.3, arm_l=74, arm_r=44)]),
    26: dict(decor="street_sunset", cam=B, actors=[_actor(ADIL, 420, seed=1.5, arm_l=58, arm_r=56),
                                                   _actor(UMM, 660, flip=True, seed=1.2, arm_l=56, arm_r=58),
                                                   _actor(RASHID, 880, flip=True, seed=1.9, arm_l=58, arm_r=54)]),
    27: dict(decor="street_sunset", cam=C, actors=[]),
}


def title_card():
    return bakery()


def moral_card():
    return street_sunset()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep37/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
