#!/usr/bin/env python3
"""scenes_ep71.py - «الحِفاظُ عَلى الوَقتِ في المَدرَسَة» - the boy who left it all
to the last half hour.

Home room, the lane, the school yard and the classroom, all from approved decors
(the series keeps the school as the village yard, as ep48 did).
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning
from scenes_ep55 import room_table

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
MUD = dict(kind="man", s=1.46, fig=dict(robe=hx("#4E5A6E"), vest=hx("#3A2E24")))


def home_room():
    """Adil's room in the morning and again at night."""
    return room()


def lane():
    """The lane to the school."""
    return street_morning()


def school_yard():
    """The school yard."""
    return courtyard()


def classroom():
    """The classroom, with the master's table."""
    return room_table()


DECOR = dict(home_room=home_room, lane=lane, school_yard=school_yard, classroom=classroom)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="home_room", cam=A, actors=[_actor(UMM, 640, seed=1.1, arm_l=62, arm_r=48)]),
    2: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=48, arm_r=42)]),
    3: dict(decor="school_yard", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=74, arm_r=48)]),
    4: dict(decor="home_room", cam=D, actors=[_actor(ADIL, 650, seed=1.7, arm_l=44, arm_r=40)]),
    5: dict(decor="home_room", cam=E, actors=[_actor(ADIL, 640, seed=1.1, arm_l=52, arm_r=42)]),
    6: dict(decor="home_room", cam=F, actors=[_actor(UMM, 640, seed=1.8, arm_l=64, arm_r=48)]),
    7: dict(decor="lane", cam=A, actors=[_actor(ADIL, 660, seed=1.3, arm_l=78, arm_r=52)]),
    8: dict(decor="school_yard", cam=B, actors=[_actor(ADIL, 660, seed=1.9, arm_l=40, arm_r=38)]),
    9: dict(decor="school_yard", cam=C, actors=[_actor(MUD, 630, seed=1.2, arm_l=58, arm_r=48)]),
    10: dict(decor="school_yard", cam=D, actors=[_actor(ADIL, 660, seed=1.6, arm_l=54, arm_r=42)]),
    11: dict(decor="school_yard", cam=E, actors=[_actor(MUD, 630, seed=1.1, arm_l=64, arm_r=48)]),
    12: dict(decor="classroom", cam=F, actors=[_actor(ADIL, 660, seed=1.7, arm_l=40, arm_r=38)]),
    13: dict(decor="school_yard", cam=A, actors=[_actor(SALIM, 660, seed=1.2, arm_l=58, arm_r=44)]),
    14: dict(decor="school_yard", cam=B, actors=[_actor(ADIL, 650, seed=1.8, arm_l=40, arm_r=38)]),
    15: dict(decor="classroom", cam=C, actors=[_actor(MUD, 620, seed=1.3, arm_l=66, arm_r=50)]),
    16: dict(decor="classroom", cam=D, actors=[_actor(MUD, 620, seed=1.9, arm_l=70, arm_r=50)]),
    17: dict(decor="classroom", cam=E, actors=[_actor(ADIL, 680, seed=1.1, arm_l=76, arm_r=44)]),
    18: dict(decor="home_room", cam=F, actors=[_actor(ADIL, 660, seed=1.5, arm_l=66, arm_r=44)]),
    19: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 650, seed=1.9, arm_l=58, arm_r=42)]),
    20: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 640, seed=1.2, arm_l=44, arm_r=40)]),
    21: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 660, seed=1.6, arm_l=52, arm_r=42)]),
    22: dict(decor="lane", cam=D, actors=[_actor(ADIL, 670, seed=1.1, arm_l=56, arm_r=44)]),
    23: dict(decor="school_yard", cam=E, actors=[_actor(MUD, 630, seed=1.7, arm_l=60, arm_r=48)]),
    24: dict(decor="school_yard", cam=F, actors=[_actor(ADIL, 660, seed=1.2, arm_l=62, arm_r=44)]),
    25: dict(decor="school_yard", cam=A, actors=[_actor(ADIL, 650, seed=1.8, arm_l=58, arm_r=44),
                                                  _actor(SALIM, 830, seed=1.3, arm_l=52, arm_r=42)]),
    26: dict(decor="classroom", cam=B, actors=[_actor(MUD, 620, seed=1.1, arm_l=64, arm_r=48)]),
    27: dict(decor="classroom", cam=C, actors=[_actor(ADIL, 680, seed=1.6, arm_l=70, arm_r=44)]),
}


def title_card():
    return school_yard()


def moral_card():
    return classroom()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep71/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
