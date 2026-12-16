#!/usr/bin/env python3
"""scenes_ep99.py - «أَنتَظِرُ دَوري» - the queue at the bakery and his turn on the ball.

The lane, the bakery with its queue, the yard, and the yard with the ball in the air.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning, bakery
from scenes_ep64 import courtyard_ball_high

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
AKH = dict(kind="boy", s=1.06, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
SALIM = dict(kind="boy", s=1.24, fig=dict(dress=hx("#DCD6C0"), vest=hx("#8A5A4A")))
BAKER = dict(kind="man", s=1.34, fig=dict(robe=hx("#E8E2CE"), vest=hx("#B08A5A"), head="cap", beard_len="short"))
OLD = dict(kind="man", s=1.30, fig=dict(robe=hx("#DCD2BC"), vest=hx("#6A6A72"), head="turban", beard_len="long"))
BOY = dict(kind="boy", s=1.14, fig=dict(dress=hx("#E2D8C2"), vest=hx("#5A7A8A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))


def lane():
    return street_morning()


def furn():
    return bakery()


def yard():
    return courtyard()


def yard_ball():
    return courtyard_ball_high()


def home_room():
    return room()


DECOR = dict(lane=lane, furn=furn, yard=yard, yard_ball=yard_ball, home_room=home_room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="lane", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=60, arm_r=42)]),
    2: dict(decor="furn", cam=B, actors=[_actor(AKH, 660, seed=1.6, arm_l=50, arm_r=40)]),
    3: dict(decor="furn", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=66, arm_r=44)]),
    4: dict(decor="furn", cam=D, actors=[_actor(BAKER, 660, seed=1.7, arm_l=58, arm_r=44)]),
    5: dict(decor="furn", cam=E, actors=[_actor(OLD, 660, seed=1.1, arm_l=46, arm_r=38)]),
    6: dict(decor="furn", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=44, arm_r=36)]),
    7: dict(decor="furn", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=52, arm_r=40)]),
    8: dict(decor="furn", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=42)]),
    9: dict(decor="furn", cam=C, actors=[_actor(BOY, 660, seed=1.1, arm_l=48, arm_r=38)]),
    10: dict(decor="furn", cam=D, actors=[_actor(BOY, 660, seed=1.7, arm_l=70, arm_r=46)]),
    11: dict(decor="furn", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=64, arm_r=44)]),
    12: dict(decor="furn", cam=F, actors=[_actor(BOY, 660, seed=1.8, arm_l=44, arm_r=36)]),
    13: dict(decor="furn", cam=A, actors=[_actor(BAKER, 660, seed=1.1, arm_l=56, arm_r=42)]),
    14: dict(decor="furn", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=42)]),
    15: dict(decor="furn", cam=C, actors=[_actor(BAKER, 660, seed=1.2, arm_l=66, arm_r=46)]),
    16: dict(decor="furn", cam=D, actors=[_actor(BAKER, 660, seed=1.7, arm_l=60, arm_r=44)]),
    17: dict(decor="lane", cam=E, actors=[_actor(AKH, 660, seed=1.1, arm_l=52, arm_r=40)]),
    18: dict(decor="yard_ball", cam=F, actors=[_actor(BOY, 660, seed=1.8, arm_l=72, arm_r=48)]),
    19: dict(decor="yard", cam=A, actors=[_actor(BOY, 660, seed=1.2, arm_l=70, arm_r=46)]),
    20: dict(decor="yard", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=46, arm_r=38)]),
    21: dict(decor="yard", cam=C, actors=[_actor(SALIM, 660, seed=1.1, arm_l=50, arm_r=40)]),
    22: dict(decor="yard", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=52, arm_r=40)]),
    23: dict(decor="yard_ball", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=68, arm_r=46)]),
    24: dict(decor="yard_ball", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=74, arm_r=48)]),
    25: dict(decor="yard", cam=A, actors=[_actor(SALIM, 660, seed=1.1, arm_l=66, arm_r=44)]),
    26: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=56, arm_r=42)]),
    27: dict(decor="home_room", cam=C, actors=[_actor(UMM, 660, seed=1.2, arm_l=62, arm_r=44)]),
}


def title_card():
    return furn()


def moral_card():
    return yard_ball()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep99/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
