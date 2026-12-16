#!/usr/bin/env python3
"""scenes_ep72.py - «مُساعَدَةُ كَبيرِ السِّنّ» - the water jar and the boy who said
"in a little while".

The lane in the morning and at sunset, Adil's courtyard where the ball is, and the
bench at the old man's door. All approved decors.
"""
import rig
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning, street_sunset

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
ABU = dict(kind="man", s=1.44, fig=dict(robe=hx("#5A6472"), vest=hx("#4A3A2A")))
AMM = dict(kind="man", s=1.40, fig=dict(age="elder", robe=hx("#8A7A5E"), vest=hx("#5A4A32")))


def lane_morning():
    """The lane in the morning."""
    return street_morning()


def lane_sunset():
    """The same lane at sunset, when the jar is carried home."""
    return street_sunset()


def play_yard():
    """Adil's courtyard, where the ball was."""
    return courtyard()


def home_room():
    """The room at home."""
    return room()


DECOR = dict(lane_morning=lane_morning, lane_sunset=lane_sunset,
             play_yard=play_yard, home_room=home_room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="lane_morning", cam=A, actors=[_actor(AMM, 620, seed=1.1, arm_l=56, arm_r=46)]),
    2: dict(decor="lane_morning", cam=B, actors=[_actor(AMM, 630, seed=1.6, arm_l=70, arm_r=50)]),
    3: dict(decor="play_yard", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=74, arm_r=48)]),
    4: dict(decor="lane_morning", cam=D, actors=[_actor(AMM, 620, seed=1.8, arm_l=64, arm_r=48)]),
    5: dict(decor="play_yard", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=44, arm_r=40)]),
    6: dict(decor="play_yard", cam=F, actors=[_actor(ADIL, 650, seed=1.7, arm_l=70, arm_r=46)]),
    7: dict(decor="lane_morning", cam=A, actors=[_actor(AMM, 620, seed=1.3, arm_l=48, arm_r=42)]),
    8: dict(decor="play_yard", cam=B, actors=[_actor(ADIL, 660, seed=1.9, arm_l=40, arm_r=38)]),
    9: dict(decor="lane_morning", cam=C, actors=[_actor(ADIL, 680, seed=1.2, arm_l=76, arm_r=50)]),
    10: dict(decor="lane_morning", cam=D, actors=[_actor(ADIL, 670, seed=1.6, arm_l=64, arm_r=44)]),
    11: dict(decor="lane_morning", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=72, arm_r=46)]),
    12: dict(decor="lane_morning", cam=F, actors=[_actor(AMM, 620, seed=1.7, arm_l=58, arm_r=46)]),
    13: dict(decor="lane_sunset", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=70, arm_r=46),
                                                  _actor(AMM, 850, seed=1.8, arm_l=50, arm_r=42)]),
    14: dict(decor="lane_sunset", cam=B, actors=[_actor(AMM, 620, seed=1.5, arm_l=56, arm_r=44)]),
    15: dict(decor="lane_sunset", cam=C, actors=[_actor(ADIL, 670, seed=1.9, arm_l=46, arm_r=42)]),
    16: dict(decor="lane_sunset", cam=D, actors=[_actor(AMM, 620, seed=1.1, arm_l=64, arm_r=48)]),
    17: dict(decor="lane_sunset", cam=E, actors=[_actor(ADIL, 660, seed=1.6, arm_l=74, arm_r=46)]),
    18: dict(decor="lane_sunset", cam=F, actors=[_actor(AMM, 620, seed=1.2, arm_l=60, arm_r=46)]),
    19: dict(decor="lane_sunset", cam=A, actors=[_actor(ADIL, 660, seed=1.7, arm_l=44, arm_r=40)]),
    20: dict(decor="lane_sunset", cam=B, actors=[_actor(AMM, 620, seed=1.3, arm_l=66, arm_r=48)]),
    21: dict(decor="lane_sunset", cam=C, actors=[_actor(ADIL, 670, seed=1.9, arm_l=70, arm_r=46)]),
    22: dict(decor="lane_morning", cam=D, actors=[_actor(AMM, 620, seed=1.1, arm_l=56, arm_r=44)]),
    23: dict(decor="lane_morning", cam=E, actors=[_actor(ADIL, 670, seed=1.5, arm_l=78, arm_r=48)]),
    24: dict(decor="lane_morning", cam=F, actors=[_actor(AMM, 620, seed=1.8, arm_l=62, arm_r=48)]),
    25: dict(decor="home_room", cam=A, actors=[_actor(ABU, 630, seed=1.2, arm_l=58, arm_r=46)]),
    26: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 670, seed=1.7, arm_l=56, arm_r=42)]),
    27: dict(decor="lane_sunset", cam=C, actors=[_actor(AMM, 630, seed=1.3, arm_l=66, arm_r=48)]),
}


def title_card():
    return lane_morning()


def moral_card():
    return lane_sunset()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep72/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
