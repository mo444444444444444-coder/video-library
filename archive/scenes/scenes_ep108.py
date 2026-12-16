#!/usr/bin/env python3
"""scenes_ep108.py - «لا نُضيِّعُ الخُبز» - the loaf he threw away and learned to save.

The kitchen, the bakery, the room, the yard, and a pantry shelf of jars and bread.
"""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import bakery
from scenes_ep77 import kitchen

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
BAKER = dict(kind="man", s=1.34, fig=dict(robe=hx("#E8E2CE"), vest=hx("#B08A5A"), head="cap", beard_len="short"))
GAR = dict(kind="man", s=1.30, fig=dict(robe=hx("#DCD2BC"), vest=hx("#6A6A72"), head="turban", beard_len="long"))

S = 2.0
WOOD = (150, 112, 74)
WOOD_D = (120, 88, 60)


def pantry_shelf():
    """A pantry shelf: jars, a bread basket and a cloth, on a warm wall."""
    from scenes_ep25 import room as _room
    im = _room().copy()
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    # plain wall and floor over the room's furniture
    d.rectangle(P((0, 0), (1080, GROUND)), fill=(206, 184, 152))
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=(170, 138, 108))
    d.rectangle(P((0, GROUND - 8), (1080, GROUND + 10)), fill=(146, 116, 90))
    # two shelves
    for sy in (700, 1010):
        d.rectangle(P((120, sy), (960, sy + 26)), fill=WOOD)
        d.rectangle(P((120, sy + 26), (960, sy + 34)), fill=WOOD_D)
    # jars on the top shelf
    for i, col in enumerate([(198, 150, 96), (176, 120, 92), (150, 168, 120), (206, 176, 120)]):
        x = 200 + i * 150
        d.rounded_rectangle(P((x, 560), (x + 96, 700)), radius=10 * S, fill=col)
        d.rounded_rectangle(P((x + 8, 520), (x + 88, 566)), radius=8 * S, fill=(226, 214, 190))
    # bread basket and cloth on the lower shelf
    d.ellipse(P((250, 900), (560, 1014)), fill=(186, 150, 104))
    for i in range(3):
        d.ellipse(P((280 + i * 90, 866), (392 + i * 90, 940)), fill=(226, 186, 122))
    d.rectangle(P((640, 916), (900, 1012)), fill=(238, 230, 212))
    d.rectangle(P((640, 916), (900, 940)), fill=(214, 204, 184))
    return im


def pantry():
    return pantry_shelf()


def cook_room():
    return kitchen()


def furn():
    return bakery()


def home_room():
    return room()


def yard():
    return courtyard()


DECOR = dict(pantry=pantry_shelf, cook_room=cook_room, furn=furn, home_room=home_room, yard=yard)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="cook_room", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=62, arm_r=44)]),
    2: dict(decor="cook_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=50, arm_r=40)]),
    3: dict(decor="cook_room", cam=C, actors=[_actor(UMM, 660, seed=1.2, arm_l=64, arm_r=44)]),
    4: dict(decor="cook_room", cam=D, actors=[_actor(UMM, 660, seed=1.7, arm_l=62, arm_r=44)]),
    5: dict(decor="cook_room", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=48, arm_r=38)]),
    6: dict(decor="cook_room", cam=F, actors=[_actor(UMM, 660, seed=1.8, arm_l=64, arm_r=46)]),
    7: dict(decor="cook_room", cam=A, actors=[_actor(UMM, 660, seed=1.2, arm_l=66, arm_r=44)]),
    8: dict(decor="furn", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=42)]),
    9: dict(decor="furn", cam=C, actors=[_actor(BAKER, 660, seed=1.1, arm_l=66, arm_r=44)]),
    10: dict(decor="furn", cam=D, actors=[_actor(BAKER, 660, seed=1.7, arm_l=62, arm_r=44)]),
    11: dict(decor="furn", cam=E, actors=[_actor(UMM, 660, seed=1.2, arm_l=64, arm_r=46)]),
    12: dict(decor="pantry", cam=F, actors=[_actor(UMM, 660, seed=1.8, arm_l=60, arm_r=44)]),
    13: dict(decor="pantry", cam=A, actors=[_actor(UMM, 660, seed=1.1, arm_l=62, arm_r=44)]),
    14: dict(decor="cook_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=56, arm_r=42)]),
    15: dict(decor="cook_room", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    16: dict(decor="cook_room", cam=D, actors=[_actor(UMM, 660, seed=1.7, arm_l=62, arm_r=44)]),
    17: dict(decor="cook_room", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=64, arm_r=44)]),
    18: dict(decor="cook_room", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=52, arm_r=40)]),
    19: dict(decor="yard", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    20: dict(decor="yard", cam=B, actors=[_actor(GAR, 660, seed=1.6, arm_l=62, arm_r=44)]),
    21: dict(decor="pantry", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=50, arm_r=40)]),
    22: dict(decor="pantry", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=48, arm_r=38)]),
    23: dict(decor="pantry", cam=E, actors=[_actor(UMM, 660, seed=1.2, arm_l=64, arm_r=44)]),
    24: dict(decor="pantry", cam=F, actors=[_actor(UMM, 660, seed=1.8, arm_l=62, arm_r=44)]),
    25: dict(decor="cook_room", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=60, arm_r=44)]),
    26: dict(decor="cook_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=56, arm_r=42)]),
    27: dict(decor="pantry", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
}


def title_card():
    return furn()


def moral_card():
    return pantry_shelf()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep108/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
