#!/usr/bin/env python3
"""scenes_ep111.py - «لا نُسرِفُ في الماء» - the day Adil left the tap running.

New plate for this episode: tap_yard() - the yard wall with an outdoor tap, a
water tank, a bucket and a wet patch. The mother's room is reused for the evening.
"""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SABI = dict(kind="boy", s=1.14, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
GIDD = dict(kind="man", s=1.30, fig=dict(robe=hx("#E4DECA"), vest=hx("#7A6A52"),
                                        head="turban", beard_len="long"))

S = 2.0
WALL = (216, 190, 152)
WALL_D = (196, 168, 130)
EARTH = (176, 148, 112)
EARTH_D = (158, 132, 98)
WOOD = (168, 128, 88)
WOOD_D = (142, 106, 72)
TANK = (150, 158, 148)
TANK_D = (126, 134, 126)
WATER = (150, 196, 216)
WATER_D = (118, 168, 194)
LEAF = (110, 148, 92)


def P(*xy):
    return [(a * S, b * S) for a, b in xy]


def tap_yard():
    """The yard wall with an outdoor tap: a metal spout, the hose, a bucket under
    it, the water tank on the right and a wet patch on the packed earth."""
    im = Image.new("RGB", (2160, 3840), WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 720), (1080, GROUND)), fill=WALL)
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=EARTH)
    for y in range(GROUND + 50, 1920, 100):
        d.rectangle(P((0, y), (1080, y + 6)), fill=EARTH_D)
    d.rectangle(P((0, GROUND - 16), (1080, GROUND + 6)), fill=WALL_D)
    # brick courses on the wall
    for y in range(GROUND - 700, GROUND - 40, 110):
        d.rectangle(P((0, y), (1080, y + 5)), fill=WALL_D)
    # the water tank, left
    d.rounded_rectangle(P((120, GROUND - 470), (300, GROUND)), radius=18 * S, fill=TANK)
    d.rectangle(P((120, GROUND - 410), (300, GROUND - 390)), fill=TANK_D)
    d.rectangle(P((120, GROUND - 170), (300, GROUND - 150)), fill=TANK_D)
    d.ellipse(P((120, GROUND - 500), (300, GROUND - 440)), fill=TANK_D)
    # the tap on the right with its pipe
    d.rectangle(P((800, GROUND - 470), (860, GROUND - 440)), fill=(178, 182, 186))
    d.rectangle(P((820, GROUND - 560), (838, GROUND - 440)), fill=(178, 182, 186))
    d.rectangle(P((800, GROUND - 580), (860, GROUND - 552)), fill=(150, 154, 158))
    d.ellipse(P((796, GROUND - 500), (816, GROUND - 480)), fill=(150, 154, 158))
    d.polygon(P((820, GROUND - 440), (844, GROUND - 440), (852, GROUND - 150), (828, GROUND - 150)),
              fill=WATER)
    d.polygon(P((740, GROUND - 150), (948, GROUND - 150), (926, GROUND), (762, GROUND)),
              fill=(196, 190, 176))
    d.polygon(P((758, GROUND - 74), (930, GROUND - 74), (918, GROUND - 14), (770, GROUND - 14)),
              fill=WATER)
    d.rectangle(P((734, GROUND - 158), (954, GROUND - 136)), fill=(178, 172, 158))
    d.rectangle(P((60, GROUND - 76), (180, GROUND)), fill=(178, 122, 92))
    d.ellipse(P((40, GROUND - 250), (160, GROUND - 110)), fill=LEAF)
    d.ellipse(P((80, GROUND - 310), (200, GROUND - 170)), fill=LEAF)
    d.ellipse(P((20, GROUND - 190), (130, GROUND - 90)), fill=(126, 164, 106))
    d.ellipse(P((760, GROUND + 30), (1040, GROUND + 140)), fill=(160, 170, 156))
    d.ellipse(P((800, GROUND + 50), (1010, GROUND + 120)), fill=(146, 158, 144))
    return im


def yard():
    return courtyard()


def wall_clean():
    """An empty wall for the ending card: nothing behind the card, nothing
    sticking out under it (parent rule, 15 Dec 14:09)."""
    im = Image.new("RGB", (2160, 3840), WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 720), (1080, GROUND)), fill=WALL)
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=EARTH)
    for y in range(GROUND + 50, 1920, 100):
        d.rectangle(P((0, y), (1080, y + 6)), fill=EARTH_D)
    d.rectangle(P((0, GROUND - 16), (1080, GROUND + 6)), fill=WALL_D)
    for y in range(GROUND - 700, GROUND - 40, 110):
        d.rectangle(P((0, y), (1080, y + 5)), fill=WALL_D)
    return im


def home_room():
    return room()


