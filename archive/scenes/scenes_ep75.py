#!/usr/bin/env python3
"""scenes_ep75.py - «تَقَديمُ العَونِ لِلجار» - ten sacks of wheat before the rain.

The neighbour's courtyard with the wheat, the lane, and the bakery at the end.
All approved decors.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep36 import street_morning, bakery

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
JAR = dict(kind="man", s=1.42, fig=dict(robe=hx("#8C7A5A"), vest=hx("#5A4A32")))
BAKKAL = dict(kind="man", s=1.40, fig=dict(robe=hx("#8C7A5A"), vest=hx("#5A4A32")))


def neighbour_yard():
    """The neighbour's courtyard with the wheat sacks."""
    return courtyard()


def lane():
    """The lane between the two houses."""
    return street_morning()


def the_bakery():
    """The bakery where the bread comes from."""
    return bakery()


DECOR = dict(neighbour_yard=neighbour_yard, lane=lane, the_bakery=the_bakery)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="neighbour_yard", cam=A, actors=[_actor(JAR, 630, seed=1.1, arm_l=54, arm_r=44)]),
    2: dict(decor="neighbour_yard", cam=B, actors=[_actor(JAR, 620, seed=1.6, arm_l=62, arm_r=46)]),
    3: dict(decor="neighbour_yard", cam=C, actors=[_actor(JAR, 630, seed=1.2, arm_l=48, arm_r=42)]),
    4: dict(decor="lane", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=52, arm_r=42),
                                         _actor(SALIM, 840, seed=1.1, arm_l=48, arm_r=40)]),
    5: dict(decor="lane", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    6: dict(decor="neighbour_yard", cam=F, actors=[_actor(JAR, 620, seed=1.8, arm_l=66, arm_r=48)]),
    7: dict(decor="neighbour_yard", cam=A, actors=[_actor(SALIM, 660, seed=1.2, arm_l=62, arm_r=44)]),
    8: dict(decor="neighbour_yard", cam=B, actors=[_actor(ADIL, 660, seed=1.5, arm_l=72, arm_r=46)]),
    9: dict(decor="neighbour_yard", cam=C, actors=[_actor(SALIM, 650, seed=1.9, arm_l=70, arm_r=46)]),
    10: dict(decor="neighbour_yard", cam=D, actors=[_actor(SALIM, 660, seed=1.1, arm_l=64, arm_r=44)]),
    11: dict(decor="neighbour_yard", cam=E, actors=[_actor(ADIL, 660, seed=1.6, arm_l=50, arm_r=42)]),
    12: dict(decor="neighbour_yard", cam=F, actors=[]),
    13: dict(decor="neighbour_yard", cam=A, actors=[_actor(JAR, 620, seed=1.2, arm_l=68, arm_r=48)]),
    14: dict(decor="neighbour_yard", cam=B, actors=[_actor(ADIL, 660, seed=1.7, arm_l=74, arm_r=46),
                                                    _actor(SALIM, 840, seed=1.3, arm_l=72, arm_r=46)]),
    15: dict(decor="neighbour_yard", cam=C, actors=[]),
    16: dict(decor="neighbour_yard", cam=D, actors=[_actor(JAR, 630, seed=1.9, arm_l=58, arm_r=44)]),
    17: dict(decor="neighbour_yard", cam=E, actors=[_actor(JAR, 620, seed=1.1, arm_l=64, arm_r=46)]),
    18: dict(decor="neighbour_yard", cam=F, actors=[_actor(ADIL, 660, seed=1.5, arm_l=44, arm_r=40)]),
    19: dict(decor="neighbour_yard", cam=A, actors=[_actor(JAR, 620, seed=1.8, arm_l=60, arm_r=46)]),
    20: dict(decor="neighbour_yard", cam=B, actors=[_actor(ADIL, 660, seed=1.2, arm_l=46, arm_r=40)]),
    21: dict(decor="neighbour_yard", cam=C, actors=[_actor(JAR, 620, seed=1.6, arm_l=66, arm_r=48)]),
    22: dict(decor="neighbour_yard", cam=D, actors=[]),
    23: dict(decor="neighbour_yard", cam=E, actors=[_actor(JAR, 630, seed=1.1, arm_l=62, arm_r=44)]),
    24: dict(decor="lane", cam=F, actors=[_actor(JAR, 620, seed=1.9, arm_l=56, arm_r=42),
                                         _actor(ADIL, 830, seed=1.3, arm_l=50, arm_r=40)]),
    25: dict(decor="the_bakery", cam=A, actors=[_actor(BAKKAL, 620, seed=1.2, arm_l=66, arm_r=48)]),
    26: dict(decor="the_bakery", cam=B, actors=[_actor(JAR, 630, seed=1.7, arm_l=70, arm_r=46)]),
    27: dict(decor="the_bakery", cam=C, actors=[_actor(ADIL, 670, seed=1.1, arm_l=64, arm_r=44)]),
}


def title_card():
    return neighbour_yard()


def moral_card():
    return the_bakery()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep75/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
