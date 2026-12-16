#!/usr/bin/env python3
"""scenes_ep80.py - «الصَّدقُ في الكَلام» - the fish that was never in the canal.

The bench in the courtyard, the canal bank where they waited, and the room where the
grandfather listens. Approved decors only.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep23 import streambank
from scenes_ep36 import street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
FRIEND = dict(kind="boy", s=1.18, fig=dict(dress=hx("#D8CFC0"), vest=hx("#6A5A3A")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))


def bench():
    """The bench in the courtyard where the boys sit."""
    return courtyard()


def canal():
    """The canal bank where they waited for the fish."""
    return streambank()


def home_room():
    """The room where the grandfather listens."""
    return room()


def lane():
    """The lane to the canal."""
    return street_morning()


DECOR = dict(bench=bench, canal=canal, home_room=home_room, lane=lane)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="bench", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=56, arm_r=42)]),
    2: dict(decor="bench", cam=B, actors=[_actor(ADIL, 650, seed=1.6, arm_l=74, arm_r=48)]),
    3: dict(decor="bench", cam=C, actors=[_actor(SALIM, 660, seed=1.2, arm_l=52, arm_r=42)]),
    4: dict(decor="bench", cam=D, actors=[_actor(ADIL, 650, seed=1.7, arm_l=78, arm_r=50)]),
    5: dict(decor="bench", cam=E, actors=[_actor(FRIEND, 660, seed=1.1, arm_l=54, arm_r=42)]),
    6: dict(decor="bench", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=46, arm_r=40)]),
    7: dict(decor="bench", cam=A, actors=[_actor(ADIL, 650, seed=1.2, arm_l=72, arm_r=48)]),
    8: dict(decor="bench", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=76, arm_r=50)]),
    9: dict(decor="bench", cam=C, actors=[_actor(SALIM, 660, seed=1.1, arm_l=58, arm_r=42)]),
    10: dict(decor="bench", cam=D, actors=[_actor(ADIL, 650, seed=1.7, arm_l=48, arm_r=40)]),
    11: dict(decor="bench", cam=E, actors=[_actor(SALIM, 660, seed=1.2, arm_l=54, arm_r=42)]),
    12: dict(decor="lane", cam=F, actors=[_actor(ADIL, 660, seed=1.9, arm_l=56, arm_r=42)]),
    13: dict(decor="canal", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=44, arm_r=40)]),
    14: dict(decor="canal", cam=B, actors=[]),
    15: dict(decor="canal", cam=C, actors=[_actor(SALIM, 660, seed=1.6, arm_l=52, arm_r=42)]),
    16: dict(decor="canal", cam=D, actors=[_actor(ADIL, 650, seed=1.2, arm_l=40, arm_r=38)]),
    17: dict(decor="canal", cam=E, actors=[_actor(ADIL, 660, seed=1.7, arm_l=42, arm_r=38)]),
    18: dict(decor="canal", cam=F, actors=[_actor(SALIM, 660, seed=1.1, arm_l=58, arm_r=42)]),
    19: dict(decor="canal", cam=A, actors=[_actor(ADIL, 650, seed=1.8, arm_l=46, arm_r=40)]),
    20: dict(decor="canal", cam=B, actors=[_actor(SALIM, 660, seed=1.2, arm_l=50, arm_r=40)]),
    21: dict(decor="canal", cam=C, actors=[_actor(ADIL, 660, seed=1.6, arm_l=40, arm_r=38)]),
    22: dict(decor="home_room", cam=D, actors=[_actor(JADD, 620, seed=1.1, arm_l=58, arm_r=46)]),
    23: dict(decor="home_room", cam=E, actors=[_actor(JADD, 620, seed=1.7, arm_l=64, arm_r=48)]),
    24: dict(decor="home_room", cam=F, actors=[_actor(JADD, 620, seed=1.2, arm_l=68, arm_r=48)]),
    25: dict(decor="bench", cam=A, actors=[_actor(ADIL, 660, seed=1.9, arm_l=54, arm_r=42)]),
    26: dict(decor="bench", cam=B, actors=[_actor(ADIL, 650, seed=1.1, arm_l=60, arm_r=42)]),
    27: dict(decor="bench", cam=C, actors=[_actor(SALIM, 660, seed=1.6, arm_l=56, arm_r=42)]),
}


def title_card():
    return bench()


def moral_card():
    return canal()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep80/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
