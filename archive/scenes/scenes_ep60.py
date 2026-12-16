#!/usr/bin/env python3
"""scenes_ep60.py - «أَستَأذِنُ أَوَّلًا» - the door he learned to knock on."""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))
AKH = dict(kind="boy", s=0.98, fig=dict(dress=hx("#EFE8D4"), vest=hx("#C08A6A")))
HUMMAM = dict(kind="boy", s=1.22, fig=dict(dress=hx("#E8E2CE"), vest=hx("#5A6E8C")))

S = 2.0
DOOR = (150, 108, 72)
DOOR_D = (118, 82, 54)
KNOB = (214, 182, 108)
BALL = (196, 96, 84)


def room_door():
    """A plain interior wall with one closed wooden door, ready to be knocked on."""
    base = room()
    W, H = base.size
    im = Image.new("RGB", (W, H), base.getpixel((5, 5)))
    d = ImageDraw.Draw(im)
    floor_y = int(H * 0.655)
    d.rectangle((0, floor_y, W, H), fill=(110, 78, 46))
    d.rectangle((0, floor_y - 16, W, floor_y), fill=(150, 116, 78))
    for i in range(6):
        yy = floor_y + 40 + i * 210
        d.line((0, yy, W, yy), fill=(96, 68, 40), width=6)
    x0, x1 = int(W * 0.29), int(W * 0.71)
    y0, y1 = int(H * 0.255), floor_y
    d.rectangle((x0 - 26, y0 - 26, x1 + 26, y1), fill=(120, 92, 64))
    d.rectangle((x0, y0, x1, y1), fill=DOOR)
    d.rectangle((x0 + 46, y0 + 60, x1 - 46, y0 + int((y1 - y0) * 0.42)), fill=DOOR_D)
    d.rectangle((x0 + 46, y0 + int((y1 - y0) * 0.48), x1 - 46, y1 - 90), fill=DOOR_D)
    d.ellipse((x1 - 120, y0 + int((y1 - y0) * 0.60), x1 - 74, y0 + int((y1 - y0) * 0.60) + 46),
              fill=KNOB)
    return im


def courtyard_ball():
    """The yard with a small ball lying on the ground."""
    im = courtyard().copy()
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    d.ellipse(P((560, GROUND - 6), (700, GROUND + 20)), fill=(150, 126, 98))
    d.ellipse(P((576, GROUND - 74), (684, GROUND - 2)), fill=BALL)
    d.arc(P((590, GROUND - 64), (670, GROUND - 12)), 200, 340, fill=(232, 214, 196),
          width=int(5 * S))
    return im


DECOR = dict(room_door=room_door, courtyard=courtyard, courtyard_ball=courtyard_ball,
             room=room, street_morning=street_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="room_door", cam=A, actors=[_actor(ADIL, 640, seed=1.1, arm_l=70, arm_r=46)]),
    2: dict(decor="room_door", cam=B, actors=[_actor(UMM, 640, seed=1.6, arm_l=58, arm_r=46)]),
    3: dict(decor="room_door", cam=C, actors=[_actor(ADIL, 640, seed=1.2, arm_l=76, arm_r=44)]),
    4: dict(decor="room_door", cam=D, actors=[_actor(UMM, 640, seed=1.8, arm_l=56, arm_r=46)]),
    5: dict(decor="room_door", cam=E, actors=[_actor(ADIL, 640, seed=1.1, arm_l=44, arm_r=40)]),
    6: dict(decor="room_door", cam=F, actors=[_actor(ADIL, 640, seed=1.5, arm_l=68, arm_r=46)]),
    7: dict(decor="room_door", cam=A, actors=[_actor(UMM, 640, seed=1.3, arm_l=52, arm_r=46)]),
    8: dict(decor="room_door", cam=B, actors=[_actor(ADIL, 640, seed=1.9, arm_l=56, arm_r=44)]),
    9: dict(decor="room_door", cam=C, actors=[_actor(UMM, 640, seed=1.2, arm_l=60, arm_r=48)]),
    10: dict(decor="room_door", cam=D, actors=[_actor(ADIL, 640, seed=1.6, arm_l=50, arm_r=44)]),
    11: dict(decor="courtyard_ball", cam=E, actors=[_actor(ADIL, 600, seed=1.1, arm_l=64, arm_r=46)]),
    12: dict(decor="courtyard_ball", cam=F, actors=[_actor(ADIL, 600, seed=1.8, arm_l=72, arm_r=44)]),
    13: dict(decor="courtyard_ball", cam=A, actors=[_actor(AKH, 600, seed=1.2, arm_l=44, arm_r=40)]),
    14: dict(decor="courtyard_ball", cam=B, actors=[_actor(ADIL, 600, seed=1.5, arm_l=58, arm_r=46)]),
    15: dict(decor="courtyard_ball", cam=C, actors=[_actor(JADD, 620, seed=1.3, arm_l=62, arm_r=48)]),
    16: dict(decor="courtyard_ball", cam=D, actors=[_actor(ADIL, 540, seed=1.9, arm_l=60, arm_r=44),
                                                   _actor(AKH, 840, flip=True, seed=1.2, arm_l=44, arm_r=42)]),
    17: dict(decor="courtyard_ball", cam=E, actors=[_actor(AKH, 600, seed=1.6, arm_l=52, arm_r=44)]),
    18: dict(decor="courtyard_ball", cam=F, actors=[_actor(ADIL, 600, seed=1.1, arm_l=48, arm_r=44)]),
    19: dict(decor="room_door", cam=A, actors=[_actor(HUMMAM, 640, seed=1.7, arm_l=66, arm_r=46)]),
    20: dict(decor="room_door", cam=B, actors=[_actor(ADIL, 640, seed=1.2, arm_l=62, arm_r=44)]),
    21: dict(decor="room_door", cam=C, actors=[_actor(HUMMAM, 640, seed=1.8, arm_l=56, arm_r=46)]),
    22: dict(decor="room_door", cam=D, actors=[_actor(ADIL, 640, seed=1.1, arm_l=54, arm_r=44)]),
    23: dict(decor="room_door", cam=E, actors=[_actor(ADIL, 540, seed=1.6, arm_l=52, arm_r=44),
                                              _actor(HUMMAM, 840, flip=True, seed=1.3, arm_l=48, arm_r=46)]),
    24: dict(decor="room_door", cam=F, actors=[_actor(ADIL, 640, seed=1.9, arm_l=66, arm_r=46)]),
    25: dict(decor="room_door", cam=A, actors=[_actor(UMM, 640, seed=1.2, arm_l=58, arm_r=46)]),
    26: dict(decor="room_door", cam=B, actors=[_actor(ADIL, 640, seed=1.5, arm_l=62, arm_r=44)]),
    27: dict(decor="courtyard", cam=C, actors=[]),
}


def title_card():
    return room_door()


def moral_card():
    return courtyard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep60/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
