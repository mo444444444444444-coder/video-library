#!/usr/bin/env python3
"""scenes_ep113.py - «لا أَتَكَلَّمُ عَن أَحَدٍ بِسوء» - the word that hurt Salim.

New plate for this episode: bench_wall() - the lane wall in a cool plaster tone
(a different wall colour and light from ep112's warm boarded shop): a stone
bench with its base on the ground, a wooden door, a clay jar and a plant. The
home room is reused for the grandfather's evening talk, the yard for the play.

Plate rules (parent, 15 Dec): every object's base sits ON the ground line; the
title card and the ending card both sit on a bare wall (wall_clean()).
"""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep114 import yard_flat  # the flat yard plate (painted courtyard is banned)

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SABI = dict(kind="boy", s=1.14, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
SALIM = dict(kind="boy", s=1.20, fig=dict(dress=hx("#E4E6DE"), vest=hx("#5A6E86")))
GIDD = dict(kind="man", s=1.30, fig=dict(robe=hx("#E4DECA"), vest=hx("#7A6A52"),
                                        head="turban", beard_len="long"))

S = 2.0
# cool plaster, so this episode's bare-wall ending differs from ep111 (brick)
# and ep112 (warm boards) - parent, 15 Dec 14:50
WALL = (198, 200, 182)
WALL_D = (172, 176, 158)
EARTH = (152, 148, 126)
EARTH_D = (132, 128, 108)
STONE = (176, 178, 170)
STONE_D = (150, 152, 146)
DOOR = (150, 108, 74)
DOOR_D = (124, 88, 60)
CLAY = (188, 132, 96)
LEAF = (110, 148, 92)


def P(*xy):
    return [(a * S, b * S) for a, b in xy]


def bench_wall():
    """The lane: cool plaster wall, a stone bench with its base on the ground,
    a wooden door at the right, a clay jar and a plant standing on the ground."""
    im = Image.new("RGB", (2160, 3840), WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 720), (1080, GROUND)), fill=WALL)
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=EARTH)
    for y in range(GROUND + 50, 1920, 100):
        d.rectangle(P((0, y), (1080, y + 6)), fill=EARTH_D)
    d.rectangle(P((0, GROUND - 16), (1080, GROUND + 6)), fill=WALL_D)
    # one faint course line high on the wall, so it reads as smooth plaster
    d.rectangle(P((0, GROUND - 560), (1080, GROUND - 552)), fill=WALL_D)
    # the stone bench: one solid block, base on the ground, with a wider cap
    d.rectangle(P((160, GROUND - 210), (620, GROUND)), fill=STONE)
    d.rectangle(P((160, GROUND - 210), (180, GROUND)), fill=STONE_D)
    d.rectangle(P((600, GROUND - 210), (620, GROUND)), fill=STONE_D)
    d.rectangle(P((146, GROUND - 236), (634, GROUND - 202)), fill=(196, 198, 190))
    # the wooden door on the right
    d.rectangle(P((820, GROUND - 470), (1030, GROUND)), fill=DOOR)
    d.rectangle(P((836, GROUND - 452), (1014, GROUND - 250)), fill=DOOR_D)
    d.rectangle(P((836, GROUND - 240), (1014, GROUND - 20)), fill=DOOR_D)
    d.ellipse(P((802, GROUND - 250), (824, GROUND - 228)), fill=(210, 200, 170))
    # the clay jar, base on the ground
    d.polygon(P((690, GROUND - 190), (784, GROUND - 190), (806, GROUND - 60), (668, GROUND - 60)),
              fill=CLAY)
    d.rectangle(P((690, GROUND - 62), (784, GROUND)), fill=CLAY)
    d.rectangle(P((700, GROUND - 214), (774, GROUND - 186)), fill=(204, 150, 112))
    d.ellipse(P((694, GROUND - 226), (780, GROUND - 200)), fill=(176, 118, 84))
    # the plant, base on the ground
    d.rectangle(P((70, GROUND - 90), (170, GROUND)), fill=(168, 116, 84))
    d.ellipse(P((40, GROUND - 250), (160, GROUND - 110)), fill=LEAF)
    d.ellipse(P((80, GROUND - 300), (196, GROUND - 170)), fill=LEAF)
    d.ellipse(P((24, GROUND - 200), (128, GROUND - 100)), fill=(126, 164, 106))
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
    d.rectangle(P((0, GROUND - 560), (1080, GROUND - 552)), fill=WALL_D)
    return im


def home_room():
    return room()


DECOR = dict(bench_wall=bench_wall, wall_clean=wall_clean, home_room=home_room, yard_flat=yard_flat)

# a camera set new for this episode (ep109 G/H, ep110 K/L/M, ep111 N/Q/R, ep112 B/C/D)
E = dict(z=(1.06, 1.20), pan=(0.06, -0.02), y=0.12)
F = dict(z=(1.18, 1.00), pan=(-0.07, 0.06), y=0.07)
J = dict(z=(1.00, 1.10), pan=(0.02, 0.07), y=0.18)


