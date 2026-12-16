#!/usr/bin/env python3
"""scenes_ep61.py - «رِفقًا بِالصَّغير» - the little boy he made room for."""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep36 import street_morning, street_sunset
from scenes_ep60 import courtyard_ball

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))
SALIM = dict(kind="boy", s=0.92, fig=dict(dress=hx("#F2EEDC"), vest=hx("#8C7AB0")))
KID = dict(kind="boy", s=1.16, fig=dict(dress=hx("#E8E2CE"), vest=hx("#5A6E8C")))

DECOR = dict(courtyard=courtyard, courtyard_ball=courtyard_ball,
             street_morning=street_morning, street_sunset=street_sunset)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 520, seed=1.1, arm_l=74, arm_r=46),
                                              _actor(KID, 840, flip=True, seed=1.6, arm_l=48, arm_r=44)]),
    2: dict(decor="courtyard", cam=B, actors=[_actor(SALIM, 600, seed=1.2, arm_l=42, arm_r=40)]),
    3: dict(decor="courtyard", cam=C, actors=[_actor(SALIM, 600, seed=1.8, arm_l=54, arm_r=44)]),
    4: dict(decor="courtyard", cam=D, actors=[_actor(ADIL, 620, seed=1.1, arm_l=62, arm_r=46)]),
    5: dict(decor="courtyard_ball", cam=E, actors=[_actor(ADIL, 600, seed=1.5, arm_l=80, arm_r=44)]),
    6: dict(decor="courtyard_ball", cam=F, actors=[_actor(SALIM, 600, seed=1.3, arm_l=36, arm_r=38)]),
    7: dict(decor="courtyard", cam=A, actors=[_actor(JADD, 620, seed=1.9, arm_l=58, arm_r=48)]),
    8: dict(decor="courtyard", cam=B, actors=[_actor(ADIL, 620, seed=1.2, arm_l=52, arm_r=44)]),
    9: dict(decor="courtyard", cam=C, actors=[_actor(JADD, 620, seed=1.6, arm_l=62, arm_r=48)]),
    10: dict(decor="courtyard", cam=D, actors=[_actor(JADD, 620, seed=1.1, arm_l=56, arm_r=46)]),
    11: dict(decor="courtyard", cam=E, actors=[_actor(ADIL, 620, seed=1.7, arm_l=40, arm_r=40)]),
    12: dict(decor="courtyard", cam=F, actors=[_actor(ADIL, 560, seed=1.2, arm_l=46, arm_r=42)]),
    13: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 560, seed=1.8, arm_l=52, arm_r=44)]),
    14: dict(decor="courtyard", cam=B, actors=[_actor(SALIM, 600, seed=1.1, arm_l=44, arm_r=40)]),
    15: dict(decor="courtyard_ball", cam=C, actors=[_actor(ADIL, 560, seed=1.6, arm_l=62, arm_r=44)]),
    16: dict(decor="courtyard", cam=D, actors=[_actor(ADIL, 560, seed=1.3, arm_l=58, arm_r=44)]),
    17: dict(decor="courtyard", cam=E, actors=[_actor(ADIL, 540, seed=1.9, arm_l=54, arm_r=44),
                                              _actor(SALIM, 800, flip=True, seed=1.2, arm_l=42, arm_r=40)]),
    18: dict(decor="courtyard_ball", cam=F, actors=[_actor(SALIM, 600, seed=1.1, arm_l=76, arm_r=44)]),
    19: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 620, seed=1.5, arm_l=58, arm_r=44)]),
    20: dict(decor="street_sunset", cam=B, actors=[_actor(ADIL, 540, seed=1.2, arm_l=64, arm_r=44),
                                                  _actor(SALIM, 800, flip=True, seed=1.8, arm_l=48, arm_r=42)]),
    21: dict(decor="courtyard", cam=C, actors=[_actor(SALIM, 600, seed=1.1, arm_l=52, arm_r=42)]),
    22: dict(decor="courtyard", cam=D, actors=[_actor(JADD, 620, seed=1.6, arm_l=56, arm_r=48)]),
    23: dict(decor="courtyard", cam=E, actors=[_actor(ADIL, 620, seed=1.3, arm_l=50, arm_r=44)]),
    24: dict(decor="courtyard_ball", cam=F, actors=[_actor(SALIM, 600, seed=1.9, arm_l=58, arm_r=42)]),
    25: dict(decor="courtyard", cam=A, actors=[_actor(SALIM, 600, seed=1.2, arm_l=66, arm_r=44)]),
    26: dict(decor="courtyard", cam=B, actors=[_actor(ADIL, 520, seed=1.6, arm_l=60, arm_r=44),
                                              _actor(SALIM, 800, flip=True, seed=1.1, arm_l=50, arm_r=42)]),
    27: dict(decor="street_sunset", cam=C, actors=[]),
}


def title_card():
    return courtyard()


def moral_card():
    return street_sunset()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep61/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
