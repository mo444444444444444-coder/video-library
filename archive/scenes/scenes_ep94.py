#!/usr/bin/env python3
"""scenes_ep94.py - «الصِّدقُ في التِّجارَة» - the extra dirham in the box.

The shop, the lane, and the money box on the counter.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep36 import street_morning
from scenes_ep47 import dukkan_box
from scenes_ep51 import dukkan_dates

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))
UMM = dict(kind="granny", s=1.32, fig=dict(dress=hx("#C6BEAC")))
RAJUL = dict(kind="man", s=1.46, fig=dict(robe=hx("#54606E"), vest=hx("#3A2E24")))
WALAD = dict(kind="boy", s=1.14, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))


def shop():
    """The shop counter with the dates."""
    return dukkan_dates()


def shop_box():
    """The shop with the money box on the counter."""
    return dukkan_box()


def lane():
    """The lane."""
    return street_morning()


DECOR = dict(shop=shop, shop_box=shop_box, lane=lane)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="lane", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=58, arm_r=42)]),
    2: dict(decor="shop", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=62, arm_r=44)]),
    3: dict(decor="shop", cam=C, actors=[_actor(UMM, 640, seed=1.2, arm_l=56, arm_r=42)]),
    4: dict(decor="shop", cam=D, actors=[_actor(ADIL, 620, seed=1.7, arm_l=60, arm_r=44)]),
    5: dict(decor="shop", cam=E, actors=[_actor(UMM, 640, seed=1.1, arm_l=54, arm_r=42)]),
    6: dict(decor="shop", cam=F, actors=[_actor(ADIL, 620, seed=1.8, arm_l=66, arm_r=46)]),
    7: dict(decor="shop", cam=A, actors=[_actor(JADD, 620, seed=1.2, arm_l=62, arm_r=46)]),
    8: dict(decor="shop_box", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=58, arm_r=42)]),
    9: dict(decor="shop_box", cam=C, actors=[_actor(ADIL, 620, seed=1.1, arm_l=52, arm_r=40)]),
    10: dict(decor="shop_box", cam=D, actors=[_actor(ADIL, 620, seed=1.8, arm_l=48, arm_r=38)]),
    11: dict(decor="shop_box", cam=E, actors=[_actor(ADIL, 620, seed=1.2, arm_l=50, arm_r=40)]),
    12: dict(decor="shop_box", cam=F, actors=[_actor(ADIL, 620, seed=1.7, arm_l=46, arm_r=38)]),
    13: dict(decor="shop", cam=A, actors=[_actor(RAJUL, 620, seed=1.1, arm_l=60, arm_r=44)]),
    14: dict(decor="shop", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=64, arm_r=44)]),
    15: dict(decor="shop", cam=C, actors=[_actor(RAJUL, 620, seed=1.2, arm_l=62, arm_r=46)]),
    16: dict(decor="shop", cam=D, actors=[_actor(JADD, 620, seed=1.8, arm_l=64, arm_r=46)]),
    17: dict(decor="shop", cam=E, actors=[_actor(ADIL, 620, seed=1.1, arm_l=58, arm_r=42)]),
    18: dict(decor="shop", cam=F, actors=[_actor(UMM, 640, seed=1.7, arm_l=56, arm_r=42)]),
    19: dict(decor="shop", cam=A, actors=[_actor(ADIL, 620, seed=1.2, arm_l=60, arm_r=44)]),
    20: dict(decor="shop", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=62, arm_r=44)]),
    21: dict(decor="shop", cam=C, actors=[_actor(JADD, 620, seed=1.1, arm_l=64, arm_r=46)]),
    22: dict(decor="shop", cam=D, actors=[_actor(WALAD, 660, seed=1.8, arm_l=56, arm_r=42)]),
    23: dict(decor="shop", cam=E, actors=[_actor(ADIL, 620, seed=1.2, arm_l=66, arm_r=46)]),
    24: dict(decor="shop", cam=F, actors=[_actor(WALAD, 660, seed=1.7, arm_l=58, arm_r=42)]),
    25: dict(decor="shop", cam=A, actors=[_actor(ADIL, 620, seed=1.1, arm_l=60, arm_r=44)]),
    26: dict(decor="lane", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=56, arm_r=42)]),
    27: dict(decor="shop_box", cam=C, actors=[_actor(ADIL, 620, seed=1.2, arm_l=58, arm_r=42)]),
}


def title_card():
    return shop()


def moral_card():
    return shop_box()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep94/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
