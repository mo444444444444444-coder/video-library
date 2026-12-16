#!/usr/bin/env python3
"""scenes_ep103.py - «نَظافَةُ الحَيِّ» - the lane he learns to keep clean.

The lane in the morning, the bakery, the lane at dusk with the new bins.
"""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep36 import _base, street_morning, bakery

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
BOY = dict(kind="boy", s=1.14, fig=dict(dress=hx("#E2D8C2"), vest=hx("#5A7A8A")))
BAKER = dict(kind="man", s=1.34, fig=dict(robe=hx("#E8E2CE"), vest=hx("#B08A5A"), head="cap", beard_len="short"))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
GIDD = dict(kind="man", s=1.34, fig=dict(robe=hx("#E4DECA"), vest=hx("#7A6A52"), head="turban", beard_len="long"))
AJOZ = dict(kind="granny", s=1.24, fig=dict(dress=hx("#C2BCCE")))

S = 2.0
BIN = (86, 118, 96)
BIN_D = (66, 94, 76)
LID = (110, 144, 118)


def _bins(im):
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    for bx in (250, 780):
        d.ellipse(P((bx - 70, GROUND + 4), (bx + 80, GROUND + 34)), fill=(70, 62, 56))
        d.rounded_rectangle(P((bx - 58, GROUND - 132), (bx + 62, GROUND + 6)), radius=10 * S, fill=BIN)
        d.rectangle(P((bx - 58, GROUND - 96), (bx + 62, GROUND - 88)), fill=BIN_D)
        d.rounded_rectangle(P((bx - 66, GROUND - 150), (bx + 70, GROUND - 128)), radius=8 * S, fill=LID)
        d.rectangle(P((bx - 20, GROUND - 166), (bx + 24, GROUND - 148)), fill=LID)
    return im


def lane():
    return street_morning()


def furn():
    return bakery()


def lane_clean():
    """The lane at dusk with the two new bins."""
    return _bins(_base("sunset", 2501).img)


def yard():
    return courtyard()


DECOR = dict(lane=lane, furn=furn, lane_clean=lane_clean, yard=yard)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="lane", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=62, arm_r=44)]),
    2: dict(decor="lane", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=50, arm_r=40)]),
    3: dict(decor="furn", cam=C, actors=[_actor(BAKER, 660, seed=1.2, arm_l=58, arm_r=42)]),
    4: dict(decor="furn", cam=D, actors=[_actor(BAKER, 660, seed=1.7, arm_l=66, arm_r=46)]),
    5: dict(decor="furn", cam=E, actors=[_actor(BAKER, 660, seed=1.1, arm_l=62, arm_r=44)]),
    6: dict(decor="lane", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=44, arm_r=36)]),
    7: dict(decor="lane", cam=A, actors=[_actor(GIDD, 660, seed=1.2, arm_l=60, arm_r=44)]),
    8: dict(decor="lane", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=52, arm_r=40)]),
    9: dict(decor="lane", cam=C, actors=[_actor(GIDD, 660, seed=1.1, arm_l=64, arm_r=46)]),
    10: dict(decor="lane", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=56, arm_r=42)]),
    11: dict(decor="lane", cam=E, actors=[_actor(ADIL, 660, seed=1.2, arm_l=48, arm_r=38)]),
    12: dict(decor="lane", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=58, arm_r=42)]),
    13: dict(decor="lane", cam=A, actors=[_actor(BOY, 660, seed=1.1, arm_l=70, arm_r=46)]),
    14: dict(decor="lane", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=66, arm_r=44)]),
    15: dict(decor="lane", cam=C, actors=[_actor(BOY, 660, seed=1.2, arm_l=52, arm_r=40)]),
    16: dict(decor="lane", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=64, arm_r=44)]),
    17: dict(decor="lane", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=42)]),
    18: dict(decor="lane_clean", cam=F, actors=[_actor(BAKER, 660, seed=1.8, arm_l=60, arm_r=44)]),
    19: dict(decor="lane_clean", cam=A, actors=[_actor(BOY, 660, seed=1.2, arm_l=56, arm_r=42)]),
    20: dict(decor="lane_clean", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=42)]),
    21: dict(decor="lane_clean", cam=C, actors=[_actor(AJOZ, 660, seed=1.1, arm_l=62, arm_r=44)]),
    22: dict(decor="lane_clean", cam=D, actors=[_actor(AJOZ, 660, seed=1.7, arm_l=60, arm_r=44)]),
    23: dict(decor="lane_clean", cam=E, actors=[_actor(BAKER, 660, seed=1.2, arm_l=64, arm_r=46)]),
    24: dict(decor="lane_clean", cam=F, actors=[_actor(UMM, 660, seed=1.8, arm_l=62, arm_r=44)]),
    25: dict(decor="lane_clean", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=56, arm_r=42)]),
    26: dict(decor="lane_clean", cam=B, actors=[_actor(UMM, 660, seed=1.6, arm_l=60, arm_r=44)]),
    27: dict(decor="lane_clean", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
}


def title_card():
    return lane()


def moral_card():
    return lane_clean()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep103/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
