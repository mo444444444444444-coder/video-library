#!/usr/bin/env python3
"""scenes_ep100.py - «أَعبُرُ الشّارِعَ بِأَمان» - the road he learns to cross.

The road in the morning, the road at dusk, the lane, the school yard, the room.
"""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import _base, street_morning
from scenes_ep114 import yard_flat  # flat yard; the painted courtyard is banned

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
AKH = dict(kind="boy", s=1.06, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
SALIM = dict(kind="boy", s=1.24, fig=dict(dress=hx("#DCD6C0"), vest=hx("#8A5A4A")))
BOY = dict(kind="boy", s=1.14, fig=dict(dress=hx("#E2D8C2"), vest=hx("#5A7A8A")))
OLD = dict(kind="man", s=1.30, fig=dict(robe=hx("#DCD2BC"), vest=hx("#6A6A72"), head="turban", beard_len="long"))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
MISS = dict(kind="granny", s=1.32, fig=dict(dress=hx("#C6C0D8")))

S = 2.0
ROAD = (118, 114, 110)
KERB = (206, 198, 182)
DASH = (234, 230, 216)


def _road(im, dusk=False):
    d = ImageDraw.Draw(im)
    w = im.size[0]
    y0, y1 = (GROUND + 30) * S, (GROUND + 330) * S
    d.rectangle([0, y0 - 22 * S, w, y0], fill=KERB)
    d.rectangle([0, y0, w, y1], fill=ROAD if not dusk else (96, 92, 92))
    d.rectangle([0, y1, w, y1 + 22 * S], fill=KERB)
    for x in range(int(30 * S), int(w), int(190 * S)):
        d.rectangle([x, y0 + 140 * S, x + 104 * S, y0 + 156 * S], fill=DASH if not dusk else (188, 184, 172))
    return im


def _car(d, x, y, body=(186, 92, 78), dusk=False):
    def P(*xy):
        return [(a * S, b * S) for a, b in xy]
    d.ellipse(P((x - 150, y + 6), (x + 160, y + 34)), fill=(70, 62, 56))
    d.rounded_rectangle(P((x - 150, y - 54), (x + 150, y + 12)), radius=16 * S, fill=body)
    d.rounded_rectangle(P((x - 92, y - 106), (x + 84, y - 50)), radius=14 * S, fill=body)
    d.rectangle(P((x - 78, y - 98), (x - 12, y - 58)), fill=(168, 196, 202))
    d.rectangle(P((x + 2, y - 98), (x + 70, y - 58)), fill=(168, 196, 202))
    for cx in (x - 92, x + 96):
        d.ellipse(P((cx - 30, y - 2), (cx + 30, y + 58)), fill=(48, 44, 42))
        d.ellipse(P((cx - 13, y + 15), (cx + 13, y + 41)), fill=(126, 120, 112))


def crossing():
    """The road with a car passing."""
    im = _road(_base("morning", 2401).img.copy())
    d = ImageDraw.Draw(im)
    _car(d, 300, GROUND + 130)
    return im


def crossing_dusk():
    """The same road at dusk with no car."""
    im = _road(_base("sunset", 2411).img.copy(), dusk=True)
    return im


def lane():
    return street_morning()



def P(*xy):
    return [(a * S, b * S) for a, b in xy]


def school_yard():
    """The school yard in the flat style: a low building with a door, two
    windows and a small board that reads المدرسة, all standing on the ground."""
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (2160, 3840), (232, 214, 182))
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 720), (1080, GROUND)), fill=(232, 214, 182))
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=(186, 168, 138))
    for y in range(GROUND + 50, 1920, 100):
        d.rectangle(P((0, y), (1080, y + 6)), fill=(166, 148, 120))
    d.rectangle(P((0, GROUND - 16), (1080, GROUND + 6)), fill=(206, 188, 158))
    d.rectangle(P((90, GROUND - 560), (1000, GROUND)), fill=(214, 196, 164))
    d.rectangle(P((90, GROUND - 590), (1000, GROUND - 552)), fill=(196, 176, 144))
    d.rectangle(P((430, GROUND - 330), (610, GROUND)), fill=(150, 108, 74))
    d.rectangle(P((446, GROUND - 314), (594, GROUND)), fill=(170, 126, 88))
    d.ellipse(P((574, GROUND - 170), (592, GROUND - 152)), fill=(210, 190, 140))
    for x0 in (170, 690):
        d.rectangle(P((x0, GROUND - 470), (x0 + 180, GROUND - 300)), fill=(128, 150, 168))
        d.rectangle(P((x0 - 10, GROUND - 480), (x0 + 190, GROUND - 466)), fill=(196, 176, 144))
        d.rectangle(P((x0 - 10, GROUND - 310), (x0 + 190, GROUND - 296)), fill=(196, 176, 144))
        d.rectangle(P((x0 - 10, GROUND - 480), (x0 + 4, GROUND - 296)), fill=(196, 176, 144))
        d.rectangle(P((x0 + 176, GROUND - 480), (x0 + 190, GROUND - 296)), fill=(196, 176, 144))
        d.rectangle(P((x0 + 84, GROUND - 466), (x0 + 96, GROUND - 310)), fill=(196, 176, 144))
    d.rectangle(P((400, GROUND - 486), (640, GROUND - 418)), fill=(238, 232, 214))
    d.rectangle(P((406, GROUND - 480), (634, GROUND - 424)), fill=(246, 242, 228))
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf", int(34 * S),
                                  layout_engine=ImageFont.Layout.RAQM)
    except Exception:
        font = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf", int(34 * S),
                                  layout_engine=ImageFont.Layout.RAQM)
    d.text((520 * S, (GROUND - 452) * S), "المدرسة", font=font, fill=(60, 48, 40), anchor="mm",
           direction="rtl", language="ar")
    d.rectangle(P((410, GROUND - 14), (630, GROUND)), fill=(206, 188, 158))
    return im


