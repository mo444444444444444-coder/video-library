#!/usr/bin/env python3
"""scenes_ep105.py - «عَينايَ كَنزي» - the screen he sat too close to.

The room, the classroom, the yard, and the night room from plates_night.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep55 import room_table
from plates_night import night_room

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
AKH = dict(kind="boy", s=1.06, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
UKHT = dict(kind="granny", s=1.12, fig=dict(age="girl", dress=hx("#D8C6C0")))
BOY = dict(kind="boy", s=1.14, fig=dict(dress=hx("#E2D8C2"), vest=hx("#5A7A8A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
MISS = dict(kind="granny", s=1.32, fig=dict(dress=hx("#C6C0D8")))


def home_room():
    return room()


def classroom():
    return room_table()


def yard():
    return courtyard()


def room_night():
    return night_room()


DECOR = dict(home_room=home_room, classroom=classroom, yard=yard, room_night=room_night)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=62, arm_r=44)]),
    2: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=50, arm_r=40)]),
    3: dict(decor="home_room", cam=C, actors=[_actor(UMM, 660, seed=1.2, arm_l=64, arm_r=44)]),
    4: dict(decor="home_room", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=52, arm_r=40)]),
    5: dict(decor="room_night", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=48, arm_r=38)]),
    6: dict(decor="classroom", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=44, arm_r=36)]),
    7: dict(decor="classroom", cam=A, actors=[_actor(MISS, 660, seed=1.2, arm_l=60, arm_r=44)]),
    8: dict(decor="classroom", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=50, arm_r=40)]),
    9: dict(decor="classroom", cam=C, actors=[_actor(MISS, 660, seed=1.1, arm_l=62, arm_r=44)]),
    10: dict(decor="home_room", cam=D, actors=[_actor(UMM, 660, seed=1.7, arm_l=64, arm_r=46)]),
    11: dict(decor="home_room", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=56, arm_r=42)]),
    12: dict(decor="home_room", cam=F, actors=[_actor(UMM, 660, seed=1.8, arm_l=62, arm_r=44)]),
    13: dict(decor="home_room", cam=A, actors=[_actor(UMM, 660, seed=1.1, arm_l=66, arm_r=44)]),
    14: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=42)]),
    15: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=50, arm_r=40)]),
    16: dict(decor="home_room", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=56, arm_r=42)]),
    17: dict(decor="home_room", cam=E, actors=[_actor(UKHT, 660, seed=1.1, arm_l=52, arm_r=40)]),
    18: dict(decor="yard", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=70, arm_r=46)]),
    19: dict(decor="room_night", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    20: dict(decor="room_night", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=46, arm_r=38)]),
    21: dict(decor="classroom", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=54, arm_r=40)]),
    22: dict(decor="classroom", cam=D, actors=[_actor(MISS, 660, seed=1.7, arm_l=62, arm_r=44)]),
    23: dict(decor="classroom", cam=E, actors=[_actor(BOY, 660, seed=1.2, arm_l=50, arm_r=40)]),
    24: dict(decor="classroom", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=64, arm_r=44)]),
    25: dict(decor="classroom", cam=A, actors=[_actor(BOY, 660, seed=1.1, arm_l=58, arm_r=42)]),
    26: dict(decor="room_night", cam=B, actors=[_actor(UMM, 660, seed=1.6, arm_l=62, arm_r=44)]),
    27: dict(decor="room_night", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=60, arm_r=44)]),
}


def title_card():
    return home_room()


def moral_card():
    return room_night()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep105/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
