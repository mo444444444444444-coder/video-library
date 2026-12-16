#!/usr/bin/env python3
"""scenes_ep90.py - «حَديقَةُ عادِل» - the garden he had to water himself.

The young garden, the grown garden, the room at home, and the garden at dusk.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor
from scenes_ep25 import room
from scenes_ep40 import garden_young, garden_grown, garden_sunset

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
AKH = dict(kind="boy", s=1.18, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))


def garden_start():
    """The garden before anything grew."""
    return garden_young()


def garden_full():
    """The garden after a month."""
    return garden_grown()


def home_room():
    """The room at home."""
    return room()


def garden_dusk():
    """The garden at dusk."""
    return garden_sunset()


DECOR = dict(garden_start=garden_start, garden_full=garden_full, home_room=home_room, garden_dusk=garden_dusk)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="garden_start", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=42)]),
    2: dict(decor="garden_start", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=64, arm_r=44)]),
    3: dict(decor="garden_start", cam=C, actors=[_actor(AKH, 660, seed=1.2, arm_l=62, arm_r=44)]),
    4: dict(decor="garden_start", cam=D, actors=[_actor(UMM, 640, seed=1.7, arm_l=60, arm_r=46)]),
    5: dict(decor="garden_start", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=54, arm_r=42)]),
    6: dict(decor="garden_start", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=50, arm_r=40)]),
    7: dict(decor="garden_start", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=44, arm_r=38)]),
    8: dict(decor="garden_start", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=40, arm_r=36)]),
    9: dict(decor="garden_start", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=46, arm_r=38)]),
    10: dict(decor="garden_start", cam=D, actors=[_actor(JADD, 620, seed=1.8, arm_l=62, arm_r=46)]),
    11: dict(decor="garden_start", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=54, arm_r=42)]),
    12: dict(decor="garden_full", cam=F, actors=[_actor(ADIL, 660, seed=1.7, arm_l=70, arm_r=46)]),
    13: dict(decor="garden_full", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=66, arm_r=44)]),
    14: dict(decor="garden_full", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=62, arm_r=44)]),
    15: dict(decor="garden_full", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    16: dict(decor="garden_full", cam=D, actors=[_actor(ADIL, 660, seed=1.8, arm_l=52, arm_r=40)]),
    17: dict(decor="garden_full", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=72, arm_r=48)]),
    18: dict(decor="garden_full", cam=F, actors=[_actor(ADIL, 660, seed=1.7, arm_l=68, arm_r=46)]),
    19: dict(decor="garden_full", cam=A, actors=[_actor(AKH, 660, seed=1.2, arm_l=60, arm_r=44)]),
    20: dict(decor="garden_full", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=64, arm_r=44)]),
    21: dict(decor="garden_full", cam=C, actors=[_actor(JADD, 620, seed=1.1, arm_l=62, arm_r=46)]),
    22: dict(decor="garden_full", cam=D, actors=[_actor(ADIL, 660, seed=1.8, arm_l=66, arm_r=44)]),
    23: dict(decor="home_room", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    24: dict(decor="home_room", cam=F, actors=[_actor(UMM, 640, seed=1.6, arm_l=60, arm_r=44)]),
    25: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=64, arm_r=46)]),
    26: dict(decor="garden_dusk", cam=B, actors=[_actor(ADIL, 660, seed=1.7, arm_l=56, arm_r=42)]),
    27: dict(decor="garden_dusk", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=52, arm_r=40)]),
}


def title_card():
    return garden_start()


def moral_card():
    return garden_dusk()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep90/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
