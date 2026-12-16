#!/usr/bin/env python3
"""scenes_ep58.py - «أَدَبُ الطَّعام» - the plate he filled and could not finish."""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning
from scenes_ep55 import room_table

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))
GUEST = dict(kind="man", s=1.42, fig=dict(robe=hx("#5A6472"), vest=hx("#3E4A3A")))

S = 2.0
CRUST = (206, 168, 106)
CRUST_D = (172, 134, 80)
CUP = (222, 214, 196)


def room_bread():
    """The room with a piece of bread dropped on the floor by the table."""
    im = room_table().copy()
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    # a chunk of flat bread lying on the floor beside the table
    d.ellipse(P((672, GROUND + 2), (808, GROUND + 26)), fill=(146, 122, 94))
    d.polygon(P((686, GROUND + 10), (700, GROUND - 16), (776, GROUND - 22),
                (796, GROUND + 6), (742, GROUND + 20)), fill=CRUST)
    d.polygon(P((712, GROUND + 4), (722, GROUND - 10), (766, GROUND - 14),
                (774, GROUND + 4), (738, GROUND + 12)), fill=CRUST_D)
    return im


def room_table_guest():
    """The room with the tray plus a second plate and a cup for the guest."""
    im = room_table().copy()
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    # a second place setting on the table, beside the tray
    d.ellipse(P((880, 1400), (1040, 1462)), fill=(226, 214, 190))
    d.ellipse(P((920, 1412), (1000, 1450)), fill=(196, 158, 92))
    d.ellipse(P((930, 1348), (992, 1392)), fill=CUP)
    d.rectangle(P((942, 1338), (982, 1352)), fill=CUP)
    return im


DECOR = dict(room_table=room_table, room_bread=room_bread,
             room_table_guest=room_table_guest, courtyard=courtyard,
             street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="room_table", cam=A, actors=[_actor(ADIL, 560, seed=1.1, arm_l=62, arm_r=48),
                                               _actor(UMM, 880, flip=True, seed=1.6, arm_l=52, arm_r=44)]),
    2: dict(decor="room_table", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=78, arm_r=44)]),
    3: dict(decor="room_table", cam=C, actors=[_actor(UMM, 620, seed=1.2, arm_l=58, arm_r=46)]),
    4: dict(decor="room_table", cam=D, actors=[_actor(ADIL, 620, seed=1.8, arm_l=64, arm_r=48)]),
    5: dict(decor="room_table", cam=E, actors=[_actor(ADIL, 620, seed=1.1, arm_l=84, arm_r=44)]),
    6: dict(decor="room_table", cam=F, actors=[_actor(UMM, 620, seed=1.5, arm_l=56, arm_r=46)]),
    7: dict(decor="room_table", cam=A, actors=[_actor(ADIL, 620, seed=1.3, arm_l=72, arm_r=46)]),
    8: dict(decor="room_table", cam=B, actors=[_actor(ADIL, 620, seed=1.9, arm_l=40, arm_r=44)]),
    9: dict(decor="room_bread", cam=C, actors=[_actor(ADIL, 560, seed=1.2, arm_l=46, arm_r=40)]),
    10: dict(decor="room_table", cam=D, actors=[_actor(JADD, 620, seed=1.6, arm_l=44, arm_r=48)]),
    11: dict(decor="room_table", cam=E, actors=[_actor(JADD, 620, seed=1.1, arm_l=62, arm_r=48)]),
    12: dict(decor="room_table", cam=F, actors=[_actor(ADIL, 620, seed=1.7, arm_l=52, arm_r=44)]),
    13: dict(decor="room_table", cam=A, actors=[_actor(JADD, 620, seed=1.2, arm_l=66, arm_r=48)]),
    14: dict(decor="room_table", cam=B, actors=[_actor(ADIL, 620, seed=1.8, arm_l=48, arm_r=44)]),
    15: dict(decor="room_table", cam=C, actors=[_actor(JADD, 620, seed=1.4, arm_l=70, arm_r=46)]),
    16: dict(decor="room_table", cam=D, actors=[_actor(ADIL, 620, seed=1.1, arm_l=36, arm_r=40)]),
    17: dict(decor="room_table", cam=E, actors=[_actor(JADD, 620, seed=1.9, arm_l=58, arm_r=52)]),
    18: dict(decor="room_table", cam=F, actors=[_actor(ADIL, 620, seed=1.3, arm_l=54, arm_r=44)]),
    19: dict(decor="room_bread", cam=A, actors=[_actor(ADIL, 560, seed=1.6, arm_l=78, arm_r=44)]),
    20: dict(decor="room_table", cam=B, actors=[_actor(ADIL, 560, seed=1.1, arm_l=44, arm_r=40),
                                               _actor(UMM, 880, flip=True, seed=1.7, arm_l=56, arm_r=46)]),
    21: dict(decor="room_table", cam=C, actors=[_actor(ADIL, 620, seed=1.7, arm_l=52, arm_r=44)]),
    22: dict(decor="room_table", cam=D, actors=[_actor(ADIL, 620, seed=1.2, arm_l=64, arm_r=48)]),
    23: dict(decor="room_table", cam=E, actors=[_actor(UMM, 620, seed=1.9, arm_l=54, arm_r=46)]),
    24: dict(decor="room_table", cam=F, actors=[_actor(ADIL, 620, seed=1.4, arm_l=46, arm_r=42)]),
    25: dict(decor="room_table", cam=A, actors=[_actor(ADIL, 620, seed=1.1, arm_l=58, arm_r=44)]),
    26: dict(decor="room_table_guest", cam=B, actors=[_actor(ADIL, 560, seed=1.6, arm_l=76, arm_r=44),
                                                     _actor(GUEST, 880, flip=True, seed=1.2, arm_l=44, arm_r=48)]),
    27: dict(decor="room_table", cam=C, actors=[]),
}


def title_card():
    return room_table()


def moral_card():
    return room_table()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep58/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
