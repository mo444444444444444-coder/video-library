#!/usr/bin/env python3
"""scenes_ep39.py - «الكِتابُ الَّذي أَعَدتُهُ» - a borrowed book, a torn page, the truth.

Look: the same neighbourhood as ep36-ep38. No new plates: the small room by the mosque
door, the old room at home, the carpenter's bench and the sunset street.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor
from scenes_ep25 import room
from scenes_ep36 import (street_morning, street_well, bakery, carpenter, mosque_door,
                         mosque_room, street_sunset)
from scenes_ep38 import street_shade

YASIR = dict(kind="boy", s=1.27, fig=dict(dress=hx("#F0E8D2"), vest=hx("#5C7E86")))
ELDER = dict(kind="granny", s=1.36, fig=dict(dress=hx("#C6C0A8")))
CARP = dict(kind="granny", s=1.33, fig=dict(dress=hx("#B7AC94")))

DECOR = dict(mosque_room=mosque_room, mosque_door=mosque_door, carpenter=carpenter,
             street_morning=street_morning, street_sunset=street_sunset,
             street_shade=street_shade, bakery=bakery, room=room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="mosque_room", cam=A, actors=[_actor(YASIR, 640, seed=1.1, arm_l=56, arm_r=58)]),
    2: dict(decor="mosque_room", cam=B, actors=[]),
    3: dict(decor="mosque_room", cam=C, actors=[_actor(ELDER, 560, seed=1.5, arm_l=70, arm_r=44),
                                                _actor(YASIR, 820, flip=True, seed=1.9, arm_l=58, arm_r=56)]),
    4: dict(decor="mosque_room", cam=D, actors=[_actor(YASIR, 640, seed=1.3, arm_l=48, arm_r=52)]),
    5: dict(decor="room", cam=E, actors=[_actor(YASIR, 660, seed=1.7, arm_l=54, arm_r=58)]),
    6: dict(decor="room", cam=F, actors=[]),
    7: dict(decor="room", cam=A, actors=[]),
    8: dict(decor="room", cam=B, actors=[]),
    9: dict(decor="room", cam=C, actors=[_actor(YASIR, 640, seed=2.0, arm_l=52, arm_r=56)]),
    10: dict(decor="room", cam=D, actors=[_actor(YASIR, 640, seed=1.2, arm_l=58, arm_r=54)]),
    11: dict(decor="room", cam=E, actors=[_actor(YASIR, 640, seed=1.8, arm_l=60, arm_r=52)]),
    12: dict(decor="carpenter", cam=F, actors=[_actor(CARP, 500, seed=1.4, arm_l=66, arm_r=44),
                                               _actor(YASIR, 800, flip=True, seed=1.0, arm_l=56, arm_r=58)]),
    13: dict(decor="carpenter", cam=A, actors=[_actor(CARP, 620, seed=1.9, arm_l=72, arm_r=44)]),
    14: dict(decor="carpenter", cam=B, actors=[_actor(YASIR, 640, seed=1.6, arm_l=58, arm_r=56)]),
    15: dict(decor="room", cam=C, actors=[_actor(YASIR, 640, seed=1.1, arm_l=54, arm_r=58)]),
    16: dict(decor="room", cam=D, actors=[_actor(YASIR, 660, seed=2.1, arm_l=56, arm_r=54)]),
    17: dict(decor="mosque_door", cam=E, actors=[_actor(YASIR, 620, seed=1.3, arm_l=58, arm_r=54)]),
    18: dict(decor="mosque_room", cam=F, actors=[_actor(ELDER, 620, seed=1.7, arm_l=64, arm_r=46)]),
    19: dict(decor="mosque_room", cam=A, actors=[_actor(ELDER, 620, seed=1.2, arm_l=70, arm_r=44)]),
    20: dict(decor="mosque_room", cam=B, actors=[_actor(ELDER, 560, seed=1.9, arm_l=58, arm_r=52),
                                                 _actor(YASIR, 820, flip=True, seed=1.4, arm_l=56, arm_r=58)]),
    21: dict(decor="mosque_room", cam=C, actors=[_actor(ELDER, 640, seed=1.0, arm_l=62, arm_r=48)]),
    22: dict(decor="mosque_room", cam=D, actors=[_actor(YASIR, 640, seed=1.6, arm_l=58, arm_r=54)]),
    23: dict(decor="mosque_room", cam=E, actors=[_actor(ELDER, 620, seed=2.2, arm_l=74, arm_r=44)]),
    24: dict(decor="mosque_room", cam=F, actors=[_actor(ELDER, 520, seed=1.1, arm_l=80, arm_r=42),
                                                _actor(YASIR, 800, flip=True, seed=1.8, arm_l=58, arm_r=56)]),
    25: dict(decor="mosque_room", cam=A, actors=[_actor(ELDER, 640, seed=1.5, arm_l=64, arm_r=48)]),
    26: dict(decor="street_sunset", cam=B, actors=[_actor(YASIR, 640, seed=1.2, arm_l=48, arm_r=52)]),
    27: dict(decor="street_sunset", cam=C, actors=[]),
}


def title_card():
    return mosque_room()


def moral_card():
    return street_sunset()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep39/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
