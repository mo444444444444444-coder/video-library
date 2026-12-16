#!/usr/bin/env python3
"""scenes_ep114.py - «لا أَفتَحِ البابَ لِغَريب» - the knock Adil did not answer.

New plate for this episode: hall_door() - the inside of the house: a warm sand
plaster wall, the wooden street door with its latch and a small window, a mat at
the door and a wooden stool, every object standing on the ground line. The home
room is reused for the family talks and the yard for the mother's laundry.

Plate rules (parent, 15 Dec): every object's base sits ON the ground line; the
title card and the ending card both sit on a bare wall (wall_clean()).
Scene-to-scene transitions are HARD CUTS (parent, 15 Dec 16:44) - no dissolve.
"""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SIS = dict(kind="granny", s=0.92, fig=dict(dress=hx("#E8D8C8"), age="girl"))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
AB = dict(kind="man", s=1.32, fig=dict(robe=hx("#E4DECA"), vest=hx("#6A7A8A"),
                                      head="turban", beard_len="short"))
JAR = dict(kind="man", s=1.28, fig=dict(robe=hx("#E8E2D2"), vest=hx("#8A7A5A"),
                                       head="turban", beard_len="long"))

S = 2.0
# warm sand plaster: a third bare-wall tone (ep111 brick, ep112 warm boards,
# ep113 cool plaster)
WALL = (222, 198, 158)
WALL_D = (196, 172, 134)
EARTH = (172, 146, 112)
EARTH_D = (150, 126, 96)
DOOR = (156, 112, 74)
DOOR_D = (128, 90, 58)
DOOR_L = (176, 132, 92)
BRASS = (196, 170, 96)
MAT = (176, 150, 116)
MAT_D = (150, 126, 96)
WOOD = (170, 130, 90)


def P(*xy):
    return [(a * S, b * S) for a, b in xy]


def hall_door():
    """Inside the house: the street door with its latch and window, a mat at the
    door and a wooden stool, all standing on the ground line."""
    im = Image.new("RGB", (2160, 3840), WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 720), (1080, GROUND)), fill=WALL)
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=EARTH)
    for y in range(GROUND + 50, 1920, 100):
        d.rectangle(P((0, y), (1080, y + 6)), fill=EARTH_D)
    d.rectangle(P((0, GROUND - 16), (1080, GROUND + 6)), fill=WALL_D)
    # the door frame and the door, base on the ground
    d.rectangle(P((620, GROUND - 600), (1010, GROUND)), fill=DOOR_D)
    d.rectangle(P((640, GROUND - 580), (992, GROUND)), fill=DOOR)
    d.rectangle(P((640, GROUND - 320), (992, GROUND - 306)), fill=DOOR_L)
    d.rectangle(P((640, GROUND - 140), (992, GROUND - 126)), fill=DOOR_L)
    # the small window in the door, high enough that a boy looks through it
    d.rectangle(P((700, GROUND - 540), (900, GROUND - 400)), fill=(120, 130, 140))
    d.rectangle(P((694, GROUND - 546), (906, GROUND - 534)), fill=DOOR_L)
    d.rectangle(P((694, GROUND - 406), (906, GROUND - 394)), fill=DOOR_L)
    d.rectangle(P((694, GROUND - 546), (706, GROUND - 394)), fill=DOOR_L)
    d.rectangle(P((894, GROUND - 546), (906, GROUND - 394)), fill=DOOR_L)
    # the latch and the handle
    d.rounded_rectangle(P((930, GROUND - 300), (966, GROUND - 216)), radius=10 * S, fill=BRASS)
    d.ellipse(P((938, GROUND - 292), (958, GROUND - 272)), fill=(216, 194, 130))
    # the mat at the door, flat on the floor
    d.polygon(P((650, GROUND + 20), (1000, GROUND + 20), (1020, GROUND + 110), (630, GROUND + 110)),
              fill=MAT)
    d.polygon(P((668, GROUND + 34), (982, GROUND + 34), (996, GROUND + 96), (654, GROUND + 96)),
              fill=MAT_D)
    # a wooden stool, base on the ground
    d.rectangle(P((120, GROUND - 150), (270, GROUND - 126)), fill=WOOD)
    d.rectangle(P((136, GROUND - 126), (156, GROUND)), fill=(146, 108, 74))
    d.rectangle(P((234, GROUND - 126), (254, GROUND)), fill=(146, 108, 74))
    # a clay pot with a plant, base on the ground
    d.rectangle(P((330, GROUND - 90), (440, GROUND)), fill=(186, 130, 96))
    d.ellipse(P((326, GROUND - 110), (444, GROUND - 76)), fill=(204, 148, 110))
    d.ellipse(P((344, GROUND - 250), (452, GROUND - 120)), fill=(110, 148, 92))
    d.ellipse(P((310, GROUND - 200), (410, GROUND - 110)), fill=(126, 164, 106))
    return im



