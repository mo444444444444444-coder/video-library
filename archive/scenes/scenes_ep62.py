#!/usr/bin/env python3
"""scenes_ep62.py - «الشُّكرُ يُزيد» - the walk that changed how the bread tasted."""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep31 import field_day
from scenes_ep36 import street_morning, street_well, bakery
from scenes_ep50 import courtyard_bird
from scenes_ep55 import room_table

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))
BAKKAL = dict(kind="man", s=1.40, fig=dict(robe=hx("#8C7A5A"), vest=hx("#5A4A32")))
FALLAH = dict(kind="man", s=1.38, fig=dict(robe=hx("#6E7A52"), vest=hx("#4A3A2A")))

DECOR = dict(room_table=room_table, street_well=street_well, bakery=bakery,
             field_day=field_day, courtyard_bird=courtyard_bird,
             courtyard=courtyard, room=room, street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="room_table", cam=A, actors=[_actor(ADIL, 620, seed=1.1, arm_l=44, arm_r=40)]),
    2: dict(decor="room_table", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=52, arm_r=44)]),
    3: dict(decor="room_table", cam=C, actors=[_actor(UMM, 620, seed=1.2, arm_l=56, arm_r=46)]),
    4: dict(decor="room_table", cam=D, actors=[_actor(JADD, 620, seed=1.8, arm_l=62, arm_r=48)]),
    5: dict(decor="street_well", cam=E, actors=[_actor(ADIL, 540, seed=1.1, arm_l=58, arm_r=44),
                                               _actor(JADD, 820, flip=True, seed=1.5, arm_l=60, arm_r=48)]),
    6: dict(decor="street_well", cam=F, actors=[_actor(JADD, 620, seed=1.3, arm_l=64, arm_r=48)]),
    7: dict(decor="street_well", cam=A, actors=[_actor(ADIL, 620, seed=1.9, arm_l=48, arm_r=44)]),
    8: dict(decor="bakery", cam=B, actors=[_actor(ADIL, 540, seed=1.2, arm_l=54, arm_r=44),
                                          _actor(BAKKAL, 820, flip=True, seed=1.6, arm_l=68, arm_r=48)]),
    9: dict(decor="bakery", cam=C, actors=[_actor(JADD, 620, seed=1.1, arm_l=60, arm_r=48)]),
    10: dict(decor="bakery", cam=D, actors=[_actor(ADIL, 620, seed=1.8, arm_l=44, arm_r=40)]),
    11: dict(decor="field_day", cam=E, actors=[_actor(ADIL, 540, seed=1.2, arm_l=56, arm_r=44),
                                              _actor(FALLAH, 820, flip=True, seed=1.9, arm_l=66, arm_r=48)]),
    12: dict(decor="field_day", cam=F, actors=[_actor(JADD, 620, seed=1.3, arm_l=62, arm_r=48)]),
    13: dict(decor="field_day", cam=A, actors=[_actor(ADIL, 620, seed=1.5, arm_l=50, arm_r=44)]),
    14: dict(decor="room_table", cam=B, actors=[_actor(ADIL, 620, seed=1.1, arm_l=46, arm_r=40)]),
    15: dict(decor="room_table", cam=C, actors=[_actor(ADIL, 620, seed=1.7, arm_l=58, arm_r=44)]),
    16: dict(decor="room_table", cam=D, actors=[_actor(ADIL, 620, seed=1.2, arm_l=62, arm_r=44)]),
    17: dict(decor="room_table", cam=E, actors=[_actor(UMM, 620, seed=1.8, arm_l=54, arm_r=46)]),
    18: dict(decor="room_table", cam=F, actors=[_actor(ADIL, 620, seed=1.1, arm_l=48, arm_r=44)]),
    19: dict(decor="room_table", cam=A, actors=[_actor(ADIL, 540, seed=1.6, arm_l=56, arm_r=44),
                                               _actor(UMM, 820, flip=True, seed=1.3, arm_l=52, arm_r=46)]),
    20: dict(decor="courtyard_bird", cam=B, actors=[_actor(ADIL, 600, seed=1.9, arm_l=52, arm_r=44)]),
    21: dict(decor="courtyard_bird", cam=C, actors=[_actor(ADIL, 600, seed=1.2, arm_l=64, arm_r=42)]),
    22: dict(decor="courtyard", cam=D, actors=[_actor(JADD, 620, seed=1.8, arm_l=58, arm_r=48)]),
    23: dict(decor="courtyard", cam=E, actors=[_actor(ADIL, 620, seed=1.1, arm_l=54, arm_r=44)]),
    24: dict(decor="courtyard", cam=F, actors=[_actor(ADIL, 600, seed=1.5, arm_l=70, arm_r=44)]),
    25: dict(decor="room", cam=A, actors=[_actor(UMM, 620, seed=1.2, arm_l=56, arm_r=46)]),
    26: dict(decor="courtyard_bird", cam=B, actors=[_actor(ADIL, 600, seed=1.9, arm_l=50, arm_r=44)]),
    27: dict(decor="courtyard_bird", cam=C, actors=[]),
}


def title_card():
    return room_table()


def moral_card():
    return courtyard_bird()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep62/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
