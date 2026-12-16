#!/usr/bin/env python3
"""scenes_ep63.py - «قَطرَةٌ تُهِمّ» - the tap he learned to close."""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep31 import field_day
from scenes_ep36 import street_morning, street_well

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))
JAR = dict(kind="man", s=1.38, fig=dict(robe=hx("#6E7A52"), vest=hx("#4A3A2A")))
HUMMAM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#E8E2CE"), vest=hx("#5A6E8C")))

WATER = (126, 176, 198)
WATER_D = (96, 146, 172)
METAL = (150, 148, 140)
METAL_D = (116, 114, 108)


def yard_tap(running=True):
    """The yard wall with a water tap; a stream and a puddle when it is open."""
    im = courtyard().copy()
    W, H = im.size
    d = ImageDraw.Draw(im)
    x0, x1 = int(W * 0.360), int(W * 0.395)
    y0 = int(H * 0.600)
    d.rectangle((x0, y0, x1, y0 + 40), fill=METAL)
    d.rectangle((x1, y0 + 6, int(W * 0.425), y0 + 24), fill=METAL)
    d.rectangle((int(W * 0.415), y0 + 24, int(W * 0.425), y0 + 32), fill=METAL_D)
    d.ellipse((x0 - 10, y0 - 20, x0 + 34, y0 + 2), fill=METAL_D)
    if running:
        sx = int(W * 0.417)
        d.rectangle((sx, y0 + 32, sx + 9, int(H * 0.695)), fill=WATER)
        d.ellipse((int(W * 0.330), int(H * 0.690), int(W * 0.470), int(H * 0.716)),
                  fill=WATER_D)
        d.ellipse((int(W * 0.342), int(H * 0.692), int(W * 0.458), int(H * 0.711)),
                  fill=WATER)
    return im


def yard_tap_closed():
    return yard_tap(running=False)


def courtyard_plant():
    """The yard with a small green plant in a pot by the wall."""
    im = courtyard().copy()
    W, H = im.size
    d = ImageDraw.Draw(im)
    bx, by = int(W * 0.74), int(H * 0.615)
    d.ellipse((bx - 70, by - 12, bx + 70, by + 16), fill=(150, 126, 98))
    d.polygon([(bx - 44, by - 8), (bx + 44, by - 8), (bx + 32, by + 46),
               (bx - 32, by + 46)], fill=(186, 132, 96))
    d.rectangle((bx - 36, by + 2, bx + 36, by + 12), fill=(168, 116, 84))
    for dx, dy, w in ((-24, -66, 26), (0, -92, 30), (24, -70, 24)):
        d.polygon([(bx, by - 6), (bx + dx, by + dy), (bx + dx + w, by + dy + 20)],
                  fill=(104, 138, 84))
    d.line((bx, by - 6, bx, by - 80), fill=(88, 116, 70), width=8)
    return im


DECOR = dict(yard_tap=yard_tap, yard_tap_closed=yard_tap_closed,
             courtyard_plant=courtyard_plant, courtyard=courtyard,
             street_well=street_well, field_day=field_day, room=room,
             street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="yard_tap", cam=A, actors=[_actor(ADIL, 640, seed=1.1, arm_l=72, arm_r=46)]),
    2: dict(decor="yard_tap", cam=B, actors=[_actor(ADIL, 640, seed=1.6, arm_l=80, arm_r=44)]),
    3: dict(decor="yard_tap", cam=C, actors=[_actor(UMM, 640, seed=1.2, arm_l=58, arm_r=46)]),
    4: dict(decor="yard_tap", cam=D, actors=[_actor(ADIL, 640, seed=1.8, arm_l=54, arm_r=44)]),
    5: dict(decor="courtyard", cam=E, actors=[_actor(JADD, 620, seed=1.1, arm_l=60, arm_r=48)]),
    6: dict(decor="street_well", cam=F, actors=[_actor(ADIL, 540, seed=1.5, arm_l=56, arm_r=44),
                                               _actor(JADD, 820, flip=True, seed=1.3, arm_l=62, arm_r=48)]),
    7: dict(decor="street_well", cam=A, actors=[_actor(JADD, 620, seed=1.2, arm_l=66, arm_r=48)]),
    8: dict(decor="street_well", cam=B, actors=[_actor(ADIL, 620, seed=1.8, arm_l=48, arm_r=44)]),
    9: dict(decor="street_well", cam=C, actors=[_actor(JADD, 620, seed=1.1, arm_l=62, arm_r=48)]),
    10: dict(decor="street_well", cam=D, actors=[_actor(ADIL, 620, seed=1.6, arm_l=40, arm_r=40)]),
    11: dict(decor="field_day", cam=E, actors=[_actor(ADIL, 540, seed=1.3, arm_l=52, arm_r=44),
                                              _actor(JAR, 820, flip=True, seed=1.9, arm_l=64, arm_r=48)]),
    12: dict(decor="field_day", cam=F, actors=[_actor(JAR, 620, seed=1.2, arm_l=66, arm_r=48)]),
    13: dict(decor="field_day", cam=A, actors=[_actor(ADIL, 620, seed=1.7, arm_l=58, arm_r=44)]),
    14: dict(decor="field_day", cam=B, actors=[_actor(ADIL, 600, seed=1.1, arm_l=74, arm_r=44)]),
    15: dict(decor="field_day", cam=C, actors=[_actor(JAR, 620, seed=1.5, arm_l=58, arm_r=48)]),
    16: dict(decor="yard_tap_closed", cam=D, actors=[_actor(ADIL, 640, seed=1.2, arm_l=62, arm_r=44)]),
    17: dict(decor="yard_tap_closed", cam=E, actors=[_actor(ADIL, 640, seed=1.8, arm_l=54, arm_r=44)]),
    18: dict(decor="courtyard", cam=F, actors=[_actor(UMM, 620, seed=1.1, arm_l=56, arm_r=46)]),
    19: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 620, seed=1.6, arm_l=64, arm_r=44)]),
    20: dict(decor="courtyard_plant", cam=B, actors=[_actor(ADIL, 560, seed=1.3, arm_l=70, arm_r=44)]),
    21: dict(decor="courtyard_plant", cam=C, actors=[_actor(JADD, 620, seed=1.9, arm_l=58, arm_r=48)]),
    22: dict(decor="yard_tap", cam=D, actors=[_actor(HUMMAM, 640, seed=1.2, arm_l=66, arm_r=46)]),
    23: dict(decor="yard_tap", cam=E, actors=[_actor(ADIL, 640, seed=1.8, arm_l=58, arm_r=44)]),
    24: dict(decor="yard_tap", cam=F, actors=[_actor(HUMMAM, 640, seed=1.1, arm_l=48, arm_r=46)]),
    25: dict(decor="yard_tap", cam=A, actors=[_actor(ADIL, 640, seed=1.6, arm_l=62, arm_r=44)]),
    26: dict(decor="yard_tap_closed", cam=B, actors=[_actor(HUMMAM, 640, seed=1.3, arm_l=54, arm_r=46)]),
    27: dict(decor="street_well", cam=C, actors=[]),
}


def title_card():
    return yard_tap()


def moral_card():
    return street_well()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep63/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
