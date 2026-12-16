#!/usr/bin/env python3
"""scenes_ep77.py - «بِرُّ الوالِدَين» - the day Adil carried the water for his mother.

The room, the kitchen table, and the courtyard outside. All approved decors.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep55 import room_table

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
ABU = dict(kind="man", s=1.44, fig=dict(robe=hx("#5A6472"), vest=hx("#4A3A2A")))


def home_room():
    """The room where the mother works."""
    return room()


def kitchen():
    """The kitchen table with the tea."""
    return room_table()


def yard():
    """The courtyard Adil went out to."""
    return courtyard()


DECOR = dict(home_room=home_room, kitchen=kitchen, yard=yard)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="home_room", cam=A, actors=[_actor(UMM, 630, seed=1.1, arm_l=62, arm_r=46)]),
    2: dict(decor="home_room", cam=B, actors=[_actor(UMM, 620, seed=1.6, arm_l=50, arm_r=42)]),
    3: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=54, arm_r=42)]),
    4: dict(decor="yard", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=74, arm_r=48)]),
    5: dict(decor="kitchen", cam=E, actors=[]),
    6: dict(decor="kitchen", cam=F, actors=[]),
    7: dict(decor="yard", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=42, arm_r=40)]),
    8: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.8, arm_l=56, arm_r=42)]),
    9: dict(decor="kitchen", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=70, arm_r=46)]),
    10: dict(decor="kitchen", cam=D, actors=[_actor(ADIL, 650, seed=1.6, arm_l=64, arm_r=44)]),
    11: dict(decor="kitchen", cam=E, actors=[_actor(UMM, 630, seed=1.1, arm_l=52, arm_r=42)]),
    12: dict(decor="kitchen", cam=F, actors=[_actor(ADIL, 660, seed=1.7, arm_l=58, arm_r=42)]),
    13: dict(decor="kitchen", cam=A, actors=[_actor(UMM, 620, seed=1.2, arm_l=60, arm_r=44)]),
    14: dict(decor="kitchen", cam=B, actors=[_actor(ADIL, 660, seed=1.9, arm_l=62, arm_r=44)]),
    15: dict(decor="home_room", cam=C, actors=[_actor(UMM, 630, seed=1.1, arm_l=44, arm_r=40)]),
    16: dict(decor="kitchen", cam=D, actors=[_actor(ADIL, 660, seed=1.5, arm_l=72, arm_r=46)]),
    17: dict(decor="kitchen", cam=E, actors=[_actor(UMM, 620, seed=1.8, arm_l=58, arm_r=44)]),
    18: dict(decor="home_room", cam=F, actors=[_actor(ABU, 630, seed=1.2, arm_l=56, arm_r=44)]),
    19: dict(decor="home_room", cam=A, actors=[_actor(ABU, 620, seed=1.7, arm_l=60, arm_r=46)]),
    20: dict(decor="home_room", cam=B, actors=[_actor(UMM, 630, seed=1.1, arm_l=62, arm_r=46)]),
    21: dict(decor="home_room", cam=C, actors=[_actor(ABU, 620, seed=1.9, arm_l=64, arm_r=48)]),
    22: dict(decor="home_room", cam=D, actors=[_actor(ADIL, 660, seed=1.2, arm_l=54, arm_r=42)]),
    23: dict(decor="home_room", cam=E, actors=[_actor(ABU, 620, seed=1.6, arm_l=66, arm_r=48)]),
    24: dict(decor="kitchen", cam=F, actors=[_actor(UMM, 630, seed=1.1, arm_l=58, arm_r=44),
                                             _actor(ADIL, 830, seed=1.7, arm_l=50, arm_r=40)]),
    25: dict(decor="kitchen", cam=A, actors=[_actor(ADIL, 660, seed=1.3, arm_l=64, arm_r=44)]),
    26: dict(decor="kitchen", cam=B, actors=[_actor(UMM, 620, seed=1.8, arm_l=60, arm_r=46)]),
    27: dict(decor="kitchen", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=72, arm_r=46)]),
}


def title_card():
    return home_room()


def moral_card():
    return kitchen()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep77/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
