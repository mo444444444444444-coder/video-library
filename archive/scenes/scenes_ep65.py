#!/usr/bin/env python3
"""scenes_ep65.py - «يَدٌ لِلعَمِّ سالِم» - the basket he carried for an old neighbour."""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning, street_sunset

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="man", s=1.40, fig=dict(age="elder", robe=hx("#8C8272"), vest=hx("#5A5244")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))
HUMMAM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#E8E2CE"), vest=hx("#5A6E8C")))

WICKER = (186, 146, 96)
WICKER_D = (166, 128, 82)


def _basket(d, cx, cy, w=150, h=110):
    """A woven basket centred on (cx, cy) with a contact shadow."""
    d.ellipse((cx - w * 0.62, cy + h * 0.42, cx + w * 0.62, cy + h * 0.62),
              fill=(150, 126, 98))
    d.polygon([(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2),
               (cx + w * 0.36, cy + h * 0.45), (cx - w * 0.36, cy + h * 0.45)],
              fill=WICKER)
    d.ellipse((cx - w / 2, cy - h * 0.62, cx + w / 2, cy - h * 0.36), fill=WICKER_D)
    for i in range(-2, 3):
        d.line((cx + i * w * 0.16, cy - h * 0.30, cx + i * w * 0.14, cy + h * 0.40),
               fill=WICKER_D, width=5)


def street_basket_low():
    """The basket set down on the ground by the wall."""
    im = street_morning().copy()
    W, H = im.size
    _basket(ImageDraw.Draw(im), int(W * 0.66), int(H * 0.66), w=170, h=120)
    return im


def street_basket_carry():
    """The basket at carrying height, beside the boy's hands."""
    im = street_morning().copy()
    W, H = im.size
    _basket(ImageDraw.Draw(im), int(W * 0.34), int(H * 0.655), w=150, h=110)
    return im


def street_basket_ground():
    """The basket beside the door with shopping inside."""
    im = street_morning().copy()
    W, H = im.size
    d = ImageDraw.Draw(im)
    cx, cy = int(W * 0.68), int(H * 0.655)
    _basket(d, cx, cy, w=160, h=115)
    d.ellipse((cx - 40, cy - 62, cx - 4, cy - 26), fill=(214, 178, 120))
    d.ellipse((cx - 2, cy - 68, cx + 34, cy - 32), fill=(226, 196, 138))
    d.rectangle((cx + 34, cy - 60, cx + 74, cy - 26), fill=(238, 236, 226))
    return im


DECOR = dict(street_morning=street_morning, street_basket_low=street_basket_low,
             street_basket_carry=street_basket_carry,
             street_basket_ground=street_basket_ground,
             courtyard=courtyard, street_sunset=street_sunset, room=room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="street_morning", cam=A, actors=[_actor(ADIL, 600, seed=1.1, arm_l=74, arm_r=46)]),
    2: dict(decor="street_morning", cam=B, actors=[_actor(SALIM, 620, seed=1.6, arm_l=52, arm_r=44)]),
    3: dict(decor="street_morning", cam=C, actors=[_actor(SALIM, 620, seed=1.2, arm_l=48, arm_r=42)]),
    4: dict(decor="street_morning", cam=D, actors=[_actor(ADIL, 620, seed=1.8, arm_l=58, arm_r=44)]),
    5: dict(decor="street_morning", cam=E, actors=[_actor(SALIM, 620, seed=1.1, arm_l=54, arm_r=46)]),
    6: dict(decor="street_basket_low", cam=F, actors=[_actor(SALIM, 560, seed=1.5, arm_l=44, arm_r=42)]),
    7: dict(decor="street_basket_low", cam=A, actors=[_actor(SALIM, 560, seed=1.3, arm_l=40, arm_r=40)]),
    8: dict(decor="street_basket_low", cam=B, actors=[_actor(ADIL, 560, seed=1.9, arm_l=46, arm_r=44)]),
    9: dict(decor="street_basket_low", cam=C, actors=[_actor(ADIL, 560, seed=1.2, arm_l=62, arm_r=44)]),
    10: dict(decor="street_basket_low", cam=D, actors=[_actor(SALIM, 560, seed=1.6, arm_l=52, arm_r=44)]),
    11: dict(decor="street_basket_carry", cam=E, actors=[_actor(ADIL, 340, seed=1.1, arm_l=70, arm_r=44)]),
    12: dict(decor="street_basket_carry", cam=F, actors=[_actor(ADIL, 340, seed=1.7, arm_l=76, arm_r=44)]),
    13: dict(decor="street_morning", cam=A, actors=[_actor(ADIL, 520, seed=1.2, arm_l=58, arm_r=44),
                                                   _actor(SALIM, 800, flip=True, seed=1.8, arm_l=46, arm_r=44)]),
    14: dict(decor="street_morning", cam=B, actors=[_actor(SALIM, 620, seed=1.1, arm_l=52, arm_r=44)]),
    15: dict(decor="courtyard", cam=C, actors=[_actor(ADIL, 560, seed=1.5, arm_l=62, arm_r=44)]),
    16: dict(decor="courtyard", cam=D, actors=[_actor(SALIM, 620, seed=1.3, arm_l=50, arm_r=44)]),
    17: dict(decor="courtyard", cam=E, actors=[_actor(HUMMAM, 620, seed=1.9, arm_l=56, arm_r=46)]),
    18: dict(decor="street_morning", cam=F, actors=[_actor(ADIL, 600, seed=1.2, arm_l=48, arm_r=42)]),
    19: dict(decor="street_morning", cam=A, actors=[_actor(ADIL, 600, seed=1.6, arm_l=56, arm_r=44)]),
    20: dict(decor="street_morning", cam=B, actors=[_actor(SALIM, 620, seed=1.1, arm_l=52, arm_r=44)]),
    21: dict(decor="street_morning", cam=C, actors=[_actor(ADIL, 620, seed=1.7, arm_l=64, arm_r=44)]),
    22: dict(decor="street_basket_ground", cam=D, actors=[_actor(ADIL, 540, seed=1.3, arm_l=70, arm_r=44)]),
    23: dict(decor="courtyard", cam=E, actors=[_actor(JADD, 620, seed=1.9, arm_l=58, arm_r=48)]),
    24: dict(decor="courtyard", cam=F, actors=[_actor(ADIL, 620, seed=1.2, arm_l=52, arm_r=44)]),
    25: dict(decor="courtyard", cam=A, actors=[_actor(JADD, 620, seed=1.6, arm_l=62, arm_r=48)]),
    26: dict(decor="street_sunset", cam=B, actors=[_actor(SALIM, 620, seed=1.1, arm_l=48, arm_r=44)]),
    27: dict(decor="street_morning", cam=C, actors=[]),
}


def title_card():
    return street_basket_carry()


def moral_card():
    return street_morning()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep65/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
