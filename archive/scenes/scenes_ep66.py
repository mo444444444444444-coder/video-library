#!/usr/bin/env python3
"""scenes_ep66.py - «أَعتَرِفُ أَمامَ الجَميع» - the jar he broke and owned."""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning, street_sunset

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=0.92, fig=dict(dress=hx("#F2EEDC"), vest=hx("#8C7AB0")))
HUMMAM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#E8E2CE"), vest=hx("#5A6E8C")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))
JAR_MAN = dict(kind="man", s=1.38, fig=dict(robe=hx("#7A6A52"), vest=hx("#4A3A2A")))

CLAY = (186, 132, 96)
CLAY_D = (152, 104, 74)


def _jar(d, cx, base_y, w=120, h=170):
    d.ellipse((cx - w * 0.62, base_y - 10, cx + w * 0.62, base_y + 14), fill=(150, 126, 98))
    d.ellipse((cx - w / 2, base_y - h, cx + w / 2, base_y - h * 0.2), fill=CLAY)
    d.rectangle((cx - w * 0.34, base_y - h * 1.02, cx + w * 0.34, base_y - h * 0.72), fill=CLAY)
    d.ellipse((cx - w * 0.40, base_y - h * 1.08, cx + w * 0.40, base_y - h * 0.92), fill=CLAY_D)
    d.rectangle((cx - w * 0.30, base_y - h * 0.66, cx + w * 0.30, base_y - h * 0.52),
                fill=(206, 158, 118))


def courtyard_jar():
    """The yard with the neighbour's clay jar standing by the wall."""
    im = courtyard().copy()
    W, H = im.size
    _jar(ImageDraw.Draw(im), int(W * 0.30), int(H * 0.685), w=int(W * 0.13), h=int(H * 0.115))
    return im


def courtyard_jar_broken():
    """The same jar in pieces on the ground."""
    im = courtyard().copy()
    W, H = im.size
    d = ImageDraw.Draw(im)
    cx, by = int(W * 0.30), int(H * 0.685)
    d.ellipse((cx - 130, by - 14, cx + 130, by + 22), fill=(150, 126, 98))
    for dx, dy, w, h in ((-90, -34, 62, 30), (-30, -52, 70, 40), (34, -30, 56, 26),
                         (86, -46, 46, 24), (-60, -10, 52, 22), (16, -8, 48, 20)):
        d.polygon([(cx + dx, by + dy), (cx + dx + w, by + dy - 10),
                   (cx + dx + w - 8, by + dy + h), (cx + dx + 6, by + dy + h - 4)],
                  fill=CLAY if (dx + dy) % 2 else CLAY_D)
    d.rectangle((cx - 96, by - 96, cx - 40, by - 52), fill=CLAY)
    return im


def courtyard_crowd():
    """The yard at dusk with the neighbours gathered."""
    im = street_sunset().copy()
    return im


DECOR = dict(courtyard=courtyard, courtyard_jar=courtyard_jar,
             courtyard_jar_broken=courtyard_jar_broken,
             street_morning=street_morning, street_sunset=street_sunset, room=room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="courtyard_jar", cam=A, actors=[_actor(ADIL, 560, seed=1.1, arm_l=74, arm_r=46),
                                                 _actor(HUMMAM, 840, flip=True, seed=1.6, arm_l=52, arm_r=44)]),
    2: dict(decor="courtyard_jar", cam=B, actors=[_actor(ADIL, 560, seed=1.6, arm_l=80, arm_r=44)]),
    3: dict(decor="courtyard_jar_broken", cam=C, actors=[_actor(ADIL, 560, seed=1.2, arm_l=40, arm_r=40)]),
    4: dict(decor="courtyard_jar_broken", cam=D, actors=[_actor(HUMMAM, 620, seed=1.8, arm_l=54, arm_r=44)]),
    5: dict(decor="courtyard_jar_broken", cam=E, actors=[_actor(ADIL, 620, seed=1.1, arm_l=48, arm_r=42)]),
    6: dict(decor="courtyard_jar_broken", cam=F, actors=[_actor(SALIM, 620, seed=1.5, arm_l=58, arm_r=44)]),
    7: dict(decor="courtyard_jar_broken", cam=A, actors=[_actor(ADIL, 620, seed=1.3, arm_l=52, arm_r=42)]),
    8: dict(decor="courtyard_jar_broken", cam=B, actors=[_actor(HUMMAM, 540, seed=1.9, arm_l=46, arm_r=44),
                                                        _actor(SALIM, 820, flip=True, seed=1.2, arm_l=46, arm_r=42)]),
    9: dict(decor="courtyard_jar_broken", cam=C, actors=[_actor(JADD, 620, seed=1.1, arm_l=58, arm_r=48)]),
    10: dict(decor="courtyard_jar_broken", cam=D, actors=[_actor(JADD, 620, seed=1.6, arm_l=62, arm_r=48)]),
    11: dict(decor="courtyard_jar_broken", cam=E, actors=[_actor(ADIL, 620, seed=1.3, arm_l=36, arm_r=38)]),
    12: dict(decor="room", cam=F, actors=[_actor(ADIL, 620, seed=1.9, arm_l=40, arm_r=40)]),
    13: dict(decor="room", cam=A, actors=[_actor(ADIL, 620, seed=1.2, arm_l=44, arm_r=42)]),
    14: dict(decor="street_sunset", cam=B, actors=[_actor(ADIL, 600, seed=1.6, arm_l=58, arm_r=44)]),
    15: dict(decor="street_sunset", cam=C, actors=[_actor(ADIL, 540, seed=1.1, arm_l=54, arm_r=44),
                                                  _actor(JAR_MAN, 820, flip=True, seed=1.8, arm_l=52, arm_r=48)]),
    16: dict(decor="street_sunset", cam=D, actors=[_actor(ADIL, 600, seed=1.5, arm_l=64, arm_r=44)]),
    17: dict(decor="street_sunset", cam=E, actors=[_actor(JAR_MAN, 620, seed=1.3, arm_l=58, arm_r=48)]),
    18: dict(decor="street_sunset", cam=F, actors=[_actor(ADIL, 600, seed=1.9, arm_l=48, arm_r=44)]),
    19: dict(decor="street_sunset", cam=A, actors=[_actor(JADD, 620, seed=1.2, arm_l=56, arm_r=46)]),
    20: dict(decor="courtyard_jar_broken", cam=B, actors=[_actor(ADIL, 600, seed=1.6, arm_l=70, arm_r=44)]),
    21: dict(decor="courtyard_jar_broken", cam=C, actors=[_actor(ADIL, 600, seed=1.1, arm_l=64, arm_r=44)]),
    22: dict(decor="courtyard_jar", cam=D, actors=[_actor(ADIL, 560, seed=1.8, arm_l=76, arm_r=44)]),
    23: dict(decor="courtyard_jar", cam=E, actors=[_actor(JAR_MAN, 620, seed=1.3, arm_l=58, arm_r=48)]),
    24: dict(decor="courtyard", cam=F, actors=[_actor(HUMMAM, 620, seed=1.9, arm_l=52, arm_r=44)]),
    25: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 620, seed=1.2, arm_l=56, arm_r=44)]),
    26: dict(decor="courtyard", cam=B, actors=[_actor(JADD, 540, seed=1.6, arm_l=60, arm_r=48),
                                              _actor(ADIL, 820, flip=True, seed=1.1, arm_l=54, arm_r=44)]),
    27: dict(decor="courtyard", cam=C, actors=[]),
}


def title_card():
    return courtyard_jar()


def moral_card():
    return courtyard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep66/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
