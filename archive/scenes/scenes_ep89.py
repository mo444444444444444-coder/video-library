#!/usr/bin/env python3
"""scenes_ep89.py - «أَدَبُ المَسجِدِ» - the boy who learned to enter quietly.

The mosque door, the mosque room, and the lane home.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor
from scenes_ep36 import street_morning, mosque_door, mosque_room

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
WALAD = dict(kind="boy", s=1.12, fig=dict(dress=hx("#DCD3C0"), vest=hx("#7A6A4A")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))
RAJUL = dict(kind="man", s=1.46, fig=dict(robe=hx("#54606E"), vest=hx("#3A2E24")))


def door():
    """The mosque door."""
    return mosque_door()


def room():
    """The mosque room."""
    return mosque_room()


def lane():
    """The lane to the mosque."""
    return street_morning()


DECOR = dict(door=door, room=room, lane=lane)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="lane", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=42)]),
    2: dict(decor="door", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=72, arm_r=48)]),
    3: dict(decor="room", cam=C, actors=[_actor(ADIL, 650, seed=1.2, arm_l=74, arm_r=46)]),
    4: dict(decor="room", cam=D, actors=[_actor(RAJUL, 620, seed=1.7, arm_l=60, arm_r=46)]),
    5: dict(decor="room", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=70, arm_r=46)]),
    6: dict(decor="room", cam=F, actors=[_actor(JADD, 620, seed=1.8, arm_l=62, arm_r=46)]),
    7: dict(decor="room", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=66, arm_r=44)]),
    8: dict(decor="room", cam=B, actors=[_actor(JADD, 620, seed=1.6, arm_l=60, arm_r=44)]),
    9: dict(decor="room", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=44, arm_r=38)]),
    10: dict(decor="room", cam=D, actors=[_actor(ADIL, 620, seed=1.8, arm_l=48, arm_r=40)]),
    11: dict(decor="room", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=42, arm_r=36)]),
    12: dict(decor="room", cam=F, actors=[_actor(ADIL, 660, seed=1.7, arm_l=56, arm_r=42)]),
    13: dict(decor="room", cam=A, actors=[_actor(JADD, 620, seed=1.1, arm_l=62, arm_r=46)]),
    14: dict(decor="lane", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=42)]),
    15: dict(decor="door", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=64, arm_r=46)]),
    16: dict(decor="room", cam=D, actors=[_actor(ADIL, 660, seed=1.8, arm_l=50, arm_r=40)]),
    17: dict(decor="room", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=46, arm_r=38)]),
    18: dict(decor="room", cam=F, actors=[_actor(WALAD, 660, seed=1.6, arm_l=72, arm_r=48)]),
    19: dict(decor="room", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=68, arm_r=46)]),
    20: dict(decor="room", cam=B, actors=[_actor(WALAD, 660, seed=1.7, arm_l=44, arm_r=38)]),
    21: dict(decor="room", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=50, arm_r=40)]),
    22: dict(decor="room", cam=D, actors=[_actor(WALAD, 660, seed=1.8, arm_l=56, arm_r=42)]),
    23: dict(decor="room", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=60, arm_r=44)]),
    24: dict(decor="lane", cam=F, actors=[_actor(ADIL, 660, seed=1.6, arm_l=54, arm_r=42)]),
    25: dict(decor="lane", cam=A, actors=[_actor(JADD, 620, seed=1.1, arm_l=62, arm_r=46)]),
    26: dict(decor="lane", cam=B, actors=[_actor(ADIL, 660, seed=1.7, arm_l=58, arm_r=42)]),
    27: dict(decor="room", cam=C, actors=[_actor(JADD, 620, seed=1.2, arm_l=64, arm_r=46)]),
}


def title_card():
    return door()


def moral_card():
    return room()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep89/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
