#!/usr/bin/env python3
"""scenes_ep112.py - «أُوَفِّرُ مِن مَصروفي» - the day Adil saved his daily piastre.

New plate for this episode: dukkan() - Uncle Salim's little grocery: a boarded
wall with two shelves of jars and tins, a wooden counter on the right, a sack of
grain on the floor and a bare bulb. The home room is reused for the box scenes
and the yard for the ball scenes.

Plate rules carried from ep111 (parent, 15 Dec 14:09): every object's base sits
ON the ground line, and the ending card sits on a bare wall (wall_clean()).
"""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SABI = dict(kind="boy", s=1.14, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
SALIM = dict(kind="man", s=1.31, fig=dict(robe=hx("#E8E0C8"), vest=hx("#8A5A3A"),
                                          head="turban", beard_len="short"))

S = 2.0
WALL = (212, 184, 142)
WALL_D = (188, 160, 120)
EARTH = (168, 140, 104)
EARTH_D = (148, 122, 88)
BOARD = (176, 138, 96)
BOARD_D = (146, 112, 76)
COUNTER = (162, 122, 82)
COUNTER_D = (134, 98, 66)
JAR = (206, 198, 170)
JAR2 = (176, 196, 178)
TIN = (188, 140, 116)
SACK = (198, 178, 140)
LIGHT = (236, 220, 176)


def P(*xy):
    return [(a * S, b * S) for a, b in xy]


def dukkan():
    """Uncle Salim's grocery: boarded wall, two shelves of jars and tins, a
    counter at the right, a sack on the floor. Nothing floats."""
    im = Image.new("RGB", (2160, 3840), WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 720), (1080, GROUND)), fill=WALL)
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=EARTH)
    for y in range(GROUND + 50, 1920, 100):
        d.rectangle(P((0, y), (1080, y + 6)), fill=EARTH_D)
    d.rectangle(P((0, GROUND - 16), (1080, GROUND + 6)), fill=WALL_D)
    # vertical boards on the wall
    for x in range(0, 1080, 120):
        d.rectangle(P((x, GROUND - 700), (x + 5, GROUND - 20)), fill=WALL_D)

    # two shelves, jars and tins standing ON each board
    for shelf_y in (GROUND - 560, GROUND - 380):
        d.rectangle(P((60, shelf_y), (760, shelf_y + 14)), fill=BOARD_D)
        d.rectangle(P((60, shelf_y - 10), (760, shelf_y)), fill=BOARD)
        x = 86
        for k in range(6):
            w = 62 if k % 2 == 0 else 50
            h = 92 if k % 2 == 0 else 74
            col = JAR if k % 3 == 0 else (JAR2 if k % 3 == 1 else TIN)
            d.rounded_rectangle(P((x, shelf_y - h), (x + w, shelf_y)), radius=8 * S, fill=col)
            d.rectangle(P((x - 4, shelf_y - h - 12), (x + w + 4, shelf_y - h)), fill=BOARD_D)
            x += w + 30

    # the counter at the right, its base on the ground line
    d.rectangle(P((830, GROUND - 250), (1060, GROUND)), fill=COUNTER)
    d.rectangle(P((820, GROUND - 270), (1064, GROUND - 246)), fill=COUNTER_D)
    d.rectangle(P((830, GROUND - 150), (1060, GROUND - 138)), fill=COUNTER_D)
    # two bottles on the counter top
    for bx, bh in ((880, 96), (930, 78)):
        d.rounded_rectangle(P((bx, GROUND - 270 - bh), (bx + 34, GROUND - 270)), radius=10 * S,
                            fill=JAR2)
        d.rectangle(P((bx + 10, GROUND - 270 - bh - 18), (bx + 24, GROUND - 270 - bh)), fill=JAR)

    # the sack of grain on the floor, left
    d.rounded_rectangle(P((70, GROUND - 130), (240, GROUND)), radius=26 * S, fill=SACK)
    d.ellipse(P((74, GROUND - 150), (236, GROUND - 106)), fill=(214, 196, 160))
    d.rectangle(P((128, GROUND - 128), (182, GROUND - 108)), fill=(166, 140, 104))

    # the bare bulb on its cord, hung on the clear wall right of the shelves
    d.rectangle(P((826, GROUND - 720), (832, GROUND - 640)), fill=BOARD_D)
    d.ellipse(P((796, GROUND - 640), (862, GROUND - 584)), fill=LIGHT)
    d.ellipse(P((808, GROUND - 630), (850, GROUND - 596)), fill=(250, 240, 206))
    return im


def yard():
    return courtyard()


def wall_clean():
    """The bare wall for the ending card: nothing behind it, nothing under it."""
    im = Image.new("RGB", (2160, 3840), WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 720), (1080, GROUND)), fill=WALL)
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=EARTH)
    for y in range(GROUND + 50, 1920, 100):
        d.rectangle(P((0, y), (1080, y + 6)), fill=EARTH_D)
    d.rectangle(P((0, GROUND - 16), (1080, GROUND + 6)), fill=WALL_D)
    for x in range(0, 1080, 120):
        d.rectangle(P((x, GROUND - 700), (x + 5, GROUND - 20)), fill=WALL_D)
    return im


