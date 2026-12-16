#!/usr/bin/env python3
"""scenes_ep47.py - «أَحفَظُ الأَمانَة» - the boy left in charge of the shop box.

Look: the small shop from ep27 (awning, shutter, counter), with a box drawn on the
counter, plus the sunset street.
"""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor
from scenes_ep27 import dukkan
from scenes_ep36 import street_morning, street_sunset

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="man", s=1.40, fig=dict(age="elder", robe=hx("#4A5A66"), vest=hx("#3E3226")))
WOMAN = dict(kind="granny", s=1.32, fig=dict(dress=hx("#C9BFA6")))
MAN = dict(kind="man", s=1.36, fig=dict(robe=hx("#5A4A3E"), vest=hx("#6E5A3A")))

WOOD = (150, 108, 70)
WOOD_D = (112, 78, 48)
BRASS = (198, 158, 78)


def dukkan_box():
    """The shop with the small money box standing on the counter."""
    im = dukkan().copy()
    d = ImageDraw.Draw(im)
    S = 2.0

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    # contact shadow on the counter top
    d.ellipse(P((640, 928), (790, 950)), fill=(120, 88, 58))
    # box body + lid
    d.rectangle(P((660, 866), (770, 936)), fill=WOOD)
    d.rectangle(P((654, 852), (776, 872)), fill=WOOD_D)
    d.rectangle(P((660, 890), (770, 896)), fill=WOOD_D)
    d.rectangle(P((706, 896), (724, 918)), fill=BRASS)
    return im


DECOR = dict(dukkan=dukkan, dukkan_box=dukkan_box,
             street_morning=street_morning, street_sunset=street_sunset)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="dukkan", cam=A, actors=[_actor(ADIL, 560, seed=1.1, arm_l=58, arm_r=54)]),
    2: dict(decor="dukkan", cam=B, actors=[_actor(SALIM, 560, seed=1.5, arm_l=62, arm_r=48),
                                           _actor(ADIL, 820, flip=True, seed=1.2, arm_l=56, arm_r=58)]),
    3: dict(decor="dukkan", cam=C, actors=[_actor(ADIL, 640, seed=1.8, arm_l=60, arm_r=50)]),
    4: dict(decor="dukkan_box", cam=D, actors=[_actor(SALIM, 560, seed=1.3, arm_l=76, arm_r=44)]),
    5: dict(decor="dukkan_box", cam=E, actors=[_actor(WOMAN, 500, seed=1.6, arm_l=64, arm_r=48),
                                               _actor(ADIL, 800, flip=True, seed=1.1, arm_l=58, arm_r=54)]),
    6: dict(decor="dukkan_box", cam=F, actors=[_actor(ADIL, 620, seed=1.9, arm_l=62, arm_r=48)]),
    7: dict(decor="dukkan_box", cam=A, actors=[_actor(WOMAN, 620, seed=1.4, arm_l=68, arm_r=46)]),
    8: dict(decor="dukkan_box", cam=B, actors=[_actor(ADIL, 620, seed=1.7, arm_l=66, arm_r=48)]),
    9: dict(decor="dukkan_box", cam=C, actors=[_actor(ADIL, 520, seed=1.2, arm_l=70, arm_r=46),
                                               _actor(WOMAN, 820, flip=True, seed=1.8, arm_l=58, arm_r=54)]),
    10: dict(decor="dukkan_box", cam=D, actors=[_actor(MAN, 560, seed=1.5, arm_l=74, arm_r=44),
                                                _actor(ADIL, 820, flip=True, seed=1.1, arm_l=56, arm_r=58)]),
    11: dict(decor="dukkan_box", cam=E, actors=[_actor(ADIL, 640, seed=1.9, arm_l=60, arm_r=50)]),
    12: dict(decor="dukkan_box", cam=F, actors=[_actor(MAN, 640, seed=1.3, arm_l=80, arm_r=44)]),
    13: dict(decor="dukkan_box", cam=A, actors=[_actor(ADIL, 640, seed=1.6, arm_l=78, arm_r=44)]),
    14: dict(decor="dukkan_box", cam=B, actors=[_actor(MAN, 640, seed=1.2, arm_l=66, arm_r=48)]),
    15: dict(decor="dukkan_box", cam=C, actors=[_actor(SALIM, 560, seed=1.8, arm_l=62, arm_r=48),
                                                _actor(ADIL, 820, flip=True, seed=1.4, arm_l=56, arm_r=58)]),
    16: dict(decor="dukkan_box", cam=D, actors=[_actor(ADIL, 620, seed=1.1, arm_l=64, arm_r=46)]),
    17: dict(decor="dukkan_box", cam=E, actors=[_actor(SALIM, 620, seed=1.7, arm_l=70, arm_r=46)]),
    18: dict(decor="dukkan_box", cam=F, actors=[_actor(ADIL, 620, seed=1.3, arm_l=58, arm_r=54)]),
    19: dict(decor="dukkan_box", cam=A, actors=[_actor(SALIM, 560, seed=1.9, arm_l=84, arm_r=44),
                                                _actor(ADIL, 820, flip=True, seed=1.2, arm_l=58, arm_r=54)]),
    20: dict(decor="dukkan_box", cam=B, actors=[_actor(SALIM, 640, seed=1.5, arm_l=60, arm_r=50)]),
    21: dict(decor="dukkan_box", cam=C, actors=[_actor(ADIL, 640, seed=1.8, arm_l=64, arm_r=48)]),
    22: dict(decor="dukkan_box", cam=D, actors=[_actor(SALIM, 640, seed=1.1, arm_l=68, arm_r=46)]),
    23: dict(decor="dukkan_box", cam=E, actors=[_actor(SALIM, 560, seed=1.6, arm_l=80, arm_r=44),
                                                _actor(ADIL, 820, flip=True, seed=1.3, arm_l=58, arm_r=54)]),
    24: dict(decor="dukkan_box", cam=F, actors=[_actor(ADIL, 640, seed=1.9, arm_l=56, arm_r=58)]),
    25: dict(decor="dukkan_box", cam=A, actors=[_actor(SALIM, 640, seed=1.4, arm_l=70, arm_r=48)]),
    26: dict(decor="street_sunset", cam=B, actors=[_actor(SALIM, 520, seed=1.2, arm_l=58, arm_r=54),
                                                   _actor(ADIL, 800, flip=True, seed=1.7, arm_l=58, arm_r=54)]),
    27: dict(decor="street_sunset", cam=C, actors=[]),
}


def title_card():
    return dukkan_box()


def moral_card():
    return street_sunset()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep47/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
