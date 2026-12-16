#!/usr/bin/env python3
"""scenes_ep97.py - «أَلَمُ السِّنِّ» - the morning at the dentist.

The room at home, the lane to the clinic, the clinic room, and the yard at dusk.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning
from scenes_ep50 import courtyard_ledge
from scenes_ep59 import aunt_room

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
TABIB = dict(kind="man", s=1.46, fig=dict(robe=hx("#DCE4E8"), vest=hx("#4E5A6E")))
SALIH = dict(kind="boy", s=1.20, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))


def home_room():
    """The room at home."""
    return room()


def lane():
    """The lane to the clinic."""
    return street_morning()


def clinic():
    """The clinic room."""
    return aunt_room()


def yard_ledge():
    """The yard with the sparrow on the ledge."""
    return courtyard_ledge()


DECOR = dict(home_room=home_room, lane=lane, clinic=clinic, yard_ledge=yard_ledge)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=56, arm_r=42)]),
    2: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=64, arm_r=44)]),
    3: dict(decor="home_room", cam=C, actors=[_actor(UMM, 640, seed=1.2, arm_l=60, arm_r=44)]),
    4: dict(decor="home_room", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=48, arm_r=38)]),
    5: dict(decor="lane", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=54, arm_r=42)]),
    6: dict(decor="clinic", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=52, arm_r=40)]),
    7: dict(decor="clinic", cam=A, actors=[_actor(TABIB, 620, seed=1.2, arm_l=62, arm_r=46)]),
    8: dict(decor="clinic", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=46, arm_r=36)]),
    9: dict(decor="clinic", cam=C, actors=[_actor(TABIB, 620, seed=1.1, arm_l=60, arm_r=44)]),
    10: dict(decor="clinic", cam=D, actors=[_actor(ADIL, 660, seed=1.8, arm_l=44, arm_r=36)]),
    11: dict(decor="clinic", cam=E, actors=[_actor(TABIB, 620, seed=1.2, arm_l=64, arm_r=46)]),
    12: dict(decor="clinic", cam=F, actors=[_actor(ADIL, 660, seed=1.7, arm_l=70, arm_r=46)]),
    13: dict(decor="clinic", cam=A, actors=[_actor(TABIB, 620, seed=1.1, arm_l=62, arm_r=46)]),
    14: dict(decor="clinic", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=56, arm_r=42)]),
    15: dict(decor="clinic", cam=C, actors=[_actor(TABIB, 620, seed=1.2, arm_l=64, arm_r=46)]),
    16: dict(decor="lane", cam=D, actors=[_actor(ADIL, 660, seed=1.8, arm_l=68, arm_r=46)]),
    17: dict(decor="lane", cam=E, actors=[_actor(UMM, 640, seed=1.1, arm_l=60, arm_r=44)]),
    18: dict(decor="lane", cam=F, actors=[_actor(SALIH, 660, seed=1.7, arm_l=52, arm_r=40)]),
    19: dict(decor="lane", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=62, arm_r=44)]),
    20: dict(decor="lane", cam=B, actors=[_actor(SALIH, 660, seed=1.6, arm_l=48, arm_r=38)]),
    21: dict(decor="lane", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=42)]),
    22: dict(decor="lane", cam=D, actors=[_actor(SALIH, 660, seed=1.8, arm_l=52, arm_r=40)]),
    23: dict(decor="lane", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=64, arm_r=44)]),
    24: dict(decor="lane", cam=F, actors=[_actor(SALIH, 660, seed=1.7, arm_l=70, arm_r=46)]),
    25: dict(decor="lane", cam=A, actors=[_actor(SALIH, 660, seed=1.1, arm_l=66, arm_r=44)]),
    26: dict(decor="lane", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=62, arm_r=44)]),
    27: dict(decor="yard_ledge", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
}


def title_card():
    return clinic()


def moral_card():
    return yard_ledge()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep97/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
