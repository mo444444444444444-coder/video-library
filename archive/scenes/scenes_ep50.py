#!/usr/bin/env python3
"""scenes_ep50.py - «الرِّفْقُ بِالحَيَوان» - the sparrow that needed water, not a cage."""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning
from bird_prop import bird

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
HUMMAM = dict(kind="boy", s=1.26, fig=dict(dress=hx("#DCD6C0"), vest=hx("#8A5A4A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))

CAT = (122, 112, 108)
CAT_D = (96, 88, 86)
S = 2.0


def _saucer(d, x, y):
    d.ellipse([(x - 62) * S, (y - 12) * S, (x + 62) * S, (y + 14) * S], fill=(198, 190, 172))
    d.ellipse([(x - 50) * S, (y - 8) * S, (x + 50) * S, (y + 8) * S], fill=(150, 186, 196))


def _sparrow(d, x, y, s=2.6):
    d.ellipse([(x - 60) * S, (y - 8) * S, (x + 60) * S, (y + 14) * S], fill=(168, 146, 116))
    bird(d, x * S, y * S, s * S, pose="perch")


def courtyard_bird():
    """The courtyard with the fallen sparrow and a saucer of water."""
    im = courtyard().copy()
    d = ImageDraw.Draw(im)
    _saucer(d, 760, GROUND - 10)
    _sparrow(d, 600, GROUND - 4)
    return im


def courtyard_cat():
    """The same courtyard with the cat walking in from the side."""
    im = courtyard_bird().copy()
    d = ImageDraw.Draw(im)
    x, y = 250, GROUND - 4

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    d.ellipse(P((x - 90, y - 10), (x + 110, y + 14)), fill=(168, 146, 116))
    d.ellipse(P((x - 70, y - 96), (x + 60, y - 6)), fill=CAT)
    d.ellipse(P((x + 34, y - 128), (x + 96, y - 66)), fill=CAT)
    d.polygon(P((x + 40, y - 124), (x + 52, y - 152), (x + 66, y - 122)), fill=CAT)
    d.polygon(P((x + 72, y - 124), (x + 84, y - 150), (x + 94, y - 118)), fill=CAT)
    d.ellipse(P((x + 60, y - 104), (x + 70, y - 94)), fill=(40, 34, 32))
    d.ellipse(P((x + 82, y - 104), (x + 92, y - 94)), fill=(40, 34, 32))
    d.rectangle(P((x - 44, y - 22), (x - 28, y)), fill=CAT_D)
    d.rectangle(P((x + 18, y - 22), (x + 34, y)), fill=CAT_D)
    d.line(P((x - 68, y - 70), (x - 110, y - 108), (x - 96, y - 140)), fill=CAT, width=int(9 * S))
    return im


def courtyard_ledge():
    """The courtyard with the sparrow up on the wall ledge."""
    im = courtyard().copy()
    d = ImageDraw.Draw(im)
    _sparrow(d, 620, GROUND - 300)
    return im


DECOR = dict(courtyard=courtyard, courtyard_bird=courtyard_bird,
             courtyard_cat=courtyard_cat, courtyard_ledge=courtyard_ledge,
             room=room, street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 620, seed=1.1, arm_l=60, arm_r=50)]),
    2: dict(decor="courtyard", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=52, arm_r=56)]),
    3: dict(decor="courtyard_bird", cam=C, actors=[_actor(ADIL, 480, seed=1.2, arm_l=40, arm_r=44)]),
    4: dict(decor="courtyard_bird", cam=D, actors=[_actor(ADIL, 480, seed=1.8, arm_l=36, arm_r=40)]),
    5: dict(decor="courtyard_bird", cam=E, actors=[]),
    6: dict(decor="courtyard", cam=F, actors=[_actor(ADIL, 520, seed=1.4, arm_l=78, arm_r=44),
                                              _actor(UMM, 800, flip=True, seed=1.1, arm_l=58, arm_r=54)]),
    7: dict(decor="courtyard", cam=A, actors=[_actor(UMM, 620, seed=1.9, arm_l=64, arm_r=48)]),
    8: dict(decor="courtyard", cam=B, actors=[_actor(HUMMAM, 620, seed=1.2, arm_l=68, arm_r=46)]),
    9: dict(decor="courtyard", cam=C, actors=[_actor(UMM, 620, seed=1.7, arm_l=60, arm_r=50)]),
    10: dict(decor="courtyard", cam=D, actors=[_actor(ADIL, 620, seed=1.3, arm_l=44, arm_r=48)]),
    11: dict(decor="courtyard", cam=E, actors=[_actor(UMM, 620, seed=1.8, arm_l=62, arm_r=48)]),
    12: dict(decor="courtyard_bird", cam=F, actors=[_actor(ADIL, 470, seed=1.1, arm_l=76, arm_r=44)]),
    13: dict(decor="courtyard_bird", cam=A, actors=[_actor(ADIL, 430, seed=1.6, arm_l=30, arm_r=34)]),
    14: dict(decor="courtyard_cat", cam=B, actors=[_actor(ADIL, 640, seed=1.9, arm_l=74, arm_r=46)]),
    15: dict(decor="courtyard_cat", cam=C, actors=[_actor(ADIL, 640, seed=1.2, arm_l=70, arm_r=48)]),
    16: dict(decor="courtyard_bird", cam=D, actors=[]),
    17: dict(decor="courtyard_bird", cam=E, actors=[_actor(HUMMAM, 620, seed=1.7, arm_l=64, arm_r=48)]),
    18: dict(decor="courtyard_ledge", cam=F, actors=[]),
    19: dict(decor="courtyard_ledge", cam=A, actors=[_actor(ADIL, 520, seed=1.3, arm_l=66, arm_r=48)]),
    20: dict(decor="courtyard_ledge", cam=B, actors=[_actor(ADIL, 520, seed=1.8, arm_l=58, arm_r=54),
                                                    _actor(HUMMAM, 800, flip=True, seed=1.1, arm_l=56, arm_r=58)]),
    21: dict(decor="courtyard_ledge", cam=C, actors=[_actor(ADIL, 620, seed=1.4, arm_l=62, arm_r=48)]),
    22: dict(decor="courtyard_ledge", cam=D, actors=[_actor(UMM, 620, seed=1.9, arm_l=64, arm_r=48)]),
    23: dict(decor="courtyard_ledge", cam=E, actors=[_actor(ADIL, 520, seed=1.2, arm_l=56, arm_r=58),
                                                    _actor(HUMMAM, 800, flip=True, seed=1.7, arm_l=58, arm_r=54)]),
    24: dict(decor="courtyard", cam=F, actors=[]),
    25: dict(decor="courtyard", cam=A, actors=[_actor(HUMMAM, 620, seed=1.1, arm_l=80, arm_r=44)]),
    26: dict(decor="courtyard", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=40, arm_r=44)]),
    27: dict(decor="courtyard", cam=C, actors=[]),
}


def title_card():
    return courtyard_bird()


def moral_card():
    return courtyard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep50/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
