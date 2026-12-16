#!/usr/bin/env python3
"""scenes_ep49.py - «لا أَحكُمُ قَبلَ أَن أَعرِف» - the boy who called a stranger a thief.

Look: the morning street and the neighbour's door, the family room, and the yard
in the evening.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
ZAYD = dict(kind="boy", s=1.25, fig=dict(dress=hx("#DCD4BE"), vest=hx("#5A7A8A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
JAR = dict(kind="man", s=1.40, fig=dict(age="elder", robe=hx("#5E5A46"), vest=hx("#40382A")))

DECOR = dict(room=room, courtyard=courtyard, street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="street_morning", cam=A, actors=[_actor(ADIL, 620, seed=1.1, arm_l=62, arm_r=48)]),
    2: dict(decor="street_morning", cam=B, actors=[_actor(ZAYD, 620, seed=1.6, arm_l=74, arm_r=44)]),
    3: dict(decor="street_morning", cam=C, actors=[_actor(ADIL, 620, seed=1.2, arm_l=40, arm_r=44)]),
    4: dict(decor="street_morning", cam=D, actors=[_actor(ADIL, 620, seed=1.8, arm_l=78, arm_r=44)]),
    5: dict(decor="room", cam=E, actors=[_actor(UMM, 520, y=1450, seed=1.3, arm_l=64, arm_r=48),
                                         _actor(ADIL, 820, y=1450, flip=True, seed=1.1, arm_l=70, arm_r=46)]),
    6: dict(decor="room", cam=F, actors=[_actor(ADIL, 620, y=1450, seed=1.7, arm_l=66, arm_r=48)]),
    7: dict(decor="room", cam=A, actors=[_actor(UMM, 620, y=1450, flip=True, seed=1.2, arm_l=62, arm_r=48)]),
    8: dict(decor="room", cam=B, actors=[_actor(ADIL, 620, y=1450, seed=1.9, arm_l=34, arm_r=38)]),
    9: dict(decor="room", cam=C, actors=[_actor(UMM, 620, y=1450, seed=1.4, arm_l=68, arm_r=46)]),
    10: dict(decor="street_morning", cam=D, actors=[_actor(JAR, 620, seed=1.1, arm_l=58, arm_r=54)]),
    11: dict(decor="street_morning", cam=E, actors=[_actor(JAR, 620, seed=1.6, arm_l=64, arm_r=48)]),
    12: dict(decor="street_morning", cam=F, actors=[_actor(ADIL, 520, seed=1.3, arm_l=36, arm_r=40),
                                                   _actor(JAR, 800, flip=True, seed=1.9, arm_l=58, arm_r=54)]),
    13: dict(decor="street_morning", cam=A, actors=[_actor(JAR, 620, seed=1.2, arm_l=62, arm_r=48)]),
    14: dict(decor="street_morning", cam=B, actors=[_actor(ADIL, 620, seed=1.8, arm_l=40, arm_r=44)]),
    15: dict(decor="street_morning", cam=C, actors=[_actor(JAR, 620, seed=1.4, arm_l=60, arm_r=50)]),
    16: dict(decor="street_morning", cam=D, actors=[_actor(ADIL, 620, seed=1.1, arm_l=44, arm_r=48)]),
    17: dict(decor="street_morning", cam=E, actors=[_actor(JAR, 620, seed=1.7, arm_l=66, arm_r=48)]),
    18: dict(decor="street_morning", cam=F, actors=[_actor(ZAYD, 620, seed=1.2, arm_l=58, arm_r=54)]),
    19: dict(decor="street_morning", cam=A, actors=[_actor(ADIL, 520, seed=1.9, arm_l=58, arm_r=54),
                                                   _actor(ZAYD, 800, flip=True, seed=1.3, arm_l=56, arm_r=58)]),
    20: dict(decor="street_morning", cam=B, actors=[_actor(ZAYD, 620, seed=1.6, arm_l=60, arm_r=50)]),
    21: dict(decor="street_morning", cam=C, actors=[_actor(ADIL, 620, seed=1.1, arm_l=66, arm_r=48)]),
    22: dict(decor="street_morning", cam=D, actors=[_actor(ZAYD, 620, seed=1.8, arm_l=64, arm_r=48)]),
    23: dict(decor="street_morning", cam=E, actors=[_actor(ADIL, 520, seed=1.2, arm_l=68, arm_r=46),
                                                   _actor(ZAYD, 800, flip=True, seed=1.7, arm_l=66, arm_r=48)]),
    24: dict(decor="room", cam=F, actors=[_actor(ADIL, 520, y=1450, seed=1.4, arm_l=62, arm_r=48),
                                         _actor(UMM, 820, y=1450, flip=True, seed=1.1, arm_l=58, arm_r=54)]),
    25: dict(decor="room", cam=A, actors=[_actor(UMM, 620, y=1450, seed=1.9, arm_l=64, arm_r=48)]),
    26: dict(decor="courtyard", cam=B, actors=[_actor(ADIL, 620, seed=1.3, arm_l=30, arm_r=34)]),
    27: dict(decor="courtyard", cam=C, actors=[]),
}


def title_card():
    return street_morning()


def moral_card():
    return courtyard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep49/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
