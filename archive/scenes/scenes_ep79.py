#!/usr/bin/env python3
"""scenes_ep79.py - «النَّظافَةُ مِنَ الإيمان» - the hands that went to the table unwashed.

The room where the meal is laid, the kitchen table, and the courtyard that has to be
swept. All approved decors.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep55 import room_table

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))


def home_room():
    """The room where the meal is laid."""
    return room()


def kitchen():
    """The kitchen table."""
    return room_table()


def yard():
    """The courtyard that has to be swept."""
    return courtyard()


DECOR = dict(home_room=home_room, kitchen=kitchen, yard=yard)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="yard", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=74, arm_r=48)]),
    2: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=44, arm_r=40)]),
    3: dict(decor="home_room", cam=C, actors=[_actor(UMM, 630, seed=1.2, arm_l=58, arm_r=44)]),
    4: dict(decor="home_room", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=52, arm_r=42)]),
    5: dict(decor="home_room", cam=E, actors=[_actor(UMM, 620, seed=1.1, arm_l=46, arm_r=40)]),
    6: dict(decor="home_room", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=40, arm_r=38)]),
    7: dict(decor="home_room", cam=A, actors=[_actor(JADD, 620, seed=1.2, arm_l=60, arm_r=46)]),
    8: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=54, arm_r=42)]),
    9: dict(decor="home_room", cam=C, actors=[_actor(JADD, 620, seed=1.1, arm_l=64, arm_r=48)]),
    10: dict(decor="yard", cam=D, actors=[_actor(JADD, 620, seed=1.7, arm_l=66, arm_r=48)]),
    11: dict(decor="yard", cam=E, actors=[_actor(JADD, 620, seed=1.2, arm_l=70, arm_r=48)]),
    12: dict(decor="yard", cam=F, actors=[]),
    13: dict(decor="yard", cam=A, actors=[_actor(ADIL, 660, seed=1.9, arm_l=48, arm_r=40)]),
    14: dict(decor="yard", cam=B, actors=[_actor(JADD, 620, seed=1.1, arm_l=68, arm_r=48)]),
    15: dict(decor="yard", cam=C, actors=[_actor(ADIL, 660, seed=1.5, arm_l=66, arm_r=44)]),
    16: dict(decor="yard", cam=D, actors=[_actor(ADIL, 650, seed=1.2, arm_l=72, arm_r=46)]),
    17: dict(decor="yard", cam=E, actors=[_actor(ADIL, 660, seed=1.8, arm_l=68, arm_r=44)]),
    18: dict(decor="yard", cam=F, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=42)]),
    19: dict(decor="yard", cam=A, actors=[_actor(JADD, 620, seed=1.6, arm_l=64, arm_r=46)]),
    20: dict(decor="yard", cam=B, actors=[_actor(SALIM, 660, seed=1.2, arm_l=54, arm_r=42)]),
    21: dict(decor="yard", cam=C, actors=[_actor(SALIM, 650, seed=1.7, arm_l=48, arm_r=40)]),
    22: dict(decor="yard", cam=D, actors=[_actor(ADIL, 660, seed=1.1, arm_l=60, arm_r=42)]),
    23: dict(decor="yard", cam=E, actors=[_actor(SALIM, 660, seed=1.9, arm_l=62, arm_r=44)]),
    24: dict(decor="kitchen", cam=F, actors=[_actor(UMM, 630, seed=1.2, arm_l=58, arm_r=44)]),
    25: dict(decor="kitchen", cam=A, actors=[_actor(ADIL, 660, seed=1.6, arm_l=62, arm_r=44)]),
    26: dict(decor="kitchen", cam=B, actors=[_actor(UMM, 620, seed=1.1, arm_l=60, arm_r=46)]),
    27: dict(decor="kitchen", cam=C, actors=[_actor(ADIL, 660, seed=1.8, arm_l=66, arm_r=44)]),
}


def title_card():
    return yard()


def moral_card():
    return yard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep79/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
