#!/usr/bin/env python3
"""scenes_ep57.py - «أُحاوِلُ مِن جَديد» - the stool that took four tries."""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep36 import carpenter, street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
NAJJAR = dict(kind="man", s=1.40, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))

S = 2.0
WOOD = (176, 136, 92)
WOOD_D = (140, 104, 66)
STOOL = (192, 150, 102)


def _stool(d, x, y, w=120, h=70):
    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    d.ellipse(P((x - w * 0.6, y - 8), (x + w * 0.6, y + 14)), fill=(158, 134, 106))
    d.rectangle(P((x - w / 2, y - h), (x + w / 2, y - h + 22)), fill=STOOL)
    d.rectangle(P((x - w / 2 + 10, y - h + 22), (x - w / 2 + 24, y)), fill=WOOD_D)
    d.rectangle(P((x + w / 2 - 24, y - h + 22), (x + w / 2 - 10, y)), fill=WOOD_D)


def carpenter_stool():
    """The carpenter's bench with a small finished stool in front of it."""
    im = carpenter().copy()
    d = ImageDraw.Draw(im)
    _stool(d, 620, GROUND - 4)
    return im


def carpenter_planks():
    """The bench with a split plank lying on it."""
    im = carpenter().copy()
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    d.ellipse(P((470, GROUND - 12), (790, GROUND + 12)), fill=(158, 134, 106))
    d.rectangle(P((500, GROUND - 40), (760, GROUND - 8)), fill=WOOD)
    d.polygon(P((560, GROUND - 40), (600, GROUND - 60), (620, GROUND - 38)), fill=WOOD_D)
    return im


DECOR = dict(carpenter=carpenter, carpenter_stool=carpenter_stool,
             carpenter_planks=carpenter_planks, courtyard=courtyard,
             street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="carpenter", cam=A, actors=[_actor(ADIL, 620, seed=1.1, arm_l=58, arm_r=54)]),
    2: dict(decor="carpenter", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=64, arm_r=48)]),
    3: dict(decor="carpenter", cam=C, actors=[_actor(NAJJAR, 620, seed=1.2, arm_l=70, arm_r=46)]),
    4: dict(decor="carpenter", cam=D, actors=[_actor(ADIL, 620, seed=1.8, arm_l=84, arm_r=44)]),
    5: dict(decor="carpenter", cam=E, actors=[_actor(ADIL, 620, seed=1.1, arm_l=44, arm_r=48)]),
    6: dict(decor="carpenter", cam=F, actors=[_actor(NAJJAR, 620, seed=1.5, arm_l=66, arm_r=48)]),
    7: dict(decor="carpenter_planks", cam=A, actors=[_actor(ADIL, 620, seed=1.3, arm_l=80, arm_r=44)]),
    8: dict(decor="carpenter_planks", cam=B, actors=[_actor(ADIL, 620, seed=1.9, arm_l=40, arm_r=44)]),
    9: dict(decor="carpenter_planks", cam=C, actors=[_actor(NAJJAR, 620, seed=1.2, arm_l=64, arm_r=48)]),
    10: dict(decor="carpenter_planks", cam=D, actors=[_actor(ADIL, 620, seed=1.6, arm_l=76, arm_r=44)]),
    11: dict(decor="carpenter", cam=E, actors=[_actor(ADIL, 620, seed=1.1, arm_l=32, arm_r=36)]),
    12: dict(decor="carpenter", cam=F, actors=[_actor(NAJJAR, 620, seed=1.7, arm_l=58, arm_r=54)]),
    13: dict(decor="carpenter", cam=A, actors=[_actor(NAJJAR, 620, seed=1.2, arm_l=64, arm_r=48)]),
    14: dict(decor="carpenter", cam=B, actors=[_actor(ADIL, 620, seed=1.8, arm_l=36, arm_r=40)]),
    15: dict(decor="carpenter", cam=C, actors=[_actor(NAJJAR, 620, seed=1.4, arm_l=70, arm_r=46)]),
    16: dict(decor="carpenter", cam=D, actors=[_actor(ADIL, 620, seed=1.1, arm_l=64, arm_r=48)]),
    17: dict(decor="carpenter", cam=E, actors=[_actor(ADIL, 620, seed=1.9, arm_l=74, arm_r=46)]),
    18: dict(decor="carpenter", cam=F, actors=[_actor(NAJJAR, 620, seed=1.3, arm_l=66, arm_r=48)]),
    19: dict(decor="carpenter", cam=A, actors=[_actor(ADIL, 620, seed=1.6, arm_l=82, arm_r=44)]),
    20: dict(decor="carpenter", cam=B, actors=[_actor(ADIL, 620, seed=1.1, arm_l=58, arm_r=54)]),
    21: dict(decor="carpenter_stool", cam=C, actors=[_actor(ADIL, 620, seed=1.7, arm_l=78, arm_r=44)]),
    22: dict(decor="carpenter_stool", cam=D, actors=[_actor(NAJJAR, 620, seed=1.2, arm_l=66, arm_r=48)]),
    23: dict(decor="carpenter_stool", cam=E, actors=[_actor(ADIL, 620, seed=1.9, arm_l=44, arm_r=48)]),
    24: dict(decor="carpenter_stool", cam=F, actors=[_actor(NAJJAR, 620, seed=1.4, arm_l=64, arm_r=48)]),
    25: dict(decor="carpenter_stool", cam=A, actors=[_actor(ADIL, 620, seed=1.1, arm_l=62, arm_r=48)]),
    26: dict(decor="street_morning", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=76, arm_r=44)]),
    27: dict(decor="courtyard", cam=C, actors=[]),
}


def title_card():
    return carpenter_stool()


def moral_card():
    return courtyard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep57/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
