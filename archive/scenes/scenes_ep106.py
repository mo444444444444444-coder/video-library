#!/usr/bin/env python3
"""scenes_ep106.py - «الحَصادُ مَعًا» - the wheat harvest with his grandfather.

The field at dawn, the hot noon field, the furrows, the yard, the room, and the
field at dusk when it is done.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep31 import field_day, field_noon_tired, field_furrows, field_dusk

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
AKH = dict(kind="boy", s=1.06, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
BOY = dict(kind="boy", s=1.14, fig=dict(dress=hx("#E2D8C2"), vest=hx("#5A7A8A")))
BOY2 = dict(kind="boy", s=1.20, fig=dict(dress=hx("#DCD6C0"), vest=hx("#8A5A4A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
GIDD = dict(kind="man", s=1.34, fig=dict(robe=hx("#E4DECA"), vest=hx("#7A6A52"), head="turban", beard_len="long"))
GAR = dict(kind="man", s=1.32, fig=dict(robe=hx("#DED8C4"), vest=hx("#6A7268"), head="cap", beard_len="short"))


def dawn_field():
    return field_day()


def noon_field():
    return field_noon_tired()


def furrows():
    return field_furrows()


def dusk_field():
    return field_dusk()


def yard():
    return courtyard()


def home_room():
    return room()


DECOR = dict(dawn_field=dawn_field, noon_field=noon_field, furrows=furrows,
             dusk_field=dusk_field, yard=yard, home_room=home_room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="dawn_field", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=62, arm_r=44)]),
    2: dict(decor="dawn_field", cam=B, actors=[_actor(GIDD, 660, seed=1.6, arm_l=58, arm_r=42)]),
    3: dict(decor="dawn_field", cam=C, actors=[_actor(GIDD, 660, seed=1.2, arm_l=72, arm_r=48)]),
    4: dict(decor="dawn_field", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=66, arm_r=44)]),
    5: dict(decor="noon_field", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=50, arm_r=40)]),
    6: dict(decor="noon_field", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=44, arm_r=36)]),
    7: dict(decor="noon_field", cam=A, actors=[_actor(GIDD, 660, seed=1.2, arm_l=60, arm_r=44)]),
    8: dict(decor="noon_field", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=48, arm_r=38)]),
    9: dict(decor="furrows", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=56, arm_r=42)]),
    10: dict(decor="furrows", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=52, arm_r=40)]),
    11: dict(decor="furrows", cam=E, actors=[_actor(GIDD, 660, seed=1.2, arm_l=64, arm_r=46)]),
    12: dict(decor="furrows", cam=F, actors=[_actor(GAR, 660, seed=1.8, arm_l=58, arm_r=42)]),
    13: dict(decor="furrows", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=62, arm_r=44)]),
    14: dict(decor="furrows", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=66, arm_r=44)]),
    15: dict(decor="furrows", cam=C, actors=[_actor(BOY, 660, seed=1.2, arm_l=70, arm_r=46)]),
    16: dict(decor="furrows", cam=D, actors=[_actor(BOY2, 660, seed=1.7, arm_l=68, arm_r=46)]),
    17: dict(decor="dawn_field", cam=E, actors=[_actor(GIDD, 660, seed=1.1, arm_l=62, arm_r=44)]),
    18: dict(decor="dusk_field", cam=F, actors=[_actor(GIDD, 660, seed=1.8, arm_l=60, arm_r=44)]),
    19: dict(decor="dusk_field", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=56, arm_r=42)]),
    20: dict(decor="dusk_field", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=48, arm_r=38)]),
    21: dict(decor="dusk_field", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=52, arm_r=40)]),
    22: dict(decor="dusk_field", cam=D, actors=[_actor(GIDD, 660, seed=1.7, arm_l=64, arm_r=46)]),
    23: dict(decor="yard", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    24: dict(decor="home_room", cam=F, actors=[_actor(UMM, 660, seed=1.8, arm_l=62, arm_r=44)]),
    25: dict(decor="home_room", cam=A, actors=[_actor(UMM, 660, seed=1.1, arm_l=64, arm_r=46)]),
    26: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=42)]),
    27: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=50, arm_r=40)]),
}


def title_card():
    return dawn_field()


def moral_card():
    return dusk_field()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep106/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
