#!/usr/bin/env python3
"""scenes_ep101.py - «أُحافِظُ عَلى كِتابي» - the torn page he mends himself.

The room, the room with the book shelf, the classroom, the school yard.
"""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep55 import room_table

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
AKH = dict(kind="boy", s=1.06, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
BOY = dict(kind="boy", s=1.14, fig=dict(dress=hx("#E2D8C2"), vest=hx("#5A7A8A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
MISS = dict(kind="granny", s=1.32, fig=dict(dress=hx("#C6C0D8")))

S = 2.0
WOOD = (150, 112, 74)
WOOD_D = (118, 86, 58)
BOOKS = [(176, 84, 72), (86, 122, 146), (196, 160, 96), (110, 134, 96), (150, 110, 150)]


def room_shelf():
    """The room with a wooden shelf of books on the wall."""
    im = room().copy()
    d = ImageDraw.Draw(im)
    x0, x1 = 630 * S, 1010 * S
    y = 1010 * S

    def R(*xy):
        return [a * S if isinstance(a, int) else a for a in xy]

    d.rectangle([x0, y, x1, y + 26 * S], fill=WOOD)
    d.rectangle([x0, y + 26 * S, x1, y + 34 * S], fill=WOOD_D)
    for i, col in enumerate(BOOKS):
        bx = x0 + (26 + i * 56) * S
        bh = (120 if i % 2 == 0 else 100) * S
        d.rectangle([bx, y - bh, bx + 40 * S, y], fill=col)
        d.rectangle([bx + 4 * S, y - bh + 12 * S, bx + 36 * S, y - bh + 18 * S], fill=(240, 234, 218))
    bx = x0 + (26 + len(BOOKS) * 56) * S
    d.rectangle([bx, y - 108 * S, bx + 44 * S, y], fill=(226, 218, 198))
    d.rectangle([bx + 5 * S, y - 98 * S, bx + 39 * S, y - 92 * S], fill=(176, 168, 150))
    return im


def home_room():
    return room()


def classroom():
    return room_table()


def yard():
    return courtyard()


DECOR = dict(home_room=home_room, room_shelf=room_shelf, classroom=classroom, yard=yard)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=60, arm_r=42)]),
    2: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=50, arm_r=40)]),
    3: dict(decor="yard", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=72, arm_r=48)]),
    4: dict(decor="home_room", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=58, arm_r=44)]),
    5: dict(decor="home_room", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=46, arm_r=38)]),
    6: dict(decor="home_room", cam=F, actors=[_actor(UMM, 660, seed=1.8, arm_l=62, arm_r=44)]),
    7: dict(decor="home_room", cam=A, actors=[_actor(UMM, 660, seed=1.2, arm_l=64, arm_r=46)]),
    8: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=44, arm_r=36)]),
    9: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=52, arm_r=40)]),
    10: dict(decor="home_room", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=58, arm_r=42)]),
    11: dict(decor="room_shelf", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=60, arm_r=44)]),
    12: dict(decor="classroom", cam=F, actors=[_actor(MISS, 660, seed=1.8, arm_l=66, arm_r=44)]),
    13: dict(decor="classroom", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=42)]),
    14: dict(decor="classroom", cam=B, actors=[_actor(MISS, 660, seed=1.6, arm_l=64, arm_r=46)]),
    15: dict(decor="classroom", cam=C, actors=[_actor(MISS, 660, seed=1.2, arm_l=58, arm_r=44)]),
    16: dict(decor="classroom", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=54, arm_r=40)]),
    17: dict(decor="classroom", cam=E, actors=[_actor(MISS, 660, seed=1.1, arm_l=62, arm_r=44)]),
    18: dict(decor="classroom", cam=F, actors=[_actor(BOY, 660, seed=1.8, arm_l=48, arm_r=38)]),
    19: dict(decor="classroom", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=66, arm_r=44)]),
    20: dict(decor="classroom", cam=B, actors=[_actor(BOY, 660, seed=1.6, arm_l=50, arm_r=40)]),
    21: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=70, arm_r=46)]),
    22: dict(decor="home_room", cam=D, actors=[_actor(UMM, 660, seed=1.7, arm_l=62, arm_r=44)]),
    23: dict(decor="home_room", cam=E, actors=[_actor(UMM, 660, seed=1.2, arm_l=64, arm_r=46)]),
    24: dict(decor="room_shelf", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=58, arm_r=42)]),
    25: dict(decor="room_shelf", cam=A, actors=[_actor(AKH, 660, seed=1.1, arm_l=52, arm_r=40)]),
    26: dict(decor="room_shelf", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=64, arm_r=44)]),
    27: dict(decor="room_shelf", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=60, arm_r=44)]),
}


def title_card():
    return home_room()


def moral_card():
    return room_shelf()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep101/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
