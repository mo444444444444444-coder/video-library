#!/usr/bin/env python3
"""scenes_ep104.py - «هُدوءُ اللَّيل» - the noise that kept the neighbour's girl awake.

The lane at night, the lane in the morning, the yard, the room, the room at night.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from plates_night import night_room
from scenes_ep32 import street_night
from scenes_ep36 import street_morning
from PIL import ImageDraw

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UKHT = dict(kind="granny", s=1.12, fig=dict(age="girl", dress=hx("#D8C6C0")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
GAR = dict(kind="man", s=1.32, fig=dict(robe=hx("#DED8C4"), vest=hx("#6A7268"), head="cap", beard_len="short"))
DAYF = dict(kind="man", s=1.34, fig=dict(robe=hx("#D8D2BE"), vest=hx("#5A6470"), head="turban", beard_len="long"))


def lane_night():
    return street_night()


def lane():
    return street_morning()


def yard():
    return courtyard()


def home_room():
    return room()


def room_night():
    """The night interior from plates_night (single lamp, lamplit floor pool)."""
    return night_room()


DECOR = dict(lane_night=lane_night, lane=lane, yard=yard, home_room=home_room, room_night=room_night)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="lane_night", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=72, arm_r=48)]),
    2: dict(decor="lane_night", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=66, arm_r=44)]),
    3: dict(decor="lane_night", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=50, arm_r=40)]),
    4: dict(decor="lane_night", cam=D, actors=[_actor(UMM, 660, seed=1.7, arm_l=62, arm_r=44)]),
    5: dict(decor="room_night", cam=E, actors=[_actor(UMM, 660, seed=1.1, arm_l=60, arm_r=44)]),
    6: dict(decor="room_night", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=44, arm_r=36)]),
    7: dict(decor="room_night", cam=A, actors=[_actor(UMM, 660, seed=1.2, arm_l=64, arm_r=46)]),
    8: dict(decor="lane", cam=B, actors=[_actor(GAR, 660, seed=1.6, arm_l=46, arm_r=38)]),
    9: dict(decor="lane", cam=C, actors=[_actor(GAR, 660, seed=1.1, arm_l=58, arm_r=42)]),
    10: dict(decor="lane", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=44, arm_r=36)]),
    11: dict(decor="lane", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    12: dict(decor="lane", cam=F, actors=[_actor(GAR, 660, seed=1.8, arm_l=64, arm_r=44)]),
    13: dict(decor="lane", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=50, arm_r=40)]),
    14: dict(decor="yard", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=62, arm_r=44)]),
    15: dict(decor="yard", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=70, arm_r=46)]),
    16: dict(decor="room_night", cam=D, actors=[_actor(UKHT, 660, seed=1.7, arm_l=60, arm_r=44)]),
    17: dict(decor="room_night", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=42)]),
    18: dict(decor="room_night", cam=F, actors=[_actor(UKHT, 660, seed=1.8, arm_l=52, arm_r=40)]),
    19: dict(decor="home_room", cam=A, actors=[_actor(DAYF, 660, seed=1.2, arm_l=58, arm_r=42)]),
    20: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=50, arm_r=40)]),
    21: dict(decor="home_room", cam=C, actors=[_actor(DAYF, 660, seed=1.1, arm_l=66, arm_r=44)]),
    22: dict(decor="home_room", cam=D, actors=[_actor(DAYF, 660, seed=1.7, arm_l=62, arm_r=44)]),
    23: dict(decor="lane", cam=E, actors=[_actor(GAR, 660, seed=1.2, arm_l=60, arm_r=44)]),
    24: dict(decor="lane", cam=F, actors=[_actor(GAR, 660, seed=1.8, arm_l=62, arm_r=44)]),
    25: dict(decor="home_room", cam=A, actors=[_actor(UMM, 660, seed=1.1, arm_l=64, arm_r=46)]),
    26: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=56, arm_r=42)]),
    27: dict(decor="lane_night", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=46, arm_r=38)]),
}


def title_card():
    return lane_night()


def moral_card():
    return lane_night()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep104/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
