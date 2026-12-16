#!/usr/bin/env python3
"""scenes_ep76.py - «الاِعتِذارُ عِندَ الخَطَأ» - the kite string Adil stepped on.

The courtyard with the kite up and then down (ep52's approved decors), the plain
courtyard, the lane to Salim's house, and the room where the grandfather talks.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning
from scenes_ep52 import courtyard_kite, courtyard_kite_down

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))


def yard_kite():
    """The courtyard with the paper kite in the air."""
    return courtyard_kite()


def yard_kite_down():
    """The same courtyard with the kite down."""
    return courtyard_kite_down()


def yard():
    """The plain courtyard where Adil sits alone."""
    return courtyard()


def lane():
    """The lane to Salim's house."""
    return street_morning()


def home_room():
    """The room where the grandfather sits down beside him."""
    return room()


DECOR = dict(yard_kite=yard_kite, yard_kite_down=yard_kite_down, yard=yard,
             lane=lane, home_room=home_room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="yard_kite", cam=A, actors=[_actor(SALIM, 660, seed=1.1, arm_l=76, arm_r=48)]),
    2: dict(decor="yard_kite", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=78, arm_r=52)]),
    3: dict(decor="yard_kite_down", cam=C, actors=[_actor(ADIL, 650, seed=1.2, arm_l=44, arm_r=40)]),
    4: dict(decor="yard_kite_down", cam=D, actors=[_actor(SALIM, 660, seed=1.7, arm_l=66, arm_r=44)]),
    5: dict(decor="yard_kite_down", cam=E, actors=[_actor(ADIL, 650, seed=1.1, arm_l=48, arm_r=42)]),
    6: dict(decor="yard_kite_down", cam=F, actors=[_actor(SALIM, 660, seed=1.8, arm_l=58, arm_r=44)]),
    7: dict(decor="yard_kite_down", cam=A, actors=[_actor(SALIM, 650, seed=1.2, arm_l=62, arm_r=44)]),
    8: dict(decor="yard_kite_down", cam=B, actors=[_actor(ADIL, 660, seed=1.5, arm_l=40, arm_r=38)]),
    9: dict(decor="yard_kite_down", cam=C, actors=[_actor(SALIM, 660, seed=1.9, arm_l=54, arm_r=42)]),
    10: dict(decor="yard", cam=D, actors=[_actor(ADIL, 660, seed=1.1, arm_l=42, arm_r=40)]),
    11: dict(decor="yard", cam=E, actors=[_actor(ADIL, 650, seed=1.6, arm_l=44, arm_r=40)]),
    12: dict(decor="yard", cam=F, actors=[_actor(ADIL, 660, seed=1.2, arm_l=46, arm_r=40)]),
    13: dict(decor="yard", cam=A, actors=[_actor(JADD, 630, seed=1.7, arm_l=58, arm_r=46)]),
    14: dict(decor="yard", cam=B, actors=[_actor(JADD, 620, seed=1.1, arm_l=62, arm_r=46)]),
    15: dict(decor="yard", cam=C, actors=[_actor(ADIL, 660, seed=1.8, arm_l=52, arm_r=42)]),
    16: dict(decor="yard", cam=D, actors=[_actor(JADD, 620, seed=1.2, arm_l=64, arm_r=48)]),
    17: dict(decor="yard", cam=E, actors=[_actor(ADIL, 660, seed=1.5, arm_l=56, arm_r=42)]),
    18: dict(decor="yard", cam=F, actors=[_actor(JADD, 620, seed=1.9, arm_l=66, arm_r=48)]),
    19: dict(decor="yard", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=44, arm_r=40)]),
    20: dict(decor="yard", cam=B, actors=[_actor(JADD, 620, seed=1.6, arm_l=60, arm_r=46)]),
    21: dict(decor="lane", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=56, arm_r=42)]),
    22: dict(decor="yard_kite_down", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=62, arm_r=44)]),
    23: dict(decor="yard_kite_down", cam=E, actors=[_actor(ADIL, 650, seed=1.1, arm_l=58, arm_r=42)]),
    24: dict(decor="yard_kite_down", cam=F, actors=[_actor(SALIM, 660, seed=1.8, arm_l=52, arm_r=42)]),
    25: dict(decor="yard_kite_down", cam=A, actors=[_actor(SALIM, 650, seed=1.2, arm_l=68, arm_r=46)]),
    26: dict(decor="yard_kite_down", cam=B, actors=[_actor(ADIL, 660, seed=1.5, arm_l=70, arm_r=46)]),
    27: dict(decor="yard_kite", cam=C, actors=[_actor(SALIM, 660, seed=1.9, arm_l=74, arm_r=48)]),
}


def title_card():
    return yard_kite()


def moral_card():
    return yard_kite()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep76/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
