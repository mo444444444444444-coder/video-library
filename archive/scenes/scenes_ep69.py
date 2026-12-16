#!/usr/bin/env python3
"""scenes_ep69.py - «الصَّمتُ عِندَما يَتَكَلَّمُ الكَبير» - the boy who would not wait
for the story.

Two approved decors carry the whole episode: the yard at dusk (the grandfather's
gathering) and the same yard by day (the next morning), plus Adil's room for the
evening beat. Nothing new is drawn, so the cast and the village stay consistent.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep27 import yard_dusk

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
ABU = dict(kind="man", s=1.44, fig=dict(robe=hx("#5A6472"), vest=hx("#4A3A2A")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))


def courtyard_dusk():
    """The yard at dusk, the family and the neighbours sitting out."""
    return yard_dusk()


def courtyard_day():
    """The same yard the next morning."""
    return courtyard()


def room_evening():
    """Adil's room with the lantern burning."""
    return room()


DECOR = dict(courtyard_dusk=courtyard_dusk, courtyard_day=courtyard_day,
             room_evening=room_evening)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="courtyard_dusk", cam=A, actors=[_actor(JADD, 600, seed=1.1, arm_l=58, arm_r=48),
                                                   _actor(ADIL, 800, seed=1.6, arm_l=44, arm_r=40)]),
    2: dict(decor="courtyard_dusk", cam=B, actors=[_actor(JADD, 640, seed=1.2, arm_l=66, arm_r=50)]),
    3: dict(decor="courtyard_dusk", cam=C, actors=[_actor(ADIL, 660, seed=1.5, arm_l=74, arm_r=46)]),
    4: dict(decor="courtyard_dusk", cam=D, actors=[_actor(ADIL, 650, seed=1.9, arm_l=68, arm_r=44)]),
    5: dict(decor="courtyard_dusk", cam=E, actors=[_actor(JADD, 640, seed=1.1, arm_l=46, arm_r=42)]),
    6: dict(decor="courtyard_dusk", cam=F, actors=[_actor(ABU, 630, seed=1.7, arm_l=62, arm_r=48)]),
    7: dict(decor="courtyard_dusk", cam=A, actors=[_actor(ADIL, 660, seed=1.3, arm_l=40, arm_r=40)]),
    8: dict(decor="courtyard_dusk", cam=B, actors=[_actor(ADIL, 650, seed=1.8, arm_l=70, arm_r=46)]),
    9: dict(decor="courtyard_dusk", cam=C, actors=[_actor(JADD, 640, seed=1.2, arm_l=58, arm_r=48)]),
    10: dict(decor="courtyard_dusk", cam=D, actors=[_actor(ADIL, 650, seed=1.6, arm_l=54, arm_r=44)]),
    11: dict(decor="courtyard_dusk", cam=E, actors=[_actor(JADD, 640, seed=1.1, arm_l=64, arm_r=48)]),
    12: dict(decor="courtyard_dusk", cam=F, actors=[_actor(ADIL, 640, seed=1.5, arm_l=48, arm_r=42),
                                                    _actor(SALIM, 820, seed=1.9, arm_l=40, arm_r=40)]),
    13: dict(decor="courtyard_dusk", cam=A, actors=[_actor(SALIM, 660, seed=1.2, arm_l=56, arm_r=44)]),
    14: dict(decor="courtyard_dusk", cam=B, actors=[_actor(ADIL, 650, seed=1.7, arm_l=38, arm_r=38)]),
    15: dict(decor="courtyard_day", cam=C, actors=[_actor(JADD, 620, seed=1.1, arm_l=60, arm_r=48)]),
    16: dict(decor="courtyard_day", cam=D, actors=[_actor(ADIL, 680, seed=1.6, arm_l=40, arm_r=40)]),
    17: dict(decor="courtyard_day", cam=E, actors=[_actor(ADIL, 670, seed=1.2, arm_l=42, arm_r=40)]),
    18: dict(decor="courtyard_day", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=68, arm_r=44)]),
    19: dict(decor="courtyard_day", cam=A, actors=[_actor(JADD, 630, seed=1.3, arm_l=62, arm_r=48)]),
    20: dict(decor="courtyard_day", cam=B, actors=[_actor(ADIL, 670, seed=1.9, arm_l=58, arm_r=44)]),
    21: dict(decor="courtyard_day", cam=C, actors=[_actor(JADD, 630, seed=1.2, arm_l=70, arm_r=50)]),
    22: dict(decor="courtyard_day", cam=D, actors=[_actor(JADD, 620, seed=1.6, arm_l=64, arm_r=48)]),
    23: dict(decor="courtyard_day", cam=E, actors=[_actor(ADIL, 670, seed=1.1, arm_l=52, arm_r=42)]),
    24: dict(decor="courtyard_day", cam=F, actors=[_actor(JADD, 630, seed=1.7, arm_l=66, arm_r=48)]),
    25: dict(decor="courtyard_dusk", cam=A, actors=[_actor(ADIL, 680, seed=1.2, arm_l=40, arm_r=40),
                                                    _actor(JADD, 520, seed=1.8, arm_l=58, arm_r=48)]),
    26: dict(decor="courtyard_dusk", cam=B, actors=[_actor(ABU, 640, seed=1.5, arm_l=58, arm_r=46)]),
    27: dict(decor="courtyard_dusk", cam=C, actors=[_actor(ADIL, 660, seed=1.9, arm_l=62, arm_r=44)]),
}


def title_card():
    return courtyard_day()


def moral_card():
    return courtyard_dusk()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep69/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
