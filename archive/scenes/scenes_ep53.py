#!/usr/bin/env python3
"""scenes_ep53.py - «أَحتَرِمُ مُعَلِّمي» - the boy who was ashamed of his quiet voice."""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
HUMMAM = dict(kind="boy", s=1.26, fig=dict(dress=hx("#DCD6C0"), vest=hx("#8A5A4A")))
BOY = dict(kind="boy", s=1.24, fig=dict(dress=hx("#E8E0C8"), vest=hx("#6A6A8A")))
TEACHER = dict(kind="man", s=1.40, fig=dict(age="elder", robe=hx("#54606E"), vest=hx("#3E3226")))

S = 2.0
BOARD = (58, 84, 70)
BOARD_D = (44, 66, 56)
FRAME = (150, 108, 70)
CHALK = (238, 236, 226)


def room_board():
    """The classroom: the family room with a blackboard on the wall."""
    im = room().copy()
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    d.rectangle(P((664, 292), (996, 632)), fill=FRAME)
    d.rectangle(P((680, 306), (980, 618)), fill=BOARD)
    d.rectangle(P((680, 306), (980, 618)), outline=BOARD_D, width=int(4 * S))
    d.rectangle(P((668, 632), (992, 646)), fill=FRAME)
    for i, y in enumerate((360, 402, 444, 486)):
        w = (300, 250, 280, 190)[i]
        d.line(P((720, y), (720 + w, y)), fill=CHALK, width=int(5 * S))
    d.line(P((720, 528), (860, 528)), fill=CHALK, width=int(4 * S))
    return im


DECOR = dict(room_board=room_board, room=room, courtyard=courtyard,
             street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

IN = 1450

SCENES = {
    1: dict(decor="street_morning", cam=A, actors=[_actor(ADIL, 620, seed=1.1, arm_l=58, arm_r=54)]),
    2: dict(decor="room_board", cam=B, actors=[_actor(TEACHER, 420, y=IN, seed=1.6, arm_l=76, arm_r=44)]),
    3: dict(decor="room_board", cam=C, actors=[_actor(TEACHER, 460, y=IN, seed=1.2, arm_l=64, arm_r=48)]),
    4: dict(decor="room_board", cam=D, actors=[_actor(ADIL, 700, y=IN, seed=1.8, arm_l=84, arm_r=44)]),
    5: dict(decor="room_board", cam=E, actors=[_actor(ADIL, 700, y=IN, seed=1.1, arm_l=36, arm_r=40)]),
    6: dict(decor="room_board", cam=F, actors=[_actor(TEACHER, 500, y=IN, seed=1.5, arm_l=62, arm_r=48)]),
    7: dict(decor="courtyard", cam=A, actors=[_actor(BOY, 560, seed=1.2, arm_l=72, arm_r=44),
                                             _actor(HUMMAM, 820, flip=True, seed=1.9, arm_l=64, arm_r=48)]),
    8: dict(decor="courtyard", cam=B, actors=[_actor(BOY, 620, seed=1.7, arm_l=80, arm_r=44)]),
    9: dict(decor="courtyard", cam=C, actors=[_actor(ADIL, 620, seed=1.1, arm_l=58, arm_r=54)]),
    10: dict(decor="courtyard", cam=D, actors=[_actor(BOY, 620, seed=1.8, arm_l=70, arm_r=46)]),
    11: dict(decor="courtyard", cam=E, actors=[_actor(ADIL, 620, seed=1.3, arm_l=64, arm_r=48)]),
    12: dict(decor="courtyard", cam=F, actors=[_actor(BOY, 620, seed=1.9, arm_l=36, arm_r=40)]),
    13: dict(decor="room_board", cam=A, actors=[_actor(ADIL, 640, y=IN, seed=1.1, arm_l=70, arm_r=46)]),
    14: dict(decor="room_board", cam=B, actors=[_actor(TEACHER, 520, y=IN, seed=1.6, arm_l=62, arm_r=48),
                                               _actor(ADIL, 820, y=IN, flip=True, seed=1.2, arm_l=56, arm_r=58)]),
    15: dict(decor="room_board", cam=C, actors=[_actor(ADIL, 620, y=IN, seed=1.8, arm_l=64, arm_r=48)]),
    16: dict(decor="room_board", cam=D, actors=[_actor(TEACHER, 620, y=IN, seed=1.1, arm_l=66, arm_r=48)]),
    17: dict(decor="room_board", cam=E, actors=[_actor(ADIL, 520, y=IN, seed=1.7, arm_l=74, arm_r=46),
                                               _actor(TEACHER, 800, y=IN, flip=True, seed=1.3, arm_l=76, arm_r=44)]),
    18: dict(decor="room_board", cam=F, actors=[_actor(ADIL, 620, y=IN, seed=1.2, arm_l=44, arm_r=48)]),
    19: dict(decor="room_board", cam=A, actors=[_actor(TEACHER, 620, y=IN, seed=1.9, arm_l=64, arm_r=48)]),
    20: dict(decor="room_board", cam=B, actors=[_actor(ADIL, 700, y=IN, seed=1.4, arm_l=78, arm_r=44)]),
    21: dict(decor="room_board", cam=C, actors=[_actor(ADIL, 560, y=IN, seed=1.1, arm_l=84, arm_r=44),
                                               _actor(TEACHER, 840, y=IN, flip=True, seed=1.6, arm_l=84, arm_r=44)]),
    22: dict(decor="room_board", cam=D, actors=[_actor(BOY, 620, y=IN, seed=1.8, arm_l=64, arm_r=48)]),
    23: dict(decor="room_board", cam=E, actors=[_actor(ADIL, 620, y=IN, seed=1.3, arm_l=62, arm_r=48)]),
    24: dict(decor="room_board", cam=F, actors=[_actor(TEACHER, 620, y=IN, seed=1.9, arm_l=66, arm_r=48)]),
    25: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 520, seed=1.1, arm_l=58, arm_r=54),
                                              _actor(HUMMAM, 800, flip=True, seed=1.7, arm_l=56, arm_r=58)]),
    26: dict(decor="courtyard", cam=B, actors=[_actor(ADIL, 620, seed=1.5, arm_l=60, arm_r=50)]),
    27: dict(decor="courtyard", cam=C, actors=[]),
}


def title_card():
    return room_board()


def moral_card():
    return courtyard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep53/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