def school():
    return school_yard()


def yard():
    return yard_flat()


def home_room():
    return room()


DECOR = dict(crossing=crossing, crossing_dusk=crossing_dusk, lane=lane, yard=yard, school=school_yard, home_room=home_room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="crossing", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=60, arm_r=42)]),
    2: dict(decor="crossing", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=50, arm_r=40)]),
    3: dict(decor="lane", cam=C, actors=[_actor(UMM, 660, seed=1.2, arm_l=66, arm_r=44)]),
    4: dict(decor="lane", cam=D, actors=[_actor(UMM, 660, seed=1.7, arm_l=58, arm_r=44)]),
    5: dict(decor="crossing", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=46, arm_r=38)]),
    6: dict(decor="crossing", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=44, arm_r=36)]),
    7: dict(decor="crossing", cam=A, actors=[_actor(ADIL, 660, seed=1.2, arm_l=52, arm_r=40)]),
    8: dict(decor="crossing", cam=B, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=42)]),
    9: dict(decor="crossing", cam=C, actors=[_actor(OLD, 660, seed=1.1, arm_l=48, arm_r=38)]),
    10: dict(decor="crossing", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=70, arm_r=46)]),
    11: dict(decor="crossing", cam=E, actors=[_actor(OLD, 660, seed=1.2, arm_l=64, arm_r=44),
                                             _actor(ADIL, 330, seed=1.7, arm_l=54, arm_r=40)]),
    12: dict(decor="crossing", cam=F, actors=[_actor(OLD, 660, seed=1.8, arm_l=44, arm_r=36)]),
    13: dict(decor="school", cam=A, actors=[_actor(BOY, 660, seed=1.1, arm_l=66, arm_r=44),
                                          _actor(ADIL, 400, seed=1.6, arm_l=58, arm_r=42),
                                          _actor(AKH, 200, seed=1.2, arm_l=52, arm_r=38)]),
    14: dict(decor="crossing", cam=B, actors=[_actor(BOY, 660, seed=1.6, arm_l=72, arm_r=48)]),
    15: dict(decor="crossing", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    16: dict(decor="crossing", cam=D, actors=[_actor(BOY, 660, seed=1.7, arm_l=46, arm_r=38)]),
    17: dict(decor="crossing", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=54, arm_r=40)]),
    18: dict(decor="crossing", cam=F, actors=[_actor(OLD, 660, seed=1.8, arm_l=44, arm_r=36),
                                          _actor(ADIL, 400, seed=1.1, arm_l=56, arm_r=40),
                                          _actor(dict(BOY, s=1.02), 165, y=GROUND - 45, seed=1.6, arm_l=50, arm_r=38),
                                          _actor(dict(AKH, s=0.96), 880, y=GROUND - 45, seed=1.3, arm_l=48, arm_r=36)]),
    19: dict(decor="school", cam=A, actors=[_actor(MISS, 660, seed=1.2, arm_l=60, arm_r=44)]),
    20: dict(decor="school", cam=B, actors=[_actor(MISS, 660, seed=1.6, arm_l=58, arm_r=42)]),
    21: dict(decor="home_room", cam=C, actors=[_actor(UMM, 660, seed=1.1, arm_l=62, arm_r=44)]),
    22: dict(decor="home_room", cam=D, actors=[_actor(ADIL, 660, seed=1.7, arm_l=56, arm_r=42)]),
    23: dict(decor="home_room", cam=E, actors=[_actor(UMM, 660, seed=1.2, arm_l=64, arm_r=46)]),
    24: dict(decor="crossing", cam=F, actors=[_actor(ADIL, 660, seed=1.8, arm_l=58, arm_r=42)]),
    25: dict(decor="crossing", cam=A, actors=[_actor(ADIL, 660, seed=1.1, arm_l=50, arm_r=40)]),
    26: dict(decor="crossing_dusk", cam=B, actors=[_actor(AKH, 660, seed=1.6, arm_l=66, arm_r=44)]),
    27: dict(decor="crossing_dusk", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=62, arm_r=44)]),
}


def title_card():
    return crossing()


def moral_card():
    return crossing_dusk()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep100/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
