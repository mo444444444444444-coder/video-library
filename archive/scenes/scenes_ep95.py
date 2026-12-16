#!/usr/bin/env python3
"""scenes_ep95.py - «نَحنُ مَعًا» - the stone three boys moved.

The classroom, the school yard with the big stone, and the yard at dusk.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep55 import room_table
from scenes_ep56 import courtyard_stone

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
WALAD = dict(kind="boy", s=1.16, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
MUD = dict(kind="man", s=1.46, fig=dict(robe=hx("#4E5A6E"), vest=hx("#3A2E24")))


def classroom():
    """The classroom."""
    return room_table()


def school_yard():
    """The school yard."""
    return courtyard()


def stone_yard():
    """The yard with the big stone."""
    return courtyard_stone()


DECOR = dict(classroom=classroom, school_yard=school_yard, stone_yard=stone_yard)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="classroom", cam=A, actors=[_actor(MUD, 620, seed=1.1, arm_l=64, arm_r=46)]),
    2: dict(decor="classroom", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=70, arm_r=46)]),
    3: dict(decor="stone_yard", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=60, arm_r=44)]),
    4: dict(decor="stone_yard", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=72, arm_r=48)]),
    5: dict(decor="stone_yard", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=74, arm_r=46)]),
    6: dict(decor="stone_yard", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=52, arm_r=40)]),
    7: dict(decor="stone_yard", cam=A, actors=[_actor(SALIM, 660, seed=1.2, arm_l=60, arm_r=44)]),
    8: dict(decor="stone_yard", cam=B, actors=[_actor(ADIL, 640, seed=1.6, arm_l=70, arm_r=46)]),
    9: dict(decor="stone_yard", cam=C, actors=[_actor(ADIL, 640, seed=1.1, arm_l=68, arm_r=46)]),
    10: dict(decor="stone_yard", cam=D, actors=[_actor(WALAD, 660, seed=1.8, arm_l=62, arm_r=44)]),
    11: dict(decor="stone_yard", cam=E, actors=[_actor(ADIL, 640, seed=1.2, arm_l=66, arm_r=44)]),
    12: dict(decor="stone_yard", cam=F, actors=[_actor(ADIL, 660, seed=1.7, arm_l=58, arm_r=42)]),
    13: dict(decor="stone_yard", cam=A, actors=[_actor(SALIM, 660, seed=1.1, arm_l=62, arm_r=44)]),
    14: dict(decor="stone_yard", cam=B, actors=[_actor(WALAD, 660, seed=1.6, arm_l=70, arm_r=46)]),
    15: dict(decor="stone_yard", cam=C, actors=[_actor(ADIL, 640, seed=1.2, arm_l=60, arm_r=44)]),
    16: dict(decor="stone_yard", cam=D, actors=[_actor(MUD, 620, seed=1.8, arm_l=62, arm_r=46)]),
    17: dict(decor="stone_yard", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=56, arm_r=42)]),
    18: dict(decor="stone_yard", cam=F, actors=[_actor(MUD, 620, seed=1.7, arm_l=64, arm_r=46)]),
    19: dict(decor="classroom", cam=A, actors=[_actor(MUD, 620, seed=1.2, arm_l=62, arm_r=46)]),
    20: dict(decor="classroom", cam=B, actors=[_actor(MUD, 620, seed=1.6, arm_l=64, arm_r=46)]),
    21: dict(decor="classroom", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=66, arm_r=44)]),
    22: dict(decor="classroom", cam=D, actors=[_actor(SALIM, 660, seed=1.8, arm_l=60, arm_r=44)]),
    23: dict(decor="classroom", cam=E, actors=[_actor(WALAD, 660, seed=1.2, arm_l=58, arm_r=42)]),
    24: dict(decor="classroom", cam=F, actors=[_actor(MUD, 620, seed=1.7, arm_l=62, arm_r=44)]),
    25: dict(decor="classroom", cam=A, actors=[_actor(MUD, 620, seed=1.1, arm_l=64, arm_r=46)]),
    26: dict(decor="school_yard", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=56, arm_r=42)]),
    27: dict(decor="school_yard", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
}


def title_card():
    return classroom()


def moral_card():
    return school_yard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep95/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
