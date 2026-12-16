#!/usr/bin/env python3
"""scenes_ep48.py - «أُساعِدُ في البَيت» - the boy who helped without being asked.

Look: the family room and the courtyard from earlier episodes, plus the street
where he comes home from school.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
BRO = dict(kind="boy", s=1.06, fig=dict(dress=hx("#E4DCC4"), vest=hx("#8A6A4A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
ABU = dict(kind="man", s=1.42, fig=dict(robe=hx("#5A6472"), vest=hx("#4A3A2A")))

DECOR = dict(room=room, courtyard=courtyard, street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

IN = GROUND - 20

SCENES = {
    1: dict(decor="street_morning", cam=A, actors=[_actor(ADIL, 620, seed=1.1, arm_l=58, arm_r=54)]),
    2: dict(decor="room", cam=B, actors=[_actor(UMM, 520, y=1450, seed=1.5, arm_l=76, arm_r=44),
                                         _actor(ADIL, 820, y=1450, flip=True, seed=1.2, arm_l=56, arm_r=58)]),
    3: dict(decor="room", cam=C, actors=[_actor(ADIL, 620, y=1450, seed=1.8, arm_l=62, arm_r=48)]),
    4: dict(decor="room", cam=D, actors=[_actor(UMM, 620, y=1450, flip=True, seed=1.3, arm_l=72, arm_r=46)]),
    5: dict(decor="room", cam=E, actors=[_actor(ADIL, 560, y=1450, seed=1.6, arm_l=30, arm_r=34)]),
    6: dict(decor="room", cam=F, actors=[_actor(UMM, 620, y=1450, seed=1.9, arm_l=84, arm_r=44)]),
    7: dict(decor="room", cam=A, actors=[_actor(ADIL, 620, y=1450, seed=1.2, arm_l=28, arm_r=32)]),
    8: dict(decor="room", cam=B, actors=[_actor(ADIL, 620, y=1450, flip=True, seed=1.7, arm_l=74, arm_r=46)]),
    9: dict(decor="room", cam=C, actors=[_actor(UMM, 620, y=1450, seed=1.4, arm_l=62, arm_r=48)]),
    10: dict(decor="room", cam=D, actors=[_actor(ADIL, 620, y=1450, seed=1.8, arm_l=60, arm_r=50)]),
    11: dict(decor="courtyard", cam=E, actors=[_actor(ADIL, 620, seed=1.1, arm_l=84, arm_r=44)]),
    12: dict(decor="courtyard", cam=F, actors=[_actor(ADIL, 620, seed=1.6, arm_l=70, arm_r=46)]),
    13: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 620, seed=1.3, arm_l=40, arm_r=44)]),
    14: dict(decor="courtyard", cam=B, actors=[_actor(UMM, 520, seed=1.9, arm_l=64, arm_r=48),
                                               _actor(ADIL, 800, flip=True, seed=1.2, arm_l=58, arm_r=54)]),
    15: dict(decor="courtyard", cam=C, actors=[_actor(UMM, 620, seed=1.5, arm_l=76, arm_r=44)]),
    16: dict(decor="courtyard", cam=D, actors=[_actor(ADIL, 620, seed=1.1, arm_l=68, arm_r=46)]),
    17: dict(decor="room", cam=E, actors=[_actor(BRO, 520, y=1450, seed=1.7, arm_l=70, arm_r=46),
                                         _actor(ADIL, 820, y=1450, flip=True, seed=1.3, arm_l=56, arm_r=58)]),
    18: dict(decor="room", cam=F, actors=[_actor(ADIL, 620, y=1450, seed=1.9, arm_l=58, arm_r=54)]),
    19: dict(decor="room", cam=A, actors=[_actor(BRO, 620, y=1450, seed=1.2, arm_l=74, arm_r=44)]),
    20: dict(decor="courtyard", cam=B, actors=[_actor(ADIL, 520, seed=1.6, arm_l=66, arm_r=48),
                                               _actor(BRO, 800, flip=True, seed=1.1, arm_l=68, arm_r=46)]),
    21: dict(decor="room", cam=C, actors=[_actor(ABU, 560, y=1450, seed=1.8, arm_l=58, arm_r=54),
                                         _actor(ADIL, 840, y=1450, flip=True, seed=1.4, arm_l=56, arm_r=58)]),
    22: dict(decor="room", cam=D, actors=[_actor(ABU, 620, y=1450, seed=1.3, arm_l=70, arm_r=46)]),
    23: dict(decor="room", cam=E, actors=[_actor(UMM, 620, y=1450, flip=True, seed=1.9, arm_l=62, arm_r=48)]),
    24: dict(decor="room", cam=F, actors=[_actor(ABU, 620, y=1450, seed=1.1, arm_l=66, arm_r=48)]),
    25: dict(decor="room", cam=A, actors=[_actor(ABU, 480, y=1450, seed=1.5, arm_l=58, arm_r=54),
                                         _actor(UMM, 700, y=1450, flip=True, seed=1.2, arm_l=58, arm_r=54),
                                         _actor(ADIL, 900, y=1450, flip=True, seed=1.7, arm_l=56, arm_r=58)]),
    26: dict(decor="courtyard", cam=B, actors=[_actor(ADIL, 620, seed=1.4, arm_l=58, arm_r=54)]),
    27: dict(decor="courtyard", cam=C, actors=[]),
}


def title_card():
    return room()


def moral_card():
    return courtyard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep48/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