DECOR = dict(tap_yard=tap_yard, wall_clean=wall_clean, home_room=home_room, yard=courtyard)

# camera moves new for this episode (ep109 used G/H, ep110 used K/L/M)
N = dict(z=(1.14, 1.28), pan=(-0.07, 0.05), y=0.13)
Q = dict(z=(1.24, 1.02), pan=(0.06, -0.03), y=0.17)
R = dict(z=(1.00, 1.12), pan=(-0.02, -0.06), y=0.06)

SCENES = {
    1: dict(decor="yard", cam=N, actors=[_actor(ADIL, 480, seed=1.1, arm_l=62, arm_r=46)]),
    2: dict(decor="tap_yard", cam=Q, actors=[]),
    3: dict(decor="tap_yard", cam=R, actors=[_actor(UMM, 600, seed=1.6, arm_l=56, arm_r=44)]),
    4: dict(decor="tap_yard", cam=N, actors=[_actor(UMM, 580, seed=1.2, arm_l=60, arm_r=46),
                                             _actor(ADIL, 320, seed=1.7, arm_l=52, arm_r=40)]),
    5: dict(decor="tap_yard", cam=Q, actors=[_actor(ADIL, 310, seed=1.1, arm_l=56, arm_r=42)]),
    6: dict(decor="tap_yard", cam=R, actors=[_actor(UMM, 620, seed=1.8, arm_l=58, arm_r=44)]),
    7: dict(decor="tap_yard", cam=N, actors=[_actor(ADIL, 340, seed=1.2, arm_l=64, arm_r=42)]),
    8: dict(decor="tap_yard", cam=Q, actors=[_actor(ADIL, 330, seed=1.6, arm_l=50, arm_r=38)]),
    9: dict(decor="tap_yard", cam=R, actors=[_actor(UMM, 640, seed=1.1, arm_l=54, arm_r=42)]),
    10: dict(decor="tap_yard", cam=N, actors=[_actor(ADIL, 310, seed=1.7, arm_l=60, arm_r=44)]),
    11: dict(decor="tap_yard", cam=Q, actors=[_actor(ADIL, 290, seed=1.2, arm_l=58, arm_r=40)]),
    12: dict(decor="tap_yard", cam=R, actors=[_actor(UMM, 630, seed=1.8, arm_l=56, arm_r=44)]),
    13: dict(decor="tap_yard", cam=N, actors=[_actor(ADIL, 270, seed=1.1, arm_l=62, arm_r=42)]),
    14: dict(decor="tap_yard", cam=Q, actors=[_actor(ADIL, 280, seed=1.6, arm_l=54, arm_r=40)]),
    15: dict(decor="tap_yard", cam=R, actors=[_actor(SABI, 660, seed=1.2, arm_l=60, arm_r=44)]),
    16: dict(decor="tap_yard", cam=N, actors=[_actor(ADIL, 310, seed=1.8, arm_l=58, arm_r=42),
                                             _actor(SABI, 650, seed=1.1, arm_l=52, arm_r=40)]),
    17: dict(decor="tap_yard", cam=Q, actors=[_actor(SABI, 640, seed=1.6, arm_l=46, arm_r=38)]),
    18: dict(decor="tap_yard", cam=R, actors=[_actor(GIDD, 440, seed=1.2, arm_l=48, arm_r=40)]),
    19: dict(decor="tap_yard", cam=N, actors=[_actor(GIDD, 460, seed=1.7, arm_l=44, arm_r=38)]),
    20: dict(decor="home_room", cam=Q, actors=[_actor(ADIL, 480, seed=1.1, arm_l=54, arm_r=40)]),
    21: dict(decor="home_room", cam=R, actors=[_actor(ADIL, 460, seed=1.8, arm_l=58, arm_r=42)]),
    22: dict(decor="home_room", cam=N, actors=[_actor(UMM, 540, seed=1.2, arm_l=60, arm_r=44)]),
    23: dict(decor="tap_yard", cam=Q, actors=[_actor(ADIL, 310, seed=1.6, arm_l=56, arm_r=42)]),
    24: dict(decor="tap_yard", cam=R, actors=[_actor(ADIL, 340, seed=1.1, arm_l=60, arm_r=44),
                                             _actor(SABI, 600, seed=1.7, arm_l=48, arm_r=38)]),
    25: dict(decor="tap_yard", cam=N, actors=[]),
    26: dict(decor="tap_yard", cam=Q, actors=[_actor(UMM, 600, seed=1.2, arm_l=58, arm_r=44)]),
    27: dict(decor="tap_yard", cam=R, actors=[_actor(ADIL, 460, seed=1.8, arm_l=62, arm_r=44)]),
}


def title_card():
    return tap_yard()


def moral_card():
    return wall_clean()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep111/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