def yard_flat():
    """The yard in the same flat style as the interiors: warm sand wall, packed
    earth, a laundry line with two garments and a basket, all on the ground."""
    im = Image.new("RGB", (2160, 3840), WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 720), (1080, GROUND)), fill=WALL)
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=EARTH)
    for y in range(GROUND + 50, 1920, 100):
        d.rectangle(P((0, y), (1080, y + 6)), fill=EARTH_D)
    d.rectangle(P((0, GROUND - 16), (1080, GROUND + 6)), fill=WALL_D)
    d.rectangle(P((0, GROUND - 600), (1080, GROUND - 592)), fill=WALL_D)
    # the laundry line with two garments hanging from it
    d.rectangle(P((60, GROUND - 700), (1020, GROUND - 694)), fill=(150, 128, 100))
    d.polygon(P((240, GROUND - 694), (400, GROUND - 694), (420, GROUND - 470), (220, GROUND - 470)),
              fill=(226, 220, 200))
    d.polygon(P((520, GROUND - 694), (660, GROUND - 694), (676, GROUND - 520), (504, GROUND - 520)),
              fill=(178, 196, 210))
    # the basket on the ground
    d.polygon(P((760, GROUND - 170), (980, GROUND - 170), (952, GROUND), (788, GROUND)),
              fill=(196, 168, 120))
    d.rectangle(P((756, GROUND - 190), (984, GROUND - 164)), fill=(172, 144, 102))
    d.ellipse(P((790, GROUND - 210), (950, GROUND - 168)), fill=(214, 200, 172))
    return im

def yard():
    return courtyard()


def wall_clean():
    """The bare wall for both cards: nothing behind them, nothing under them."""
    im = Image.new("RGB", (2160, 3840), WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 720), (1080, GROUND)), fill=WALL)
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=EARTH)
    for y in range(GROUND + 50, 1920, 100):
        d.rectangle(P((0, y), (1080, y + 6)), fill=EARTH_D)
    d.rectangle(P((0, GROUND - 16), (1080, GROUND + 6)), fill=WALL_D)
    d.rectangle(P((0, GROUND - 520), (1080, GROUND - 512)), fill=WALL_D)
    return im


def home_room():
    return room()


DECOR = dict(hall_door=hall_door, wall_clean=wall_clean, home_room=home_room, yard_flat=yard_flat)

# cameras new for this episode (used so far: G/H, K/L/M, N/Q/R, B/C/D, E/F/J)
A = dict(z=(1.04, 1.16), pan=(-0.04, 0.05), y=0.09)
I = dict(z=(1.20, 1.02), pan=(0.05, -0.06), y=0.15)
O = dict(z=(1.00, 1.08), pan=(0.07, -0.05), y=0.04)


