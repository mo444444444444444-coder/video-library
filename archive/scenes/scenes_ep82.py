#!/usr/bin/env python3
"""scenes_ep82.py - «الشُّكرُ عَلى النِّعَم» - the old shoes and the barefoot boy.

Home room, the lane, the market street, and back home. All approved decors.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning, street_well, bakery

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
HANI = dict(kind="boy", s=1.16, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
ABU = dict(kind="man", s=1.44, fig=dict(robe=hx("#5A6472"), vest=hx("#4A3A2A")))


def home_room():
    """The room at home."""
    return room()


def lane():
    """The lane to the market."""
    return street_morning()


def market():
    """The market street."""
    return street_well()


def shop():
    """The baker's corner of the market."""
    return bakery()


DECOR = dict(home_room=home_room, lane=lane, market=market, shop=shop)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=56, arm_r=42)]),
    2: dict(decor="home_room", cam=B, actors=[_actor(UMM, 630, seed=1.6, arm_l=58, arm_r=44)]),
    3: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 650, seed=1.2, arm_l=52, arm_r=42)]),
    4: dict(decor="home_room", cam=D, actors=[_actor(UMM, 620, seed=1.7, arm_l=44, arm_r=40)]),
    5: dict(decor="lane", cam=E, actors=[_actor(ABU, 630, seed=1.1, arm_l=54, arm_r=44)]),
    6: dict(decor="market", cam=F, actors=[_actor(HANI, 680, seed=1.8, arm_l=70, arm_r=46)]),
    7: dict(decor="market", cam=A, actors=[_actor(HANI, 670, seed=1.2, arm_l=74, arm_r=46)]),
    8: dict(decor="market", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=46, arm_r=40)]),
    9: dict(decor="market", cam=C, actors=[_actor(ABU, 620, seed=1.1, arm_l=60, arm_r=46)]),
    10: dict(decor="market", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=42, arm_r=38)]),
    11: dict(decor="market", cam=E, actors=[_actor(ADIL, 650, seed=1.2, arm_l=44, arm_r=40)]),
    12: dict(decor="market", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=52, arm_r=42)]),
    13: dict(decor="market", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=42)]),
    14: dict(decor="market", cam=B, actors=[_actor(HANI, 670, seed=1.6, arm_l=54, arm_r=42)]),
    15: dict(decor="market", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=62, arm_r=44)]),
    16: dict(decor="lane", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=58, arm_r=42),
                                         _actor(HANI, 840, seed=1.1, arm_l=50, arm_r=40)]),
    17: dict(decor="home_room", cam=E, actors=[_actor(ADIL, 660, seed=1.8, arm_l=68, arm_r=44)]),
    18: dict(decor="home_room", cam=F, actors=[_actor(ADIL, 650, seed=1.2, arm_l=62, arm_r=42)]),
    19: dict(decor="home_room", cam=A, actors=[_actor(HANI, 660, seed=1.6, arm_l=48, arm_r=40)]),
    20: dict(decor="home_room", cam=B, actors=[_actor(HANI, 660, seed=1.1, arm_l=58, arm_r=42)]),
    21: dict(decor="home_room", cam=C, actors=[_actor(UMM, 620, seed=1.7, arm_l=60, arm_r=44)]),
    22: dict(decor="home_room", cam=D, actors=[_actor(ADIL, 660, seed=1.2, arm_l=54, arm_r=42)]),
    23: dict(decor="home_room", cam=E, actors=[_actor(UMM, 630, seed=1.8, arm_l=58, arm_r=44),
                                              _actor(ADIL, 840, seed=1.1, arm_l=48, arm_r=40)]),
    24: dict(decor="home_room", cam=F, actors=[_actor(ADIL, 660, seed=1.6, arm_l=72, arm_r=46)]),
    25: dict(decor="home_room", cam=A, actors=[_actor(ABU, 620, seed=1.2, arm_l=62, arm_r=46)]),
    26: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.7, arm_l=58, arm_r=42)]),
    27: dict(decor="home_room", cam=C, actors=[_actor(UMM, 620, seed=1.1, arm_l=64, arm_r=46)]),
}


def title_card():
    return market()


def moral_card():
    return home_room()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep82/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