def home_room():
    return room()


DECOR = dict(dukkan=dukkan, wall_clean=wall_clean, home_room=home_room, yard=courtyard)

# a camera set new for this episode (ep109 G/H, ep110 K/L/M, ep111 N/Q/R)
B = dict(z=(1.02, 1.16), pan=(-0.05, 0.03), y=0.10)
C = dict(z=(1.22, 1.04), pan=(0.05, -0.04), y=0.16)
D = dict(z=(1.08, 1.08), pan=(0.09, -0.09), y=0.05)


SCENES = {
    1: dict(decor="dukkan", cam=B, actors=[_actor(ADIL, 420, seed=1.1, arm_l=58, arm_r=42)]),
    2: dict(decor="dukkan", cam=C, actors=[_actor(ADIL, 330, seed=1.6, arm_l=62, arm_r=44)]),
    3: dict(decor="dukkan", cam=D, actors=[_actor(ADIL, 300, seed=1.2, arm_l=54, arm_r=40)]),
    4: dict(decor="dukkan", cam=B, actors=[_actor(ADIL, 380, seed=1.7, arm_l=60, arm_r=44)]),
    5: dict(decor="dukkan", cam=C, actors=[_actor(ADIL, 350, seed=1.1, arm_l=56, arm_r=42)]),
    6: dict(decor="dukkan", cam=D, actors=[_actor(SALIM, 700, seed=1.8, arm_l=48, arm_r=40)]),
    7: dict(decor="dukkan", cam=B, actors=[_actor(ADIL, 360, seed=1.2, arm_l=52, arm_r=38)]),
    8: dict(decor="dukkan", cam=C, actors=[_actor(SALIM, 690, seed=1.6, arm_l=54, arm_r=42)]),
    9: dict(decor="home_room", cam=D, actors=[_actor(ADIL, 470, seed=1.1, arm_l=56, arm_r=40)]),
    10: dict(decor="home_room", cam=B, actors=[_actor(UMM, 560, seed=1.8, arm_l=58, arm_r=44)]),
    11: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 450, seed=1.2, arm_l=60, arm_r=42)]),
    12: dict(decor="home_room", cam=D, actors=[_actor(UMM, 580, seed=1.7, arm_l=54, arm_r=42)]),
    13: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 460, seed=1.1, arm_l=50, arm_r=36)]),
    14: dict(decor="yard", cam=C, actors=[_actor(SABI, 640, seed=1.6, arm_l=58, arm_r=44)]),
    15: dict(decor="yard", cam=D, actors=[_actor(SABI, 620, seed=1.2, arm_l=54, arm_r=40)]),
    16: dict(decor="yard", cam=B, actors=[_actor(ADIL, 320, seed=1.8, arm_l=60, arm_r=42),
                                          _actor(SABI, 640, seed=1.1, arm_l=50, arm_r=38)]),
    17: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 440, seed=1.7, arm_l=56, arm_r=40)]),
    18: dict(decor="home_room", cam=D, actors=[_actor(UMM, 570, seed=1.2, arm_l=58, arm_r=44)]),
    19: dict(decor="home_room", cam=B, actors=[_actor(ADIL, 470, seed=1.6, arm_l=62, arm_r=44)]),
    20: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 460, seed=1.1, arm_l=54, arm_r=40)]),
    21: dict(decor="dukkan", cam=D, actors=[_actor(ADIL, 400, seed=1.8, arm_l=58, arm_r=42)]),
    22: dict(decor="dukkan", cam=B, actors=[_actor(ADIL, 340, seed=1.2, arm_l=56, arm_r=40)]),
    23: dict(decor="dukkan", cam=C, actors=[_actor(ADIL, 360, seed=1.7, arm_l=60, arm_r=44),
                                            _actor(SALIM, 700, seed=1.1, arm_l=48, arm_r=40)]),
    24: dict(decor="yard", cam=D, actors=[_actor(ADIL, 330, seed=1.6, arm_l=64, arm_r=46),
                                          _actor(SABI, 620, seed=1.2, arm_l=52, arm_r=40)]),
    25: dict(decor="yard", cam=B, actors=[_actor(ADIL, 320, seed=1.1, arm_l=58, arm_r=42),
                                          _actor(SABI, 640, seed=1.7, arm_l=50, arm_r=38)]),
    26: dict(decor="home_room", cam=C, actors=[_actor(ADIL, 470, seed=1.2, arm_l=54, arm_r=40)]),
    27: dict(decor="dukkan", cam=D, actors=[_actor(ADIL, 430, seed=1.8, arm_l=60, arm_r=44)]),
}


def title_card():
    return wall_clean()


def moral_card():
    return wall_clean()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep112/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