SCENES = {
    1: dict(decor="yard_flat", cam=E, actors=[_actor(ADIL, 400, seed=1.1, arm_l=62, arm_r=44),
                                            _actor(SABI, 690, seed=1.6, arm_l=56, arm_r=42),
                                            _actor(SALIM, 200, seed=1.2, arm_l=52, arm_r=38)]),
    2: dict(decor="bench_wall", cam=F, actors=[_actor(SABI, 330, seed=1.6, arm_l=58, arm_r=42),
                                              _actor(SALIM, 560, seed=1.2, arm_l=52, arm_r=38)]),
    3: dict(decor="bench_wall", cam=J, actors=[_actor(SABI, 360, seed=1.8, arm_l=56, arm_r=40)]),
    4: dict(decor="bench_wall", cam=E, actors=[_actor(SABI, 340, seed=1.1, arm_l=60, arm_r=44),
                                              _actor(ADIL, 600, seed=1.7, arm_l=50, arm_r=38)]),
    5: dict(decor="bench_wall", cam=F, actors=[_actor(ADIL, 380, seed=1.2, arm_l=58, arm_r=42)]),
    6: dict(decor="bench_wall", cam=J, actors=[_actor(SALIM, 300, seed=1.6, arm_l=46, arm_r=36),
                                              _actor(ADIL, 620, seed=1.1, arm_l=52, arm_r=40)]),
    7: dict(decor="bench_wall", cam=E, actors=[_actor(SALIM, 760, seed=1.8, arm_l=44, arm_r=34)]),
    8: dict(decor="bench_wall", cam=F, actors=[_actor(ADIL, 400, seed=1.2, arm_l=50, arm_r=36)]),
    9: dict(decor="bench_wall", cam=J, actors=[_actor(ADIL, 420, seed=1.7, arm_l=54, arm_r=40)]),
    10: dict(decor="home_room", cam=E, actors=[_actor(GIDD, 560, seed=1.1, arm_l=48, arm_r=40),
                                              _actor(ADIL, 330, seed=1.6, arm_l=52, arm_r=38)]),
    11: dict(decor="home_room", cam=F, actors=[_actor(GIDD, 540, seed=1.2, arm_l=50, arm_r=42)]),
    12: dict(decor="home_room", cam=J, actors=[_actor(ADIL, 420, seed=1.8, arm_l=58, arm_r=42)]),
    13: dict(decor="home_room", cam=E, actors=[_actor(GIDD, 550, seed=1.1, arm_l=46, arm_r=38)]),
    14: dict(decor="home_room", cam=F, actors=[_actor(ADIL, 430, seed=1.6, arm_l=54, arm_r=40)]),
    15: dict(decor="home_room", cam=J, actors=[_actor(GIDD, 560, seed=1.2, arm_l=48, arm_r=40)]),
    16: dict(decor="home_room", cam=E, actors=[_actor(ADIL, 440, seed=1.7, arm_l=52, arm_r=38)]),
    17: dict(decor="bench_wall", cam=F, actors=[_actor(ADIL, 400, seed=1.1, arm_l=56, arm_r=40)]),
    18: dict(decor="bench_wall", cam=J, actors=[_actor(ADIL, 760, seed=1.8, arm_l=60, arm_r=44)]),
    19: dict(decor="bench_wall", cam=E, actors=[_actor(ADIL, 620, seed=1.2, arm_l=52, arm_r=38),
                                              _actor(SALIM, 320, seed=1.6, arm_l=46, arm_r=36)]),
    20: dict(decor="bench_wall", cam=F, actors=[_actor(SALIM, 340, seed=1.1, arm_l=48, arm_r=38)]),
    21: dict(decor="bench_wall", cam=J, actors=[_actor(SALIM, 330, seed=1.7, arm_l=54, arm_r=42),
                                              _actor(ADIL, 620, seed=1.2, arm_l=50, arm_r=36)]),
    22: dict(decor="bench_wall", cam=E, actors=[_actor(ADIL, 380, seed=1.6, arm_l=58, arm_r=42)]),
    23: dict(decor="bench_wall", cam=F, actors=[_actor(ADIL, 360, seed=1.1, arm_l=60, arm_r=44),
                                              _actor(SABI, 640, seed=1.8, arm_l=48, arm_r=38)]),
    24: dict(decor="bench_wall", cam=J, actors=[_actor(SABI, 620, seed=1.2, arm_l=50, arm_r=38)]),
    25: dict(decor="yard_flat", cam=E, actors=[_actor(ADIL, 330, seed=1.7, arm_l=62, arm_r=44),
                                         _actor(SALIM, 620, seed=1.1, arm_l=52, arm_r=40)]),
    26: dict(decor="home_room", cam=F, actors=[_actor(ADIL, 420, seed=1.2, arm_l=56, arm_r=40),
                                              _actor(GIDD, 570, seed=1.6, arm_l=48, arm_r=38)]),
    27: dict(decor="home_room", cam=J, actors=[_actor(GIDD, 550, seed=1.1, arm_l=50, arm_r=40)]),
}


def title_card():
    return wall_clean()


def moral_card():
    return wall_clean()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep113/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
