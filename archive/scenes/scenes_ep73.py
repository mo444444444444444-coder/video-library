#!/usr/bin/env python3
"""scenes_ep73.py - «الاِقتِصادُ في الماء» - the tap that ran for an hour.

The yard with the tap (ep63's approved decors), the lane to the well, the field where
the seedlings are watered, and the room at home.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room, field_edge
from scenes_ep36 import street_morning
from scenes_ep63 import yard_tap, yard_tap_closed

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))


def tap_running():
    """The yard tap, water running."""
    return yard_tap()


def tap_closed():
    """The same yard, the tap shut."""
    return yard_tap_closed()


def lane():
    """The lane to the well."""
    return street_morning()


def field():
    """The field edge with the seedlings."""
    return field_edge()


def home_room():
    """The room at home."""
    return room()


DECOR = dict(tap_running=tap_running, tap_closed=tap_closed, lane=lane,
             field=field, home_room=home_room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="tap_running", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=64, arm_r=44)]),
    2: dict(decor="tap_running", cam=B, actors=[_actor(ADIL, 640, seed=1.6, arm_l=44, arm_r=40)]),
    3: dict(decor="tap_running", cam=C, actors=[_actor(SALIM, 660, seed=1.2, arm_l=76, arm_r=50)]),
    4: dict(decor="tap_running", cam=D, actors=[_actor(SALIM, 650, seed=1.7, arm_l=68, arm_r=46)]),
    5: dict(decor="tap_running", cam=E, actors=[_actor(ADIL, 640, seed=1.1, arm_l=70, arm_r=46),
                                                _actor(SALIM, 840, seed=1.8, arm_l=62, arm_r=44)]),
    6: dict(decor="tap_running", cam=F, actors=[_actor(UMM, 630, seed=1.3, arm_l=62, arm_r=48)]),
    7: dict(decor="tap_running", cam=A, actors=[_actor(ADIL, 660, seed=1.9, arm_l=52, arm_r=42)]),
    8: dict(decor="tap_closed", cam=B, actors=[_actor(ADIL, 660, seed=1.2, arm_l=40, arm_r=38)]),
    9: dict(decor="tap_closed", cam=C, actors=[_actor(ADIL, 650, seed=1.6, arm_l=46, arm_r=40)]),
    10: dict(decor="tap_closed", cam=D, actors=[_actor(SALIM, 660, seed=1.1, arm_l=40, arm_r=38)]),
    11: dict(decor="tap_closed", cam=E, actors=[_actor(JADD, 630, seed=1.7, arm_l=58, arm_r=48)]),
    12: dict(decor="tap_closed", cam=F, actors=[_actor(JADD, 620, seed=1.2, arm_l=64, arm_r=48)]),
    13: dict(decor="lane", cam=A, actors=[_actor(JADD, 630, seed=1.9, arm_l=60, arm_r=46),
                                          _actor(ADIL, 830, seed=1.3, arm_l=52, arm_r=42)]),
    14: dict(decor="lane", cam=B, actors=[_actor(JADD, 620, seed=1.1, arm_l=66, arm_r=48)]),
    15: dict(decor="lane", cam=C, actors=[_actor(ADIL, 660, seed=1.5, arm_l=74, arm_r=46)]),
    16: dict(decor="field", cam=D, actors=[_actor(ADIL, 670, seed=1.8, arm_l=70, arm_r=46)]),
    17: dict(decor="field", cam=E, actors=[_actor(JADD, 620, seed=1.2, arm_l=64, arm_r=48)]),
    18: dict(decor="tap_closed", cam=F, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=44)]),
    19: dict(decor="tap_closed", cam=A, actors=[_actor(ADIL, 650, seed=1.1, arm_l=44, arm_r=40)]),
    20: dict(decor="tap_running", cam=B, actors=[_actor(ADIL, 660, seed=1.7, arm_l=62, arm_r=44)]),
    21: dict(decor="tap_closed", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=52, arm_r=42)]),
    22: dict(decor="tap_closed", cam=D, actors=[_actor(SALIM, 650, seed=1.9, arm_l=58, arm_r=44)]),
    23: dict(decor="tap_closed", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=64, arm_r=44)]),
    24: dict(decor="field", cam=F, actors=[_actor(ADIL, 670, seed=1.5, arm_l=72, arm_r=46)]),
    25: dict(decor="home_room", cam=A, actors=[_actor(UMM, 630, seed=1.8, arm_l=60, arm_r=46)]),
    26: dict(decor="home_room", cam=B, actors=[_actor(JADD, 620, seed=1.2, arm_l=66, arm_r=48)]),
    27: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 670, seed=1.6, arm_l=62, arm_r=44)]),
}


def title_card():
    return tap_running()


def moral_card():
    return home_room()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep73/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
