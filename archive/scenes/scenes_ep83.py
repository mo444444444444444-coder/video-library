#!/usr/bin/env python3
"""scenes_ep83.py - «الاِجتِهادُ في الطَّلَب» - ten tries at one word.

The classroom (ep55 room_table), the room at home where he practises, and the lane.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning
from scenes_ep55 import room_table

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
MUD = dict(kind="man", s=1.46, fig=dict(robe=hx("#4E5A6E"), vest=hx("#3A2E24")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))


def classroom():
    """The classroom."""
    return room_table()


def home_room():
    """The room with the desk where he practises."""
    return room()


def lane():
    """The lane to school."""
    return street_morning()


def yard():
    """The courtyard at dusk."""
    return courtyard()


DECOR = dict(classroom=classroom, home_room=home_room, lane=lane, yard=yard)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="classroom", cam=A, actors=[_actor(MUD, 620, seed=1.1, arm_l=62, arm_r=46)]),
    2: dict(decor="classroom", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=68, arm_r=44)]),
    3: dict(decor="classroom", cam=C, actors=[_actor(ADIL, 650, seed=1.2, arm_l=44, arm_r=40)]),
    4: dict(decor="classroom", cam=D, actors=[_actor(MUD, 620, seed=1.7, arm_l=60, arm_r=46)]),
    5: dict(decor="classroom", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=48, arm_r=40)]),
    6: dict(decor="classroom", cam=F, actors=[_actor(MUD, 620, seed=1.8, arm_l=66, arm_r=48)]),
    7: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=70, arm_r=44)]),
    8: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 650, seed=1.6, arm_l=74, arm_r=46)]),
    9: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=72, arm_r=46)]),
    10: dict(decor="home_room", cam=D, actors=[_actor(ADIL, 650, seed=1.8, arm_l=76, arm_r=46)]),
    11: dict(decor="home_room", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=48, arm_r=40)]),
    12: dict(decor="lane", cam=F, actors=[_actor(ADIL, 660, seed=1.6, arm_l=56, arm_r=42)]),
    13: dict(decor="classroom", cam=A, actors=[_actor(MUD, 620, seed=1.1, arm_l=62, arm_r=46)]),
    14: dict(decor="classroom", cam=B, actors=[_actor(ADIL, 660, seed=1.7, arm_l=72, arm_r=46)]),
    15: dict(decor="classroom", cam=C, actors=[_actor(MUD, 620, seed=1.2, arm_l=58, arm_r=44)]),
    16: dict(decor="classroom", cam=D, actors=[_actor(MUD, 620, seed=1.8, arm_l=66, arm_r=46)]),
    17: dict(decor="classroom", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=54, arm_r=42)]),
    18: dict(decor="classroom", cam=F, actors=[_actor(MUD, 620, seed=1.6, arm_l=64, arm_r=46)]),
    19: dict(decor="classroom", cam=A, actors=[_actor(SALIM, 660, seed=1.2, arm_l=56, arm_r=42)]),
    20: dict(decor="classroom", cam=B, actors=[_actor(ADIL, 650, seed=1.7, arm_l=62, arm_r=44)]),
    21: dict(decor="classroom", cam=C, actors=[_actor(SALIM, 660, seed=1.1, arm_l=54, arm_r=42)]),
    22: dict(decor="classroom", cam=D, actors=[_actor(SALIM, 650, seed=1.8, arm_l=68, arm_r=44)]),
    23: dict(decor="classroom", cam=E, actors=[_actor(MUD, 620, seed=1.2, arm_l=66, arm_r=46)]),
    24: dict(decor="yard", cam=F, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=42)]),
    25: dict(decor="yard", cam=A, actors=[_actor(JADD, 620, seed=1.1, arm_l=62, arm_r=46)]),
    26: dict(decor="yard", cam=B, actors=[_actor(ADIL, 660, seed=1.7, arm_l=66, arm_r=44)]),
    27: dict(decor="yard", cam=C, actors=[_actor(JADD, 620, seed=1.2, arm_l=64, arm_r=46)]),
}


def title_card():
    return classroom()


def moral_card():
    return classroom()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep83/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
