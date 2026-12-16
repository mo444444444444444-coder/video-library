#!/usr/bin/env python3
"""scenes_ep81.py - «العَمَلُ بِإِتقان» - the stool that broke on the first sit.

The room at home, the lane to the carpenter, and the carpenter's shop (ep36/57).
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning, carpenter
from scenes_ep57 import carpenter_stool, carpenter_planks

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
ABU = dict(kind="man", s=1.44, fig=dict(robe=hx("#5A6472"), vest=hx("#4A3A2A")))
NAJJAR = dict(kind="man", s=1.42, fig=dict(robe=hx("#7A6A4E"), vest=hx("#4A3A2A")))


def home_room():
    """The room where the stool breaks."""
    return room()


def lane():
    """The lane to the carpenter."""
    return street_morning()


def workshop():
    """The carpenter's shop with the stool on the bench."""
    return carpenter_stool()


def workshop_planks():
    """The same shop, planks on the bench."""
    return carpenter_planks()


DECOR = dict(home_room=home_room, lane=lane, workshop=workshop,
             workshop_planks=workshop_planks)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="home_room", cam=A, actors=[_actor(ABU, 630, seed=1.1, arm_l=58, arm_r=46)]),
    2: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=64, arm_r=44)]),
    3: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 650, seed=1.2, arm_l=74, arm_r=46)]),
    4: dict(decor="home_room", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=52, arm_r=42)]),
    5: dict(decor="home_room", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=48, arm_r=40)]),
    6: dict(decor="home_room", cam=F, actors=[_actor(ADIL, 650, seed=1.8, arm_l=40, arm_r=38)]),
    7: dict(decor="home_room", cam=A, actors=[_actor(SALIM, 660, seed=1.2, arm_l=62, arm_r=44)]),
    8: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=56, arm_r=42)]),
    9: dict(decor="lane", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=42)]),
    10: dict(decor="workshop", cam=D, actors=[_actor(NAJJAR, 620, seed=1.7, arm_l=62, arm_r=46)]),
    11: dict(decor="workshop", cam=E, actors=[_actor(NAJJAR, 620, seed=1.2, arm_l=66, arm_r=46)]),
    12: dict(decor="workshop", cam=F, actors=[_actor(NAJJAR, 620, seed=1.8, arm_l=70, arm_r=48)]),
    13: dict(decor="workshop", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=50, arm_r=40)]),
    14: dict(decor="workshop", cam=B, actors=[_actor(NAJJAR, 620, seed=1.6, arm_l=68, arm_r=48)]),
    15: dict(decor="workshop_planks", cam=C, actors=[_actor(NAJJAR, 620, seed=1.2, arm_l=64, arm_r=46)]),
    16: dict(decor="workshop_planks", cam=D, actors=[_actor(NAJJAR, 620, seed=1.7, arm_l=72, arm_r=48)]),
    17: dict(decor="workshop_planks", cam=E, actors=[_actor(NAJJAR, 620, seed=1.1, arm_l=66, arm_r=46)]),
    18: dict(decor="workshop_planks", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=70, arm_r=46)]),
    19: dict(decor="workshop_planks", cam=A, actors=[_actor(ADIL, 650, seed=1.2, arm_l=74, arm_r=46)]),
    20: dict(decor="workshop", cam=B, actors=[_actor(NAJJAR, 620, seed=1.6, arm_l=60, arm_r=46)]),
    21: dict(decor="workshop", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=44, arm_r=40)]),
    22: dict(decor="workshop", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=48, arm_r=40)]),
    23: dict(decor="workshop", cam=E, actors=[_actor(NAJJAR, 620, seed=1.2, arm_l=64, arm_r=46)]),
    24: dict(decor="lane", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=62, arm_r=44)]),
    25: dict(decor="home_room", cam=A, actors=[_actor(ABU, 630, seed=1.1, arm_l=58, arm_r=46)]),
    26: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=56, arm_r=42)]),
    27: dict(decor="home_room", cam=C, actors=[_actor(ABU, 620, seed=1.2, arm_l=62, arm_r=46)]),
}


def title_card():
    return workshop()


def moral_card():
    return workshop()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep81/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