SCENES = {
    1: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 430, seed=1.1, arm_l=56, arm_r=40),
                                             _actor(SIS, 640, seed=1.6, arm_l=46, arm_r=36)]),
    2: dict(decor="yard_flat", cam=I, actors=[_actor(UMM, 520, seed=1.2, arm_l=62, arm_r=44)]),
    3: dict(decor="hall_door", cam=O, actors=[_actor(ADIL, 480, seed=1.7, arm_l=54, arm_r=40)]),
    4: dict(decor="hall_door", cam=A, actors=[_actor(ADIL, 470, seed=1.1, arm_l=52, arm_r=38)]),
    5: dict(decor="hall_door", cam=I, actors=[_actor(ADIL, 460, seed=1.8, arm_l=50, arm_r=36)]),
    6: dict(decor="hall_door", cam=O, actors=[_actor(ADIL, 600, seed=1.2, arm_l=56, arm_r=42)]),
    7: dict(decor="hall_door", cam=A, actors=[_actor(ADIL, 590, seed=1.6, arm_l=52, arm_r=38)]),
    8: dict(decor="hall_door", cam=I, actors=[_actor(ADIL, 500, seed=1.1, arm_l=48, arm_r=36)]),
    9: dict(decor="hall_door", cam=O, actors=[_actor(ADIL, 480, seed=1.7, arm_l=52, arm_r=38)]),
    10: dict(decor="hall_door", cam=A, actors=[_actor(ADIL, 470, seed=1.2, arm_l=50, arm_r=36)]),
    11: dict(decor="hall_door", cam=I, actors=[_actor(ADIL, 590, seed=1.8, arm_l=54, arm_r=40)]),
    12: dict(decor="hall_door", cam=O, actors=[_actor(ADIL, 500, seed=1.1, arm_l=46, arm_r=34)]),
    13: dict(decor="hall_door", cam=A, actors=[_actor(ADIL, 520, seed=1.6, arm_l=58, arm_r=42)]),
    14: dict(decor="hall_door", cam=I, actors=[_actor(ADIL, 540, seed=1.2, arm_l=62, arm_r=46)]),
    15: dict(decor="hall_door", cam=O, actors=[_actor(UMM, 340, seed=1.7, arm_l=58, arm_r=44)]),
    16: dict(decor="hall_door", cam=A, actors=[_actor(UMM, 600, seed=1.1, arm_l=54, arm_r=40)]),
    17: dict(decor="hall_door", cam=I, actors=[_actor(UMM, 610, seed=1.8, arm_l=52, arm_r=38)]),
    18: dict(decor="hall_door", cam=O, actors=[_actor(UMM, 580, seed=1.2, arm_l=56, arm_r=42)]),
    19: dict(decor="hall_door", cam=A, actors=[_actor(UMM, 600, seed=1.6, arm_l=58, arm_r=44),
                                              _actor(ADIL, 420, seed=1.1, arm_l=48, arm_r=36)]),
    20: dict(decor="hall_door", cam=I, actors=[_actor(ADIL, 430, seed=1.7, arm_l=54, arm_r=40)]),
    21: dict(decor="hall_door", cam=O, actors=[_actor(UMM, 590, seed=1.2, arm_l=56, arm_r=42)]),
    22: dict(decor="home_room", cam=A, actors=[_actor(ADIL, 420, seed=1.8, arm_l=58, arm_r=42),
                                              _actor(AB, 600, seed=1.1, arm_l=48, arm_r=38)]),
    23: dict(decor="home_room", cam=I, actors=[_actor(AB, 580, seed=1.6, arm_l=50, arm_r=40)]),
    24: dict(decor="home_room", cam=O, actors=[_actor(AB, 590, seed=1.2, arm_l=52, arm_r=40)]),
    25: dict(decor="hall_door", cam=A, actors=[_actor(ADIL, 480, seed=1.1, arm_l=52, arm_r=38)]),
    26: dict(decor="hall_door", cam=I, actors=[_actor(ADIL, 580, seed=1.7, arm_l=56, arm_r=42)]),
    27: dict(decor="hall_door", cam=O, actors=[_actor(ADIL, 440, seed=1.2, arm_l=58, arm_r=44),
                                              _actor(UMM, 620, seed=1.6, arm_l=50, arm_r=38)]),
}


def title_card():
    return wall_clean()


def moral_card():
    return wall_clean()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep114/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
