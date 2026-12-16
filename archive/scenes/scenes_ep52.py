#!/usr/bin/env python3
"""scenes_ep52.py - «أَملِكُ غَضَبي» - the kite string and the grandfather's ten steps."""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
HUMMAM = dict(kind="boy", s=1.26, fig=dict(dress=hx("#DCD6C0"), vest=hx("#8A5A4A")))
JADD = dict(kind="man", s=1.42, fig=dict(age="elder", robe=hx("#5A6472"), vest=hx("#4A3A2A")))

S = 2.0
KITE = (214, 96, 84)
KITE_D = (176, 74, 64)
STRING = (236, 228, 206)


def _kite(d, x, y, s=1.0, string_to=None):
    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    w, h = 62 * s, 84 * s
    d.polygon(P((x, y - h), (x + w, y), (x, y + h), (x - w, y)), fill=KITE)
    d.polygon(P((x, y - h), (x + w, y), (x, y)), fill=KITE_D)
    d.polygon(P((x, y + h), (x - 14 * s, y + h + 26 * s), (x + 14 * s, y + h + 26 * s)),
              fill=KITE_D)
    if string_to:
        d.line(P((x, y + h), string_to), fill=STRING, width=int(3 * S))


def courtyard_kite():
    """The courtyard with the paper kite flying above the wall."""
    im = courtyard().copy()
    d = ImageDraw.Draw(im)
    _kite(d, 700, GROUND - 620, s=1.5, string_to=(430, GROUND - 120))
    return im


def courtyard_kite_down():
    """The same courtyard with the kite lying on the ground, its string broken."""
    im = courtyard().copy()
    d = ImageDraw.Draw(im)
    d.ellipse([(560 - 60) * S, (GROUND - 10) * S, (560 + 90) * S, (GROUND + 14) * S],
              fill=(168, 146, 116))
    d.polygon([(560, GROUND - 20), (620, GROUND + 18), (560, GROUND + 56), (500, GROUND + 18)],
              fill=KITE)
    d.polygon([(560, GROUND - 20), (620, GROUND + 18), (560, GROUND + 18)], fill=KITE_D)
    d.line([(620, GROUND + 18), (700, GROUND + 34)], fill=STRING, width=int(3 * S))
    return im


DECOR = dict(courtyard=courtyard, courtyard_kite=courtyard_kite,
             courtyard_kite_down=courtyard_kite_down, room=room,
             street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="courtyard_kite", cam=A, actors=[_actor(ADIL, 520, seed=1.1, arm_l=64, arm_r=48)]),
    2: dict(decor="courtyard_kite", cam=B, actors=[_actor(ADIL, 520, seed=1.6, arm_l=62, arm_r=48),
                                                   _actor(HUMMAM, 800, flip=True, seed=1.2, arm_l=74, arm_r=44)]),
    3: dict(decor="courtyard_kite_down", cam=C, actors=[]),
    4: dict(decor="courtyard_kite_down", cam=D, actors=[_actor(ADIL, 620, seed=1.8, arm_l=80, arm_r=44)]),
    5: dict(decor="courtyard_kite_down", cam=E, actors=[_actor(HUMMAM, 620, seed=1.1, arm_l=44, arm_r=48)]),
    6: dict(decor="courtyard_kite_down", cam=F, actors=[_actor(ADIL, 520, seed=1.4, arm_l=76, arm_r=44),
                                                        _actor(HUMMAM, 800, flip=True, seed=1.9, arm_l=56, arm_r=58)]),
    7: dict(decor="courtyard_kite_down", cam=A, actors=[_actor(HUMMAM, 620, seed=1.2, arm_l=34, arm_r=38)]),
    8: dict(decor="courtyard_kite_down", cam=B, actors=[_actor(JADD, 620, seed=1.7, arm_l=58, arm_r=54)]),
    9: dict(decor="courtyard_kite_down", cam=C, actors=[_actor(ADIL, 620, seed=1.1, arm_l=74, arm_r=46)]),
    10: dict(decor="courtyard_kite_down", cam=D, actors=[_actor(JADD, 620, seed=1.5, arm_l=62, arm_r=48)]),
    11: dict(decor="courtyard_kite_down", cam=E, actors=[_actor(ADIL, 620, seed=1.9, arm_l=36, arm_r=40)]),
    12: dict(decor="courtyard_kite_down", cam=F, actors=[_actor(JADD, 620, seed=1.2, arm_l=66, arm_r=48)]),
    13: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 620, seed=1.6, arm_l=44, arm_r=48)]),
    14: dict(decor="courtyard", cam=B, actors=[_actor(JADD, 620, seed=1.1, arm_l=64, arm_r=48)]),
    15: dict(decor="courtyard", cam=C, actors=[_actor(ADIL, 700, seed=1.8, arm_l=30, arm_r=34)]),
    16: dict(decor="courtyard", cam=D, actors=[_actor(ADIL, 520, seed=1.3, arm_l=58, arm_r=54),
                                              _actor(HUMMAM, 800, flip=True, seed=1.7, arm_l=56, arm_r=58)]),
    17: dict(decor="courtyard", cam=E, actors=[_actor(HUMMAM, 620, seed=1.2, arm_l=58, arm_r=54)]),
    18: dict(decor="courtyard", cam=F, actors=[_actor(ADIL, 520, seed=1.9, arm_l=62, arm_r=48),
                                              _actor(HUMMAM, 800, flip=True, seed=1.1, arm_l=60, arm_r=50)]),
    19: dict(decor="courtyard_kite", cam=A, actors=[_actor(JADD, 620, seed=1.5, arm_l=58, arm_r=54)]),
    20: dict(decor="courtyard_kite", cam=B, actors=[_actor(ADIL, 620, seed=1.1, arm_l=64, arm_r=48)]),
    21: dict(decor="courtyard_kite", cam=C, actors=[_actor(ADIL, 520, seed=1.7, arm_l=62, arm_r=48),
                                                   _actor(HUMMAM, 800, flip=True, seed=1.2, arm_l=58, arm_r=54)]),
    22: dict(decor="courtyard_kite", cam=D, actors=[_actor(HUMMAM, 620, seed=1.4, arm_l=64, arm_r=48)]),
    23: dict(decor="courtyard_kite", cam=E, actors=[_actor(ADIL, 620, seed=1.9, arm_l=60, arm_r=50)]),
    24: dict(decor="courtyard_kite", cam=F, actors=[_actor(JADD, 620, seed=1.1, arm_l=66, arm_r=48)]),
    25: dict(decor="courtyard_kite", cam=A, actors=[_actor(JADD, 480, seed=1.6, arm_l=58, arm_r=54),
                                                   _actor(ADIL, 700, flip=True, seed=1.2, arm_l=56, arm_r=58),
                                                   _actor(HUMMAM, 900, flip=True, seed=1.8, arm_l=58, arm_r=54)]),
    26: dict(decor="courtyard_kite", cam=B, actors=[]),
    27: dict(decor="courtyard_kite", cam=C, actors=[]),
}


def title_card():
    return courtyard_kite()


def moral_card():
    return courtyard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep52/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
