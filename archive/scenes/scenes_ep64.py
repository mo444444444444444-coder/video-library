#!/usr/bin/env python3
"""scenes_ep64.py - «لا نَضحَكُ عَلى أَحَد» - the new boy and the knot nobody knew."""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning, street_sunset
from scenes_ep60 import courtyard_ball

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))
KARIM = dict(kind="boy", s=1.24, fig=dict(dress=hx("#E4DCC8"), vest=hx("#8C7A5A")))
HUMMAM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#E8E2CE"), vest=hx("#5A6E8C")))
SALIM = dict(kind="boy", s=0.92, fig=dict(dress=hx("#F2EEDC"), vest=hx("#8C7AB0")))


def courtyard_ball_high():
    """The yard with the ball stuck above the reed fence."""
    im = courtyard().copy()
    W, H = im.size
    d = ImageDraw.Draw(im)
    bx, by = int(W * 0.58), int(H * 0.600)
    for i in range(-3, 4):
        d.line((bx + i * 20, by + 26, bx + i * 20, by + 74), fill=(104, 116, 78), width=7)
    d.line((bx - 74, by + 70, bx + 74, by + 70), fill=(126, 138, 96), width=10)
    d.ellipse((bx - 44, by - 46, bx + 44, by + 42), fill=(196, 96, 84))
    d.arc((bx - 32, by - 32, bx + 32, by + 26), 200, 340, fill=(232, 214, 196), width=10)
    return im


DECOR = dict(courtyard=courtyard, courtyard_ball=courtyard_ball,
             courtyard_ball_high=courtyard_ball_high, street_morning=street_morning,
             street_sunset=street_sunset, room=room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="courtyard", cam=A, actors=[_actor(KARIM, 600, seed=1.1, arm_l=44, arm_r=42)]),
    2: dict(decor="courtyard", cam=B, actors=[_actor(KARIM, 600, seed=1.6, arm_l=38, arm_r=40)]),
    3: dict(decor="courtyard", cam=C, actors=[_actor(ADIL, 540, seed=1.2, arm_l=64, arm_r=44),
                                              _actor(HUMMAM, 820, flip=True, seed=1.8, arm_l=52, arm_r=44)]),
    4: dict(decor="courtyard", cam=D, actors=[_actor(ADIL, 620, seed=1.1, arm_l=58, arm_r=44)]),
    5: dict(decor="courtyard", cam=E, actors=[_actor(KARIM, 600, seed=1.5, arm_l=36, arm_r=38)]),
    6: dict(decor="courtyard", cam=F, actors=[_actor(JADD, 620, seed=1.3, arm_l=58, arm_r=48)]),
    7: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 620, seed=1.9, arm_l=44, arm_r=42)]),
    8: dict(decor="courtyard", cam=B, actors=[_actor(JADD, 620, seed=1.2, arm_l=62, arm_r=48)]),
    9: dict(decor="courtyard", cam=C, actors=[_actor(ADIL, 620, seed=1.6, arm_l=38, arm_r=40)]),
    10: dict(decor="courtyard", cam=D, actors=[_actor(JADD, 620, seed=1.1, arm_l=56, arm_r=46)]),
    11: dict(decor="courtyard_ball_high", cam=E, actors=[_actor(ADIL, 600, seed=1.8, arm_l=70, arm_r=44)]),
    12: dict(decor="courtyard_ball_high", cam=F, actors=[_actor(ADIL, 520, seed=1.2, arm_l=76, arm_r=44),
                                                        _actor(HUMMAM, 820, flip=True, seed=1.5, arm_l=64, arm_r=46)]),
    13: dict(decor="courtyard_ball_high", cam=A, actors=[_actor(KARIM, 600, seed=1.1, arm_l=54, arm_r=44)]),
    14: dict(decor="courtyard_ball_high", cam=B, actors=[_actor(KARIM, 600, seed=1.7, arm_l=74, arm_r=44)]),
    15: dict(decor="courtyard", cam=C, actors=[_actor(ADIL, 520, seed=1.3, arm_l=58, arm_r=44),
                                              _actor(SALIM, 820, flip=True, seed=1.9, arm_l=52, arm_r=42)]),
    16: dict(decor="courtyard", cam=D, actors=[_actor(HUMMAM, 620, seed=1.1, arm_l=60, arm_r=46)]),
    17: dict(decor="courtyard", cam=E, actors=[_actor(KARIM, 620, seed=1.5, arm_l=62, arm_r=44)]),
    18: dict(decor="courtyard", cam=F, actors=[_actor(ADIL, 620, seed=1.2, arm_l=36, arm_r=38)]),
    19: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 540, seed=1.8, arm_l=62, arm_r=44),
                                              _actor(KARIM, 820, flip=True, seed=1.3, arm_l=48, arm_r=42)]),
    20: dict(decor="courtyard", cam=B, actors=[_actor(KARIM, 620, seed=1.1, arm_l=46, arm_r=42)]),
    21: dict(decor="courtyard_ball", cam=C, actors=[_actor(ADIL, 560, seed=1.6, arm_l=58, arm_r=44)]),
    22: dict(decor="street_sunset", cam=D, actors=[_actor(ADIL, 540, seed=1.2, arm_l=64, arm_r=44),
                                                  _actor(KARIM, 800, flip=True, seed=1.8, arm_l=50, arm_r=42)]),
    23: dict(decor="street_sunset", cam=E, actors=[_actor(KARIM, 600, seed=1.1, arm_l=52, arm_r=42)]),
    24: dict(decor="courtyard", cam=F, actors=[_actor(ADIL, 620, seed=1.5, arm_l=56, arm_r=44)]),
    25: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 520, seed=1.3, arm_l=54, arm_r=44),
                                              _actor(HUMMAM, 820, flip=True, seed=1.9, arm_l=48, arm_r=44)]),
    26: dict(decor="courtyard", cam=B, actors=[_actor(HUMMAM, 620, seed=1.2, arm_l=50, arm_r=44)]),
    27: dict(decor="courtyard_ball", cam=C, actors=[]),
}


def title_card():
    return courtyard()


def moral_card():
    return courtyard_ball()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep64/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
