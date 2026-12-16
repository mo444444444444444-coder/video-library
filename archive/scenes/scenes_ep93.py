#!/usr/bin/env python3
"""scenes_ep93.py - «شُكرًا يا عَمّي» - the man carrying the oranges.

The lane, the room at home, and the street with the basket.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning
from scenes_ep59 import street_basket

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
HAMM = dict(kind="man", s=1.44, fig=dict(robe=hx("#7A6A52"), vest=hx("#4A3A2A")))
RAJUL = dict(kind="man", s=1.46, fig=dict(robe=hx("#54606E"), vest=hx("#3A2E24")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))


def lane():
    """The lane."""
    return street_morning()


def home_room():
    """The room at home."""
    return room()


def basket_street():
    """The street with the basket of oranges."""
    return street_basket()


DECOR = dict(lane=lane, home_room=home_room, basket_street=basket_street)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="lane", cam=A, actors=[_actor(HAMM, 620, seed=1.1, arm_l=58, arm_r=42)]),
    2: dict(decor="lane", cam=B, actors=[_actor(HAMM, 620, seed=1.6, arm_l=60, arm_r=44)]),
    3: dict(decor="lane", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=54, arm_r=42)]),
    4: dict(decor="lane", cam=D, actors=[_actor(JADD, 620, seed=1.7, arm_l=62, arm_r=46)]),
    5: dict(decor="lane", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=50, arm_r=40)]),
    6: dict(decor="lane", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=52, arm_r=40)]),
    7: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=70, arm_r=46)]),
    8: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=66, arm_r=44)]),
    9: dict(decor="lane", cam=C, actors=[_actor(ADIL, 620, seed=1.1, arm_l=64, arm_r=44)]),
    10: dict(decor="lane", cam=D, actors=[_actor(HAMM, 620, seed=1.8, arm_l=60, arm_r=44)]),
    11: dict(decor="lane", cam=E, actors=[_actor(HAMM, 620, seed=1.2, arm_l=56, arm_r=42)]),
    12: dict(decor="lane", cam=F, actors=[_actor(ADIL, 660, seed=1.7, arm_l=58, arm_r=42)]),
    13: dict(decor="lane", cam=A, actors=[_actor(HAMM, 620, seed=1.1, arm_l=54, arm_r=42)]),
    14: dict(decor="lane", cam=B, actors=[_actor(JADD, 620, seed=1.6, arm_l=62, arm_r=46)]),
    15: dict(decor="lane", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=52, arm_r=40)]),
    16: dict(decor="lane", cam=D, actors=[_actor(ADIL, 660, seed=1.8, arm_l=68, arm_r=46)]),
    17: dict(decor="lane", cam=E, actors=[_actor(HAMM, 620, seed=1.1, arm_l=62, arm_r=44)]),
    18: dict(decor="lane", cam=F, actors=[_actor(RAJUL, 620, seed=1.7, arm_l=58, arm_r=44)]),
    19: dict(decor="lane", cam=A, actors=[_actor(HAMM, 620, seed=1.2, arm_l=60, arm_r=44)]),
    20: dict(decor="lane", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=54, arm_r=42)]),
    21: dict(decor="lane", cam=C, actors=[_actor(ADIL, 620, seed=1.1, arm_l=66, arm_r=44)]),
    22: dict(decor="lane", cam=D, actors=[_actor(HAMM, 620, seed=1.8, arm_l=60, arm_r=44)]),
    23: dict(decor="lane", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    24: dict(decor="home_room", cam=F, actors=[_actor(ADIL, 660, seed=1.7, arm_l=56, arm_r=42)]),
    25: dict(decor="home_room", cam=A, actors=[_actor(UMM, 640, seed=1.1, arm_l=62, arm_r=46)]),
    26: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=42)]),
    27: dict(decor="basket_street", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=64, arm_r=46)]),
}


def title_card():
    return lane()


def moral_card():
    return basket_street()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep93/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
