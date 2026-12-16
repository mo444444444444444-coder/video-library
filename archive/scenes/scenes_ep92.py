#!/usr/bin/env python3
"""scenes_ep92.py - «أُساعِدُ أُمّي» - the afternoon he tidied the house.

The room at home, the kitchen, the yard where the washing hangs, and the aunt's room.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep59 import aunt_room
from scenes_ep77 import kitchen

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UKHT = dict(kind="granny", s=1.10, fig=dict(age="girl", dress=hx("#D9C7B4")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
JARA = dict(kind="granny", s=1.32, fig=dict(dress=hx("#C6BEAC")))


def home_room():
    """The room at home."""
    return room()


def cook_room():
    """The kitchen."""
    return kitchen()


def yard():
    """The yard with the washing line."""
    return courtyard()


def guest_room():
    """The aunt's room at dusk."""
    return aunt_room()


DECOR = dict(home_room=home_room, cook_room=cook_room, yard=yard, guest_room=guest_room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=42)]),
    2: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=52, arm_r=40)]),
    3: dict(decor="cook_room", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=60, arm_r=44)]),
    4: dict(decor="cook_room", cam=D, actors=[_actor(ADIL, 620, seed=1.7, arm_l=70, arm_r=46)]),
    5: dict(decor="home_room", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=64, arm_r=44)]),
    6: dict(decor="home_room", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=62, arm_r=44)]),
    7: dict(decor="yard", cam=A, actors=[_actor(UKHT, 660, seed=1.2, arm_l=60, arm_r=44)]),
    8: dict(decor="yard", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=42)]),
    9: dict(decor="yard", cam=C, actors=[_actor(UKHT, 660, seed=1.1, arm_l=66, arm_r=46)]),
    10: dict(decor="home_room", cam=D, actors=[_actor(UMM, 640, seed=1.8, arm_l=60, arm_r=44)]),
    11: dict(decor="home_room", cam=E, actors=[_actor(UMM, 640, seed=1.2, arm_l=62, arm_r=46)]),
    12: dict(decor="home_room", cam=F, actors=[_actor(ADIL, 660, seed=1.7, arm_l=64, arm_r=44)]),
    13: dict(decor="home_room", cam=A, actors=[_actor(UMM, 640, seed=1.1, arm_l=58, arm_r=42)]),
    14: dict(decor="home_room", cam=B, actors=[_actor(UMM, 640, seed=1.6, arm_l=54, arm_r=42)]),
    15: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=60, arm_r=44)]),
    16: dict(decor="home_room", cam=D, actors=[_actor(UMM, 640, seed=1.8, arm_l=62, arm_r=46)]),
    17: dict(decor="home_room", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=66, arm_r=44)]),
    18: dict(decor="home_room", cam=F, actors=[_actor(UKHT, 660, seed=1.7, arm_l=58, arm_r=42)]),
    19: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=62, arm_r=44)]),
    20: dict(decor="cook_room", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=60, arm_r=44)]),
    21: dict(decor="yard", cam=C, actors=[_actor(JARA, 640, seed=1.1, arm_l=58, arm_r=42)]),
    22: dict(decor="yard", cam=D, actors=[_actor(ADIL, 660, seed=1.8, arm_l=54, arm_r=40)]),
    23: dict(decor="yard", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=52, arm_r=40)]),
    24: dict(decor="guest_room", cam=F, actors=[_actor(ADIL, 660, seed=1.7, arm_l=56, arm_r=42)]),
    25: dict(decor="guest_room", cam=A, actors=[_actor(UMM, 640, seed=1.1, arm_l=62, arm_r=46)]),
    26: dict(decor="guest_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=66, arm_r=44)]),
    27: dict(decor="guest_room", cam=C, actors=[_actor(UMM, 640, seed=1.2, arm_l=64, arm_r=46)]),
}


def title_card():
    return home_room()


def moral_card():
    return guest_room()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep92/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
