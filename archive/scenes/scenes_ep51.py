#!/usr/bin/env python3
"""scenes_ep51.py - «الصِّدقُ في البَيع» - the dates with the old fruit at the bottom."""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep27 import dukkan
from scenes_ep36 import street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
BUYER = dict(kind="man", s=1.36, fig=dict(robe=hx("#5A4A3E"), vest=hx("#6E5A3A")))
ELDER = dict(kind="man", s=1.40, fig=dict(age="elder", robe=hx("#4A5568"), vest=hx("#3E3226")))

S = 2.0
BASKET = (188, 148, 96)
BASKET_D = (150, 112, 68)
DATE = (152, 92, 58)
DATE_L = (176, 112, 70)


def dukkan_dates():
    """The shop counter with a shallow basket of dates on it."""
    im = dukkan().copy()
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    d.ellipse(P((610, 918), (830, 946)), fill=(120, 88, 58))
    d.ellipse(P((620, 858), (820, 936)), fill=BASKET)
    d.ellipse(P((632, 866), (808, 926)), fill=BASKET_D)
    for i, (x, y) in enumerate(((660, 892), (700, 900), (740, 890), (780, 900),
                                (680, 914), (720, 918), (760, 912))):
        d.ellipse(P((x - 11, y - 7), (x + 11, y + 7)), fill=DATE_L if i % 2 else DATE)
    d.rectangle(P((620, 920), (820, 934)), fill=BASKET)
    return im


DECOR = dict(dukkan_dates=dukkan_dates, courtyard=courtyard, street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="dukkan_dates", cam=A, actors=[_actor(ADIL, 620, seed=1.1, arm_l=58, arm_r=54)]),
    2: dict(decor="dukkan_dates", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=44, arm_r=48)]),
    3: dict(decor="dukkan_dates", cam=C, actors=[_actor(BUYER, 500, seed=1.2, arm_l=62, arm_r=48),
                                                 _actor(ADIL, 800, flip=True, seed=1.8, arm_l=58, arm_r=54)]),
    4: dict(decor="dukkan_dates", cam=D, actors=[_actor(ADIL, 620, seed=1.4, arm_l=64, arm_r=48)]),
    5: dict(decor="dukkan_dates", cam=E, actors=[_actor(ADIL, 620, seed=1.9, arm_l=76, arm_r=44)]),
    6: dict(decor="dukkan_dates", cam=F, actors=[_actor(ADIL, 620, seed=1.1, arm_l=36, arm_r=40)]),
    7: dict(decor="dukkan_dates", cam=A, actors=[_actor(ELDER, 520, seed=1.7, arm_l=66, arm_r=48),
                                                 _actor(ADIL, 800, flip=True, seed=1.3, arm_l=58, arm_r=54)]),
    8: dict(decor="dukkan_dates", cam=B, actors=[_actor(ADIL, 620, seed=1.2, arm_l=62, arm_r=48)]),
    9: dict(decor="dukkan_dates", cam=C, actors=[_actor(ELDER, 620, seed=1.8, arm_l=70, arm_r=46)]),
    10: dict(decor="dukkan_dates", cam=D, actors=[_actor(ADIL, 620, seed=1.5, arm_l=66, arm_r=48)]),
    11: dict(decor="dukkan_dates", cam=E, actors=[_actor(ELDER, 620, seed=1.1, arm_l=64, arm_r=48)]),
    12: dict(decor="dukkan_dates", cam=F, actors=[_actor(UMM, 520, seed=1.9, arm_l=62, arm_r=48),
                                                 _actor(ADIL, 800, flip=True, seed=1.4, arm_l=56, arm_r=58)]),
    13: dict(decor="dukkan_dates", cam=A, actors=[_actor(ADIL, 620, seed=1.2, arm_l=60, arm_r=50)]),
    14: dict(decor="dukkan_dates", cam=B, actors=[_actor(UMM, 620, seed=1.7, arm_l=64, arm_r=48)]),
    15: dict(decor="dukkan_dates", cam=C, actors=[_actor(ADIL, 520, seed=1.1, arm_l=74, arm_r=46),
                                                 _actor(UMM, 800, flip=True, seed=1.6, arm_l=58, arm_r=54)]),
    16: dict(decor="dukkan_dates", cam=D, actors=[_actor(ADIL, 620, seed=1.8, arm_l=68, arm_r=46)]),
    17: dict(decor="dukkan_dates", cam=E, actors=[_actor(BUYER, 620, seed=1.3, arm_l=58, arm_r=54)]),
    18: dict(decor="dukkan_dates", cam=F, actors=[_actor(BUYER, 620, seed=1.9, arm_l=64, arm_r=48)]),
    19: dict(decor="dukkan_dates", cam=A, actors=[_actor(ADIL, 520, seed=1.1, arm_l=78, arm_r=44),
                                                 _actor(BUYER, 800, flip=True, seed=1.5, arm_l=58, arm_r=54)]),
    20: dict(decor="dukkan_dates", cam=B, actors=[_actor(BUYER, 620, seed=1.7, arm_l=62, arm_r=48)]),
    21: dict(decor="dukkan_dates", cam=C, actors=[_actor(ADIL, 620, seed=1.2, arm_l=60, arm_r=50)]),
    22: dict(decor="dukkan_dates", cam=D, actors=[_actor(BUYER, 620, seed=1.8, arm_l=66, arm_r=48)]),
    23: dict(decor="dukkan_dates", cam=E, actors=[_actor(ELDER, 620, seed=1.4, arm_l=58, arm_r=54)]),
    24: dict(decor="dukkan_dates", cam=F, actors=[_actor(ELDER, 520, seed=1.1, arm_l=62, arm_r=48),
                                                 _actor(ADIL, 800, flip=True, seed=1.9, arm_l=56, arm_r=58)]),
    25: dict(decor="dukkan_dates", cam=A, actors=[_actor(UMM, 620, seed=1.3, arm_l=64, arm_r=48)]),
    26: dict(decor="street_morning", cam=B, actors=[_actor(ADIL, 520, seed=1.6, arm_l=56, arm_r=58),
                                                    _actor(UMM, 800, flip=True, seed=1.1, arm_l=58, arm_r=54)]),
    27: dict(decor="courtyard", cam=C, actors=[]),
}


def title_card():
    return dukkan_dates()


def moral_card():
    return courtyard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep51/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
