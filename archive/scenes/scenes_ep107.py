#!/usr/bin/env python3
"""scenes_ep107.py - «أُحافِظُ عَلى أَسْناني» - the brush that waited every night.

A small washroom with a mirror and a cup, the kitchen, the room, the classroom,
the yard, and the night room from plates_night.
"""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep55 import room_table
from scenes_ep77 import kitchen
from plates_night import night_room

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
AKH = dict(kind="boy", s=1.06, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
UKHT = dict(kind="granny", s=1.12, fig=dict(age="girl", dress=hx("#D8C6C0")))
BOY = dict(kind="boy", s=1.14, fig=dict(dress=hx("#E2D8C2"), vest=hx("#5A7A8A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))

S = 2.0
WALL = (214, 200, 176)
TILE = (188, 206, 200)
WOOD = (150, 112, 74)


def bath_shelf():
    """A small washroom: tiled wall, a mirror, a shelf with a cup and a jug."""
    from scenes_ep25 import room as _room
    im = _room().copy()
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    # tiled wall band behind the shelf
    d.rectangle(P((0, 200), (1080, GROUND)), fill=TILE)
    for k in range(1, 11):
        y = 200 + k * 110
        d.rectangle(P((0, y), (1080, y + 4)), fill=(166, 184, 178))
    for k in range(1, 9):
        x = 60 + k * 120
        d.rectangle(P((x, 200), (x + 4, GROUND)), fill=(166, 184, 178))
    # mirror
    d.rounded_rectangle(P((150, 300), (520, 720)), radius=18 * S, fill=(196, 214, 216))
    d.rounded_rectangle(P((172, 322), (498, 698)), radius=12 * S, fill=(226, 238, 240))
    d.polygon(P((196, 690), (300, 340), (360, 340), (232, 690)), fill=(240, 248, 250))
    # plain floor over the room's bed
    d.rectangle(P((0, GROUND - 10), (1080, 1920)), fill=(172, 142, 112))
    d.rectangle(P((0, GROUND - 10), (1080, GROUND + 6)), fill=(150, 122, 96))
    # shelf with the cup and the jug
    d.rectangle(P((560, 640), (980, 664)), fill=WOOD)
    d.rounded_rectangle(P((600, 560), (668, 640)), radius=8 * S, fill=(198, 214, 220))
    for k in range(3):
        d.rectangle(P((612 + k * 18, 548), (618 + k * 18, 566)), fill=(150, 172, 180))
    d.rounded_rectangle(P((740, 540), (820, 640)), radius=10 * S, fill=(176, 198, 206))
    d.rectangle(P((806, 560), (826, 590)), fill=(176, 198, 206))
    return im


def washroom():
    return bath_shelf()


def home_room():
    return room()


def cook_room():
    return kitchen()


def classroom():
    return room_table()


def yard():
    return courtyard()


def room_night():
    return night_room()


DECOR = dict(washroom=washroom, home_room=home_room, cook_room=cook_room,
             classroom=classroom, yard=yard, room_night=room_night)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="cook_room", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=62, arm_r=44)]),
    2: dict(decor="room_night", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=50, arm_r=40)]),
    3: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=48, arm_r=38)]),
    4: dict(decor="home_room", cam=D, actors=[_actor(UMM, 660, seed=1.7, arm_l=64, arm_r=44)]),
    5: dict(decor="home_room", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=52, arm_r=40)]),
    6: dict(decor="home_room", cam=F, actors=[_actor(UMM, 660, seed=1.8, arm_l=62, arm_r=44)]),
    7: dict(decor="washroom", cam=A, actors=[_actor(UMM, 660, seed=1.2, arm_l=66, arm_r=44)]),
    8: dict(decor="washroom", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=42)]),
    9: dict(decor="washroom", cam=C, actors=[_actor(UMM, 660, seed=1.1, arm_l=62, arm_r=44)]),
    10: dict(decor="washroom", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=54, arm_r=40)]),
    11: dict(decor="washroom", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=60, arm_r=44)]),
    12: dict(decor="washroom", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=56, arm_r=42)]),
    13: dict(decor="washroom", cam=A, actors=[_actor(UKHT, 660, seed=1.1, arm_l=64, arm_r=44)]),
    14: dict(decor="washroom", cam=B, actors=[_actor(UKHT, 660, seed=1.6, arm_l=62, arm_r=44)]),
    15: dict(decor="classroom", cam=C, actors=[_actor(BOY, 660, seed=1.2, arm_l=48, arm_r=38)]),
    16: dict(decor="classroom", cam=D, actors=[_actor(BOY, 660, seed=1.7, arm_l=52, arm_r=40)]),
    17: dict(decor="classroom", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=66, arm_r=44)]),
    18: dict(decor="classroom", cam=F, actors=[_actor(BOY, 660, seed=1.8, arm_l=56, arm_r=42)]),
    19: dict(decor="cook_room", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    20: dict(decor="washroom", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=62, arm_r=44)]),
    21: dict(decor="washroom", cam=C, actors=[_actor(ADIL, 660, seed=1.1, arm_l=66, arm_r=44)]),
    22: dict(decor="washroom", cam=D, actors=[_actor(UMM, 660, seed=1.7, arm_l=62, arm_r=44)]),
    23: dict(decor="washroom", cam=E, actors=[_actor(UMM, 660, seed=1.2, arm_l=64, arm_r=46)]),
    24: dict(decor="washroom", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=58, arm_r=42)]),
    25: dict(decor="room_night", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=62, arm_r=44)]),
    26: dict(decor="room_night", cam=B, actors=[_actor(AKH, 660, seed=1.6, arm_l=52, arm_r=40)]),
    27: dict(decor="room_night", cam=C, actors=[_actor(AKH, 660, seed=1.2, arm_l=48, arm_r=38)]),
}


def title_card():
    return washroom()


def moral_card():
    return washroom()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep107/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
