#!/usr/bin/env python3
"""scenes_ep102.py - «آدابُ الطَّعام» - the table manners his grandfather teaches him.

The room with the low meal table, the kitchen, the room, the yard.
"""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep77 import kitchen

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
AKH = dict(kind="boy", s=1.06, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
UKHT = dict(kind="granny", s=1.12, fig=dict(age="girl", dress=hx("#D8C6C0")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
GIDD = dict(kind="man", s=1.34, fig=dict(robe=hx("#E4DECA"), vest=hx("#7A6A52"), head="turban", beard_len="long"))
DAYF = dict(kind="man", s=1.32, fig=dict(robe=hx("#D8D2BE"), vest=hx("#5A6470"), head="cap", beard_len="short"))

S = 2.0
WOOD = (168, 128, 88)
WOOD_D = (128, 94, 64)
BREAD = (226, 188, 122)
BREAD_D = (198, 158, 96)


def room_meal():
    """The room with a low round meal table: bread, a bowl and a jug."""
    im = room().copy()
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    d.ellipse(P((150, GROUND + 34), (930, GROUND + 150)), fill=(120, 92, 66))
    d.ellipse(P((165, GROUND + 4), (915, GROUND + 122)), fill=WOOD)
    d.ellipse(P((188, GROUND + 14), (892, GROUND + 110)), fill=(184, 144, 100))
    d.ellipse(P((300, GROUND + 24), (520, GROUND + 92)), fill=BREAD)
    d.ellipse(P((326, GROUND + 32), (494, GROUND + 84)), fill=BREAD_D)
    d.ellipse(P((580, GROUND + 20), (740, GROUND + 96)), fill=(238, 232, 216))
    d.ellipse(P((596, GROUND + 28), (724, GROUND + 88)), fill=(206, 168, 96))
    d.rounded_rectangle(P((790, GROUND - 26), (866, GROUND + 60)), radius=10 * S, fill=(150, 166, 176))
    d.rectangle(P((838, GROUND - 38), (856, GROUND - 12)), fill=(150, 166, 176))
    return im


def home_room():
    return room()


def cook_room():
    return kitchen()


def yard():
    return courtyard()


DECOR = dict(room_meal=room_meal, home_room=home_room, cook_room=cook_room, yard=yard)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="room_meal", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=62, arm_r=44)]),
    2: dict(decor="room_meal", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=50, arm_r=40)]),
    3: dict(decor="room_meal", cam=C, actors=[_actor(GIDD, 660, seed=1.2, arm_l=66, arm_r=44)]),
    4: dict(decor="room_meal", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=48, arm_r=38)]),
    5: dict(decor="room_meal", cam=E, actors=[_actor(GIDD, 660, seed=1.1, arm_l=58, arm_r=42)]),
    6: dict(decor="room_meal", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=56, arm_r=42)]),
    7: dict(decor="room_meal", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=64, arm_r=46)]),
    8: dict(decor="room_meal", cam=B, actors=[_actor(UKHT, 660, seed=1.6, arm_l=60, arm_r=44)]),
    9: dict(decor="room_meal", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=70, arm_r=46)]),
    10: dict(decor="room_meal", cam=D, actors=[_actor(UMM, 660, seed=1.7, arm_l=62, arm_r=44)]),
    11: dict(decor="room_meal", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    12: dict(decor="room_meal", cam=F, actors=[_actor(UMM, 660, seed=1.8, arm_l=64, arm_r=46)]),
    13: dict(decor="room_meal", cam=A, actors=[_actor(AKH, 660, seed=1.1, arm_l=52, arm_r=40)]),
    14: dict(decor="room_meal", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=48, arm_r=38)]),
    15: dict(decor="room_meal", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=66, arm_r=44)]),
    16: dict(decor="room_meal", cam=D, actors=[_actor(AKH, 660, seed=1.7, arm_l=56, arm_r=42)]),
    17: dict(decor="room_meal", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=44, arm_r=36)]),
    18: dict(decor="room_meal", cam=F, actors=[_actor(GIDD, 660, seed=1.8, arm_l=60, arm_r=44)]),
    19: dict(decor="room_meal", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    20: dict(decor="cook_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=66, arm_r=46)]),
    21: dict(decor="cook_room", cam=C, actors=[_actor(UKHT, 660, seed=1.1, arm_l=62, arm_r=44)]),
    22: dict(decor="cook_room", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=58, arm_r=42)]),
    23: dict(decor="room_meal", cam=E, actors=[_actor(UMM, 660, seed=1.2, arm_l=64, arm_r=46)]),
    24: dict(decor="room_meal", cam=F, actors=[_actor(UMM, 660, seed=1.8, arm_l=62, arm_r=44)]),
    25: dict(decor="room_meal", cam=A, actors=[_actor(DAYF, 660, seed=1.1, arm_l=58, arm_r=42)]),
    26: dict(decor="room_meal", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=50, arm_r=40)]),
    27: dict(decor="room_meal", cam=C, actors=[_actor(DAYF, 660, seed=1.2, arm_l=64, arm_r=44)]),
}


def title_card():
    return room_meal()


def moral_card():
    return room_meal()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep102/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
