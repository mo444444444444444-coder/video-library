#!/usr/bin/env python3
"""scenes_ep98.py - «الكُرَةُ مَعًا» - the ball his little brother wanted to play with.

The room at home, the yard, and the yard with the cat at dusk.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep50 import courtyard_cat

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
AKH = dict(kind="boy", s=1.06, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))


def home_room():
    """The room at home."""
    return room()


def yard():
    """The yard where they play."""
    return courtyard()


def cat_yard():
    """The yard with the cat."""
    return courtyard_cat()


DECOR = dict(home_room=home_room, yard=yard, cat_yard=cat_yard)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="home_room", cam=A, actors=[_actor(AKH, 660, seed=1.1, arm_l=56, arm_r=42)]),
    2: dict(decor="home_room", cam=B, actors=[_actor(AKH, 660, seed=1.6, arm_l=62, arm_r=44)]),
    3: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=52, arm_r=40)]),
    4: dict(decor="home_room", cam=D, actors=[_actor(AKH, 660, seed=1.7, arm_l=44, arm_r=36)]),
    5: dict(decor="home_room", cam=E, actors=[_actor(UMM, 640, seed=1.1, arm_l=58, arm_r=42)]),
    6: dict(decor="home_room", cam=F, actors=[_actor(UMM, 640, seed=1.8, arm_l=60, arm_r=44)]),
    7: dict(decor="home_room", cam=A, actors=[_actor(AKH, 660, seed=1.2, arm_l=46, arm_r=38)]),
    8: dict(decor="home_room", cam=B, actors=[_actor(UMM, 640, seed=1.6, arm_l=62, arm_r=46)]),
    9: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=50, arm_r=40)]),
    10: dict(decor="home_room", cam=D, actors=[_actor(UMM, 640, seed=1.7, arm_l=60, arm_r=44)]),
    11: dict(decor="yard", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=64, arm_r=44)]),
    12: dict(decor="yard", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=68, arm_r=46)]),
    13: dict(decor="yard", cam=A, actors=[_actor(AKH, 660, seed=1.1, arm_l=72, arm_r=48)]),
    14: dict(decor="yard", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=70, arm_r=46)]),
    15: dict(decor="yard", cam=C, actors=[_actor(AKH, 660, seed=1.2, arm_l=66, arm_r=44)]),
    16: dict(decor="yard", cam=D, actors=[_actor(AKH, 660, seed=1.7, arm_l=48, arm_r=38)]),
    17: dict(decor="yard", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=42)]),
    18: dict(decor="yard", cam=F, actors=[_actor(AKH, 660, seed=1.8, arm_l=70, arm_r=46)]),
    19: dict(decor="yard", cam=A, actors=[_actor(AKH, 660, seed=1.2, arm_l=66, arm_r=44)]),
    20: dict(decor="yard", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=62, arm_r=44)]),
    21: dict(decor="cat_yard", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=56, arm_r=42)]),
    22: dict(decor="cat_yard", cam=D, actors=[_actor(AKH, 660, seed=1.7, arm_l=58, arm_r=42)]),
    23: dict(decor="cat_yard", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=60, arm_r=44)]),
    24: dict(decor="cat_yard", cam=F, actors=[_actor(UMM, 640, seed=1.8, arm_l=62, arm_r=46)]),
    25: dict(decor="cat_yard", cam=A, actors=[_actor(AKH, 660, seed=1.1, arm_l=64, arm_r=44)]),
    26: dict(decor="yard", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=66, arm_r=46)]),
    27: dict(decor="yard", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
}


def title_card():
    return yard()


def moral_card():
    return cat_yard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep98/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
