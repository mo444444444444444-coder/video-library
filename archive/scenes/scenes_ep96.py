#!/usr/bin/env python3
"""scenes_ep96.py - «سَطحُ جارِنا» - the hole in the neighbour's roof.

The room at home, the lane, the workshop planks, and the neighbour's door.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning, mosque_door
from scenes_ep57 import carpenter_planks

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))
JAR = dict(kind="man", s=1.40, fig=dict(age="elder", robe=hx("#7E7460"), vest=hx("#4A3A2A")))


def home_room():
    """The room at home."""
    return room()


def lane():
    """The lane."""
    return street_morning()


def planks():
    """The workshop with the planks."""
    return carpenter_planks()


def door():
    """The neighbour's door."""
    return mosque_door()


DECOR = dict(home_room=home_room, lane=lane, planks=planks, door=door)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=56, arm_r=42)]),
    2: dict(decor="home_room", cam=B, actors=[_actor(JADD, 620, seed=1.6, arm_l=62, arm_r=46)]),
    3: dict(decor="lane", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    4: dict(decor="door", cam=D, actors=[_actor(JAR, 620, seed=1.7, arm_l=60, arm_r=44)]),
    5: dict(decor="door", cam=E, actors=[_actor(JADD, 620, seed=1.1, arm_l=64, arm_r=46)]),
    6: dict(decor="planks", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=66, arm_r=46)]),
    7: dict(decor="planks", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    8: dict(decor="planks", cam=B, actors=[_actor(JAR, 620, seed=1.6, arm_l=60, arm_r=44)]),
    9: dict(decor="planks", cam=C, actors=[_actor(JADD, 620, seed=1.1, arm_l=70, arm_r=46)]),
    10: dict(decor="planks", cam=D, actors=[_actor(ADIL, 660, seed=1.8, arm_l=72, arm_r=48)]),
    11: dict(decor="planks", cam=E, actors=[_actor(JADD, 620, seed=1.2, arm_l=68, arm_r=46)]),
    12: dict(decor="lane", cam=F, actors=[_actor(ADIL, 660, seed=1.7, arm_l=62, arm_r=44)]),
    13: dict(decor="planks", cam=A, actors=[_actor(JADD, 620, seed=1.1, arm_l=66, arm_r=46)]),
    14: dict(decor="planks", cam=B, actors=[_actor(JAR, 620, seed=1.6, arm_l=58, arm_r=42)]),
    15: dict(decor="planks", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=60, arm_r=44)]),
    16: dict(decor="lane", cam=D, actors=[_actor(ADIL, 660, seed=1.8, arm_l=54, arm_r=40)]),
    17: dict(decor="home_room", cam=E, actors=[_actor(JAR, 620, seed=1.1, arm_l=58, arm_r=42)]),
    18: dict(decor="home_room", cam=F, actors=[_actor(JAR, 620, seed=1.7, arm_l=62, arm_r=46)]),
    19: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=68, arm_r=46)]),
    20: dict(decor="home_room", cam=B, actors=[_actor(JAR, 620, seed=1.6, arm_l=60, arm_r=44)]),
    21: dict(decor="home_room", cam=C, actors=[_actor(JAR, 620, seed=1.1, arm_l=62, arm_r=46)]),
    22: dict(decor="home_room", cam=D, actors=[_actor(JADD, 620, seed=1.8, arm_l=64, arm_r=46)]),
    23: dict(decor="lane", cam=E, actors=[_actor(JAR, 620, seed=1.2, arm_l=58, arm_r=42)]),
    24: dict(decor="lane", cam=F, actors=[_actor(ADIL, 660, seed=1.7, arm_l=54, arm_r=40)]),
    25: dict(decor="lane", cam=A, actors=[_actor(JAR, 620, seed=1.1, arm_l=60, arm_r=44)]),
    26: dict(decor="planks", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=56, arm_r=42)]),
    27: dict(decor="planks", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
}


def title_card():
    return planks()


def moral_card():
    return planks()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep96/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
