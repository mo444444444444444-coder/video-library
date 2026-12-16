#!/usr/bin/env python3
"""scenes_ep55.py - «أَبٌ يَتعَبُ مِن أَجلِنا» - the satchel, the water, the plates."""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
ABU = dict(kind="man", s=1.44, fig=dict(robe=hx("#5A6472"), vest=hx("#4A3A2A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))

S = 2.0
BAG = (150, 112, 74)
BAG_D = (116, 84, 54)
TRAY = (206, 196, 172)


def _bag(d, x, y, s=1.0):
    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    d.ellipse(P((x - 44 * s, y - 6), (x + 44 * s, y + 12)), fill=(164, 142, 112))
    d.rectangle(P((x - 38 * s, y - 74 * s), (x + 38 * s, y)), fill=BAG)
    d.rectangle(P((x - 38 * s, y - 52 * s), (x + 38 * s, y - 44 * s)), fill=BAG_D)
    d.arc(P((x - 22 * s, y - 96 * s), (x + 22 * s, y - 58 * s)), 180, 360, fill=BAG_D,
          width=int(6 * S))


def courtyard_bag():
    """The yard with the father's satchel set down by the door."""
    im = courtyard().copy()
    d = ImageDraw.Draw(im)
    _bag(d, 830, GROUND - 4, s=1.25)
    return im


def room_table():
    """The room with a food tray on the low table."""
    im = room().copy()
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    d.ellipse(P((700, 1500), (960, 1540)), fill=(120, 96, 70))
    d.ellipse(P((706, 1452), (954, 1516)), fill=TRAY)
    d.ellipse(P((740, 1462), (920, 1500)), fill=(226, 214, 190))
    d.ellipse(P((790, 1470), (870, 1496)), fill=(196, 158, 92))
    return im


DECOR = dict(courtyard=courtyard, courtyard_bag=courtyard_bag, room=room,
             room_table=room_table, street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

IN = 1450

SCENES = {
    1: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 520, seed=1.1, arm_l=64, arm_r=48),
                                              _actor(ABU, 840, flip=True, seed=1.6, arm_l=40, arm_r=44)]),
    2: dict(decor="courtyard", cam=B, actors=[_actor(ABU, 620, seed=1.2, arm_l=38, arm_r=42)]),
    3: dict(decor="courtyard", cam=C, actors=[_actor(ADIL, 620, seed=1.8, arm_l=76, arm_r=44)]),
    4: dict(decor="courtyard", cam=D, actors=[_actor(ABU, 620, seed=1.1, arm_l=44, arm_r=48)]),
    5: dict(decor="courtyard", cam=E, actors=[_actor(ADIL, 620, seed=1.6, arm_l=44, arm_r=48)]),
    6: dict(decor="courtyard", cam=F, actors=[_actor(ADIL, 620, seed=1.3, arm_l=36, arm_r=40)]),
    7: dict(decor="courtyard_bag", cam=A, actors=[_actor(ADIL, 620, seed=1.9, arm_l=74, arm_r=46)]),
    8: dict(decor="courtyard_bag", cam=B, actors=[_actor(ABU, 620, seed=1.2, arm_l=64, arm_r=48)]),
    9: dict(decor="courtyard", cam=C, actors=[_actor(ADIL, 620, seed=1.7, arm_l=80, arm_r=44)]),
    10: dict(decor="courtyard", cam=D, actors=[_actor(ABU, 620, seed=1.1, arm_l=66, arm_r=48)]),
    11: dict(decor="courtyard", cam=E, actors=[_actor(ADIL, 620, seed=1.5, arm_l=34, arm_r=38)]),
    12: dict(decor="room_table", cam=F, actors=[_actor(UMM, 620, y=IN, seed=1.9, arm_l=70, arm_r=46)]),
    13: dict(decor="room_table", cam=A, actors=[_actor(UMM, 620, y=IN, flip=True, seed=1.2, arm_l=64, arm_r=48)]),
    14: dict(decor="room_table", cam=B, actors=[_actor(ADIL, 620, y=IN, seed=1.6, arm_l=76, arm_r=44)]),
    15: dict(decor="room_table", cam=C, actors=[_actor(ADIL, 560, y=IN, seed=1.1, arm_l=72, arm_r=46),
                                               _actor(ABU, 840, y=IN, flip=True, seed=1.7, arm_l=58, arm_r=54)]),
    16: dict(decor="room_table", cam=D, actors=[_actor(ABU, 620, y=IN, seed=1.3, arm_l=66, arm_r=48)]),
    17: dict(decor="room_table", cam=E, actors=[_actor(ADIL, 620, y=IN, seed=1.8, arm_l=62, arm_r=48)]),
    18: dict(decor="room", cam=F, actors=[_actor(ADIL, 620, y=IN, seed=1.2, arm_l=74, arm_r=46)]),
    19: dict(decor="room", cam=A, actors=[_actor(UMM, 620, y=IN, flip=True, seed=1.6, arm_l=62, arm_r=48)]),
    20: dict(decor="room", cam=B, actors=[_actor(ADIL, 620, y=IN, seed=1.1, arm_l=58, arm_r=54)]),
    21: dict(decor="room", cam=C, actors=[_actor(ADIL, 520, y=IN, seed=1.7, arm_l=68, arm_r=46),
                                         _actor(UMM, 820, y=IN, flip=True, seed=1.2, arm_l=66, arm_r=48)]),
    22: dict(decor="room", cam=D, actors=[_actor(UMM, 620, y=IN, seed=1.5, arm_l=64, arm_r=48)]),
    23: dict(decor="courtyard", cam=E, actors=[_actor(ABU, 480, seed=1.9, arm_l=58, arm_r=54),
                                              _actor(UMM, 700, y=GROUND, flip=True, seed=1.3, arm_l=58, arm_r=54),
                                              _actor(ADIL, 900, y=GROUND, flip=True, seed=1.6, arm_l=56, arm_r=58)]),
    24: dict(decor="courtyard", cam=F, actors=[_actor(ABU, 620, seed=1.1, arm_l=66, arm_r=48)]),
    25: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 620, seed=1.7, arm_l=58, arm_r=54)]),
    26: dict(decor="room", cam=B, actors=[_actor(ADIL, 620, y=IN, seed=1.2, arm_l=30, arm_r=34)]),
    27: dict(decor="courtyard", cam=C, actors=[]),
}


def title_card():
    return courtyard_bag()


def moral_card():
    return courtyard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep55/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
