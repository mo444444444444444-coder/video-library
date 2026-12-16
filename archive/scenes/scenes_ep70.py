#!/usr/bin/env python3
"""scenes_ep70.py - «الصِّدقُ مَعَ الجار» - the seedlings nobody watered.

The neighbour's yard, the home courtyard, Adil's room at night, the walk to the
neighbour's door, and the field where the new seedlings go in. All approved decors,
so the village stays the same.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room, field_edge
from scenes_ep27 import yard_a, yard_b
from scenes_ep36 import street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
JAR = dict(kind="man", s=1.42, fig=dict(age="elder", robe=hx("#8A7A5E"), vest=hx("#5A4A32")))
ABU = dict(kind="man", s=1.44, fig=dict(robe=hx("#5A6472"), vest=hx("#4A3A2A")))


def yard_neighbour():
    """The neighbour's yard, where the seedlings stand."""
    return yard_a()


def yard_neighbour_b():
    """The same yard seen from the other side."""
    return yard_b()


def courtyard_home():
    """Adil's own courtyard."""
    return courtyard()


def room_night():
    """Adil's room with the lantern burning."""
    return room()


def street_walk():
    """The lane to the neighbour's door in the morning."""
    return street_morning()


def field():
    """The field edge where the new seedlings go in."""
    return field_edge()


DECOR = dict(yard_neighbour=yard_neighbour, yard_neighbour_b=yard_neighbour_b,
             courtyard_home=courtyard_home, room_night=room_night,
             street_walk=street_walk, field=field)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="yard_neighbour", cam=A, actors=[_actor(JAR, 600, seed=1.1, arm_l=58, arm_r=48),
                                                   _actor(ADIL, 800, seed=1.6, arm_l=44, arm_r=40)]),
    2: dict(decor="yard_neighbour", cam=B, actors=[_actor(JAR, 640, seed=1.2, arm_l=64, arm_r=48)]),
    3: dict(decor="yard_neighbour", cam=C, actors=[_actor(ADIL, 660, seed=1.5, arm_l=60, arm_r=44)]),
    4: dict(decor="street_walk", cam=D, actors=[_actor(JAR, 620, seed=1.9, arm_l=52, arm_r=44)]),
    5: dict(decor="courtyard_home", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=74, arm_r=48),
                                                   _actor(SALIM, 840, seed=1.7, arm_l=60, arm_r=46)]),
    6: dict(decor="courtyard_home", cam=F, actors=[_actor(SALIM, 640, seed=1.2, arm_l=62, arm_r=46)]),
    7: dict(decor="courtyard_home", cam=A, actors=[_actor(ADIL, 660, seed=1.8, arm_l=44, arm_r=40)]),
    8: dict(decor="field", cam=B, actors=[]),
    9: dict(decor="yard_neighbour", cam=C, actors=[_actor(JAR, 640, seed=1.3, arm_l=54, arm_r=44)]),
    10: dict(decor="yard_neighbour", cam=D, actors=[_actor(JAR, 630, seed=1.9, arm_l=62, arm_r=48)]),
    11: dict(decor="yard_neighbour", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=44)]),
    12: dict(decor="yard_neighbour_b", cam=F, actors=[_actor(JAR, 640, seed=1.6, arm_l=46, arm_r=42)]),
    13: dict(decor="yard_neighbour_b", cam=A, actors=[_actor(JAR, 630, seed=1.1, arm_l=58, arm_r=46)]),
    14: dict(decor="yard_neighbour_b", cam=B, actors=[_actor(ADIL, 660, seed=1.7, arm_l=40, arm_r=38)]),
    15: dict(decor="room_night", cam=C, actors=[_actor(ADIL, 640, seed=1.2, arm_l=42, arm_r=40)]),
    16: dict(decor="room_night", cam=D, actors=[_actor(ADIL, 650, seed=1.6, arm_l=46, arm_r=42)]),
    17: dict(decor="room_night", cam=E, actors=[_actor(ADIL, 640, seed=1.1, arm_l=50, arm_r=42)]),
    18: dict(decor="street_walk", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=52, arm_r=42)]),
    19: dict(decor="yard_neighbour", cam=A, actors=[_actor(ADIL, 660, seed=1.3, arm_l=58, arm_r=44)]),
    20: dict(decor="yard_neighbour", cam=B, actors=[_actor(ADIL, 650, seed=1.9, arm_l=66, arm_r=46)]),
    21: dict(decor="yard_neighbour", cam=C, actors=[_actor(JAR, 630, seed=1.2, arm_l=46, arm_r=42)]),
    22: dict(decor="yard_neighbour", cam=D, actors=[_actor(JAR, 620, seed=1.6, arm_l=64, arm_r=48)]),
    23: dict(decor="field", cam=E, actors=[_actor(JAR, 620, seed=1.1, arm_l=66, arm_r=48)]),
    24: dict(decor="field", cam=F, actors=[_actor(ADIL, 680, seed=1.7, arm_l=74, arm_r=46)]),
    25: dict(decor="field", cam=A, actors=[_actor(JAR, 620, seed=1.3, arm_l=58, arm_r=46)]),
    26: dict(decor="field", cam=B, actors=[_actor(ADIL, 670, seed=1.9, arm_l=62, arm_r=44)]),
    27: dict(decor="field", cam=C, actors=[_actor(JAR, 630, seed=1.2, arm_l=64, arm_r=48)]),
}


def title_card():
    return yard_neighbour()


def moral_card():
    return field()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep70/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
