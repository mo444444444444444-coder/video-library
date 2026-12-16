#!/usr/bin/env python3
"""scenes_ep67.py - «رَتِّب قَبلَ النَّوم» - the room that was ready in the morning."""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
ABU = dict(kind="man", s=1.44, fig=dict(robe=hx("#5A6472"), vest=hx("#4A3A2A")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))

SHOE = (110, 84, 58)
SHOE_D = (86, 64, 44)
BAG = (150, 112, 74)
BAG_D = (116, 84, 54)
BOOK = (176, 96, 84)
BOOK2 = (94, 122, 150)
BOOK3 = (198, 168, 96)


def _shoe(d, cx, cy, w=110, h=52):
    d.ellipse((cx - w * 0.55, cy + h * 0.30, cx + w * 0.55, cy + h * 0.52), fill=(150, 126, 98))
    d.polygon([(cx - w / 2, cy + h / 2), (cx - w / 2 + 8, cy - h * 0.2),
               (cx + w * 0.1, cy - h * 0.45), (cx + w / 2, cy - h * 0.1),
               (cx + w / 2, cy + h / 2)], fill=SHOE)
    d.rectangle((cx - w / 2, cy + h * 0.30, cx + w / 2, cy + h / 2), fill=SHOE_D)


def _book(d, x, y, w=150, h=26, col=BOOK, tilt=0):
    if tilt:
        d.polygon([(x, y), (x + w, y - tilt), (x + w, y - tilt + h), (x, y + h)], fill=col)
        d.polygon([(x + 6, y + 4), (x + w - 6, y - tilt + 4), (x + w - 6, y - tilt + h - 6),
                   (x + 6, y + h - 6)], fill=(240, 234, 220))
    else:
        d.rectangle((x, y, x + w, y + h), fill=col)
        d.rectangle((x + 6, y + 4, x + w - 6, y + h - 6), fill=(240, 234, 220))


def room_messy():
    """The room with the shoes in the middle, the bag dropped and books about."""
    im = room().copy()
    W, H = im.size
    d = ImageDraw.Draw(im)
    _shoe(d, int(W * 0.46), int(H * 0.700), w=130, h=58)
    _shoe(d, int(W * 0.60), int(H * 0.722), w=130, h=58)
    _shoe(d, int(W * 0.36), int(H * 0.735), w=130, h=58)
    d.ellipse((int(W * 0.60), int(H * 0.690), int(W * 0.90), int(H * 0.730)),
              fill=(150, 126, 98))
    d.rectangle((int(W * 0.62), int(H * 0.600), int(W * 0.86), int(H * 0.700)), fill=BAG)
    d.rectangle((int(W * 0.62), int(H * 0.640), int(W * 0.86), int(H * 0.660)), fill=BAG_D)
    d.arc((int(W * 0.68), int(H * 0.545), int(W * 0.80), int(H * 0.620)), 180, 360,
          fill=BAG_D, width=10)
    _book(d, int(W * 0.20), int(H * 0.690), w=180, h=30, col=BOOK, tilt=16)
    _book(d, int(W * 0.24), int(H * 0.720), w=160, h=28, col=BOOK2, tilt=-12)
    _book(d, int(W * 0.52), int(H * 0.760), w=170, h=28, col=BOOK3)
    return im


def room_tidy():
    """The same room with the shoes in a row, the bag on its nail and books stacked."""
    im = room().copy()
    W, H = im.size
    d = ImageDraw.Draw(im)
    for i, fx in enumerate((0.18, 0.27, 0.36)):
        _shoe(d, int(W * fx), int(H * 0.745), w=120, h=54)
    d.rectangle((int(W * 0.74), int(H * 0.560), int(W * 0.79), int(H * 0.585)), fill=(120, 92, 64))
    d.rectangle((int(W * 0.755), int(H * 0.585), int(W * 0.885), int(H * 0.700)), fill=BAG)
    d.rectangle((int(W * 0.755), int(H * 0.625), int(W * 0.885), int(H * 0.645)), fill=BAG_D)
    d.arc((int(W * 0.795), int(H * 0.545), int(W * 0.845), int(H * 0.600)), 200, 340,
          fill=BAG_D, width=8)
    _book(d, int(W * 0.46), int(H * 0.700), w=180, h=28, col=BOOK2)
    _book(d, int(W * 0.46), int(H * 0.674), w=170, h=26, col=BOOK)
    _book(d, int(W * 0.46), int(H * 0.650), w=160, h=24, col=BOOK3)
    return im


