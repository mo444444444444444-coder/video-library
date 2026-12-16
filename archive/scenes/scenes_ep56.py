#!/usr/bin/env python3
"""scenes_ep56.py - «نَعمَلُ مَعًا» - the stone one pair of hands could not move."""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep36 import street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
HUMMAM = dict(kind="boy", s=1.26, fig=dict(dress=hx("#DCD6C0"), vest=hx("#8A5A4A")))
JADD = dict(kind="man", s=1.42, fig=dict(age="elder", robe=hx("#5A6472"), vest=hx("#4A3A2A")))
WOMAN = dict(kind="granny", s=1.32, fig=dict(dress=hx("#C9BFA6")))
KID = dict(kind="boy", s=1.10, fig=dict(dress=hx("#E4DCC4"), vest=hx("#6A7A5A")))

S = 2.0
STONE = (176, 172, 160)
STONE_D = (148, 144, 132)
ROPE = (206, 186, 142)


def _stone(d, x, y, w=150, h=110, rope=False):
    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    d.ellipse(P((x - w * 0.7, y - 10), (x + w * 0.7, y + 18)), fill=(160, 140, 112))
    d.ellipse(P((x - w / 2, y - h), (x + w / 2, y)), fill=STONE)
    d.ellipse(P((x - w / 2 + 14, y - h + 16), (x + w / 6, y - h / 3)), fill=STONE_D)
    if rope:
        d.arc(P((x - w / 2 - 6, y - h - 6), (x + w / 2 + 6, y + 6)), 200, 340, fill=ROPE,
              width=int(7 * S))


def courtyard_stone():
    """The yard with the big stone sitting in the middle."""
    im = courtyard().copy()
    d = ImageDraw.Draw(im)
    _stone(d, 660, GROUND - 4, w=190, h=130)
    return im


def courtyard_stone_rope():
    """The same stone with the rope around it."""
    im = courtyard().copy()
    d = ImageDraw.Draw(im)
    _stone(d, 660, GROUND - 4, w=190, h=130, rope=True)
    return im


DECOR = dict(courtyard=courtyard, courtyard_stone=courtyard_stone,
             courtyard_stone_rope=courtyard_stone_rope, street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="courtyard_stone", cam=A, actors=[_actor(ADIL, 420, seed=1.1, arm_l=72, arm_r=46)]),
    2: dict(decor="courtyard_stone", cam=B, actors=[_actor(ADIL, 420, seed=1.6, arm_l=84, arm_r=44)]),
    3: dict(decor="courtyard_stone", cam=C, actors=[_actor(HUMMAM, 860, flip=True, seed=1.2, arm_l=62, arm_r=48)]),
    4: dict(decor="courtyard_stone", cam=D, actors=[_actor(ADIL, 400, seed=1.8, arm_l=80, arm_r=44),
                                                   _actor(HUMMAM, 900, flip=True, seed=1.1, arm_l=80, arm_r=44)]),
    5: dict(decor="courtyard_stone", cam=E, actors=[_actor(ADIL, 400, seed=1.3, arm_l=40, arm_r=44)]),
    6: dict(decor="courtyard_stone", cam=F, actors=[_actor(JADD, 620, seed=1.9, arm_l=64, arm_r=48)]),
    7: dict(decor="courtyard_stone", cam=A, actors=[_actor(JADD, 560, seed=1.2, arm_l=76, arm_r=44)]),
    8: dict(decor="courtyard_stone_rope", cam=B, actors=[_actor(JADD, 520, seed=1.6, arm_l=70, arm_r=46)]),
    9: dict(decor="courtyard_stone_rope", cam=C, actors=[_actor(ADIL, 400, seed=1.1, arm_l=82, arm_r=44),
                                                        _actor(HUMMAM, 900, flip=True, seed=1.7, arm_l=82, arm_r=44)]),
    10: dict(decor="courtyard_stone_rope", cam=D, actors=[_actor(JADD, 620, seed=1.3, arm_l=78, arm_r=44)]),
    11: dict(decor="courtyard_stone_rope", cam=E, actors=[_actor(ADIL, 400, seed=1.8, arm_l=84, arm_r=44),
                                                         _actor(JADD, 620, seed=1.2, arm_l=84, arm_r=44),
                                                         _actor(HUMMAM, 880, flip=True, seed=1.6, arm_l=84, arm_r=44)]),
    12: dict(decor="courtyard_stone_rope", cam=F, actors=[_actor(ADIL, 620, seed=1.1, arm_l=44, arm_r=48)]),
    13: dict(decor="courtyard_stone_rope", cam=A, actors=[_actor(JADD, 620, seed=1.7, arm_l=66, arm_r=48)]),
    14: dict(decor="courtyard_stone_rope", cam=B, actors=[_actor(ADIL, 440, seed=1.2, arm_l=80, arm_r=44),
                                                         _actor(HUMMAM, 860, flip=True, seed=1.9, arm_l=80, arm_r=44)]),
    15: dict(decor="courtyard_stone_rope", cam=C, actors=[_actor(HUMMAM, 620, seed=1.4, arm_l=36, arm_r=40)]),
    16: dict(decor="courtyard_stone_rope", cam=D, actors=[_actor(ADIL, 620, seed=1.8, arm_l=64, arm_r=48)]),
    17: dict(decor="courtyard_stone_rope", cam=E, actors=[_actor(ADIL, 440, seed=1.1, arm_l=80, arm_r=44),
                                                         _actor(HUMMAM, 860, flip=True, seed=1.6, arm_l=80, arm_r=44)]),
    18: dict(decor="courtyard", cam=F, actors=[_actor(ADIL, 480, seed=1.3, arm_l=76, arm_r=44),
                                              _actor(HUMMAM, 820, flip=True, seed=1.9, arm_l=76, arm_r=44)]),
    19: dict(decor="courtyard", cam=A, actors=[_actor(JADD, 620, seed=1.2, arm_l=66, arm_r=48)]),
    20: dict(decor="courtyard", cam=B, actors=[_actor(WOMAN, 620, seed=1.7, arm_l=64, arm_r=48)]),
    21: dict(decor="courtyard", cam=C, actors=[_actor(ADIL, 620, seed=1.1, arm_l=70, arm_r=46)]),
    22: dict(decor="courtyard_stone", cam=D, actors=[_actor(KID, 500, seed=1.5, arm_l=70, arm_r=46)]),
    23: dict(decor="courtyard_stone", cam=E, actors=[_actor(ADIL, 620, seed=1.8, arm_l=66, arm_r=48)]),
    24: dict(decor="courtyard_stone", cam=F, actors=[_actor(KID, 420, seed=1.2, arm_l=84, arm_r=44),
                                                    _actor(ADIL, 620, seed=1.6, arm_l=84, arm_r=44),
                                                    _actor(HUMMAM, 880, flip=True, seed=1.9, arm_l=84, arm_r=44)]),
    25: dict(decor="courtyard_stone", cam=A, actors=[_actor(JADD, 620, seed=1.1, arm_l=84, arm_r=44)]),
    26: dict(decor="courtyard_stone", cam=B, actors=[_actor(ADIL, 480, seed=1.7, arm_l=34, arm_r=38),
                                                    _actor(HUMMAM, 800, flip=True, seed=1.2, arm_l=34, arm_r=38)]),
    27: dict(decor="courtyard", cam=C, actors=[]),
}


def title_card():
    return courtyard_stone()


def moral_card():
    return courtyard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep56/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