DECOR = dict(room=room, room_messy=room_messy, room_tidy=room_tidy,
             courtyard=courtyard, street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="room_messy", cam=A, actors=[_actor(ADIL, 620, seed=1.1, arm_l=70, arm_r=46)]),
    2: dict(decor="room_messy", cam=B, actors=[_actor(ADIL, 620, seed=1.6, arm_l=52, arm_r=44)]),
    3: dict(decor="room_messy", cam=C, actors=[_actor(ADIL, 620, seed=1.2, arm_l=64, arm_r=44)]),
    4: dict(decor="room_messy", cam=D, actors=[_actor(UMM, 620, seed=1.8, arm_l=58, arm_r=46)]),
    5: dict(decor="room_messy", cam=E, actors=[_actor(ADIL, 620, seed=1.1, arm_l=44, arm_r=42)]),
    6: dict(decor="room_messy", cam=F, actors=[_actor(ADIL, 620, seed=1.5, arm_l=36, arm_r=38)]),
    7: dict(decor="room_messy", cam=A, actors=[_actor(ADIL, 620, seed=1.3, arm_l=56, arm_r=44)]),
    8: dict(decor="room_messy", cam=B, actors=[_actor(ADIL, 620, seed=1.9, arm_l=62, arm_r=44)]),
    9: dict(decor="room_messy", cam=C, actors=[_actor(UMM, 620, seed=1.2, arm_l=54, arm_r=46)]),
    10: dict(decor="room_messy", cam=D, actors=[_actor(ADIL, 620, seed=1.6, arm_l=40, arm_r=40)]),
    11: dict(decor="room_messy", cam=E, actors=[_actor(ABU, 620, seed=1.1, arm_l=48, arm_r=44)]),
    12: dict(decor="room_messy", cam=F, actors=[_actor(ABU, 620, seed=1.7, arm_l=58, arm_r=48)]),
    13: dict(decor="room_messy", cam=A, actors=[_actor(ADIL, 620, seed=1.2, arm_l=36, arm_r=38)]),
    14: dict(decor="room_messy", cam=B, actors=[_actor(JADD, 620, seed=1.8, arm_l=58, arm_r=48)]),
    15: dict(decor="room", cam=C, actors=[_actor(ADIL, 620, seed=1.1, arm_l=52, arm_r=44)]),
    16: dict(decor="room", cam=D, actors=[_actor(JADD, 620, seed=1.5, arm_l=62, arm_r=48)]),
    17: dict(decor="room_tidy", cam=E, actors=[_actor(ADIL, 560, seed=1.3, arm_l=66, arm_r=44)]),
    18: dict(decor="room_tidy", cam=F, actors=[_actor(ADIL, 560, seed=1.9, arm_l=74, arm_r=44)]),
    19: dict(decor="room_tidy", cam=A, actors=[_actor(ADIL, 560, seed=1.2, arm_l=64, arm_r=44)]),
    20: dict(decor="room_tidy", cam=B, actors=[_actor(ADIL, 560, seed=1.6, arm_l=58, arm_r=44)]),
    21: dict(decor="room_tidy", cam=C, actors=[_actor(UMM, 620, seed=1.1, arm_l=54, arm_r=46)]),
    22: dict(decor="room_tidy", cam=D, actors=[_actor(ADIL, 620, seed=1.7, arm_l=48, arm_r=42)]),
    23: dict(decor="room_tidy", cam=E, actors=[_actor(ADIL, 620, seed=1.2, arm_l=56, arm_r=44)]),
    24: dict(decor="room_tidy", cam=F, actors=[_actor(JADD, 620, seed=1.8, arm_l=60, arm_r=48)]),
    25: dict(decor="room_tidy", cam=A, actors=[_actor(ADIL, 620, seed=1.1, arm_l=62, arm_r=44)]),
    26: dict(decor="room_tidy", cam=B, actors=[_actor(UMM, 620, seed=1.5, arm_l=56, arm_r=46)]),
    27: dict(decor="room_tidy", cam=C, actors=[]),
}


def title_card():
    return room_tidy()


def moral_card():
    return room_tidy()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep67/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
