#!/usr/bin/env python3
"""scenes_ep59.py - «بابُ الخالَة» - the visit that gladdened a sick aunt."""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep36 import street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
KHALA = dict(kind="granny", s=1.32, fig=dict(dress=hx("#C6B4A2")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))

S = 2.0
BLANKET = (176, 120, 110)
SHEET = (226, 218, 200)
WOOD = (140, 104, 66)
ORANGE = (216, 138, 62)


def aunt_room():
    """The aunt's room: a low bed with a blanket and a pillow."""
    im = room().copy()
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    d.ellipse(P((232, 1676), (676, 1714)), fill=(146, 122, 94))
    d.rectangle(P((262, 1690), (284, 1718)), fill=WOOD)
    d.rectangle(P((624, 1690), (646, 1718)), fill=WOOD)
    d.rectangle(P((252, 1560), (656, 1690)), fill=SHEET)
    d.rectangle(P((252, 1604), (656, 1690)), fill=BLANKET)
    d.rectangle(P((252, 1604), (656, 1616)), fill=(196, 146, 136))
    d.rectangle(P((276, 1528), (408, 1584)), fill=(238, 232, 214))
    d.rectangle(P((284, 1536), (400, 1576)), fill=(226, 218, 200))
    return im


def street_basket():
    """The street with a small basket of oranges carried along."""
    im = street_morning().copy()
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    d.ellipse(P((596, GROUND - 6), (720, GROUND + 18)), fill=(150, 126, 98))
    d.polygon(P((606, GROUND - 6), (616, GROUND - 74), (700, GROUND - 74),
                (710, GROUND - 6)), fill=(186, 146, 96))
    d.ellipse(P((614, GROUND - 88), (702, GROUND - 66)), fill=(166, 128, 82))
    for cx, cy in ((636, GROUND - 70), (664, GROUND - 76), (684, GROUND - 66)):
        d.ellipse(P((cx - 12, cy - 12), (cx + 12, cy + 12)), fill=ORANGE)
    d.arc(P((618, GROUND - 108), (698, GROUND - 70)), 200, 340, fill=(166, 128, 82),
          width=int(4 * S))
    return im


DECOR = dict(courtyard=courtyard, street_morning=street_morning,
             street_basket=street_basket, aunt_room=aunt_room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 600, seed=1.1, arm_l=74, arm_r=46)]),
    2: dict(decor="courtyard", cam=B, actors=[_actor(UMM, 620, seed=1.6, arm_l=56, arm_r=46)]),
    3: dict(decor="courtyard", cam=C, actors=[_actor(ADIL, 620, seed=1.2, arm_l=84, arm_r=44)]),
    4: dict(decor="courtyard", cam=D, actors=[_actor(UMM, 620, seed=1.8, arm_l=58, arm_r=46)]),
    5: dict(decor="courtyard", cam=E, actors=[_actor(JADD, 620, seed=1.1, arm_l=64, arm_r=48)]),
    6: dict(decor="courtyard", cam=F, actors=[_actor(ADIL, 620, seed=1.5, arm_l=40, arm_r=44)]),
    7: dict(decor="courtyard", cam=A, actors=[_actor(ADIL, 560, seed=1.3, arm_l=52, arm_r=44),
                                              _actor(UMM, 880, flip=True, seed=1.9, arm_l=54, arm_r=46)]),
    8: dict(decor="street_basket", cam=B, actors=[_actor(ADIL, 600, seed=1.2, arm_l=66, arm_r=48)]),
    9: dict(decor="street_basket", cam=C, actors=[_actor(ADIL, 600, seed=1.6, arm_l=58, arm_r=46)]),
    10: dict(decor="street_morning", cam=D, actors=[_actor(ADIL, 560, seed=1.1, arm_l=62, arm_r=44),
                                                   _actor(UMM, 880, flip=True, seed=1.7, arm_l=52, arm_r=46)]),
    11: dict(decor="aunt_room", cam=E, actors=[_actor(KHALA, 560, seed=1.2, arm_l=58, arm_r=46)]),
    12: dict(decor="aunt_room", cam=F, actors=[_actor(KHALA, 560, seed=1.8, arm_l=64, arm_r=48)]),
    13: dict(decor="aunt_room", cam=A, actors=[_actor(ADIL, 560, seed=1.1, arm_l=44, arm_r=40)]),
    14: dict(decor="aunt_room", cam=B, actors=[_actor(ADIL, 560, seed=1.5, arm_l=56, arm_r=44)]),
    15: dict(decor="aunt_room", cam=C, actors=[_actor(KHALA, 560, seed=1.3, arm_l=44, arm_r=42)]),
    16: dict(decor="aunt_room", cam=D, actors=[_actor(ADIL, 560, seed=1.9, arm_l=66, arm_r=46)]),
    17: dict(decor="aunt_room", cam=E, actors=[_actor(KHALA, 560, seed=1.2, arm_l=52, arm_r=46)]),
    18: dict(decor="aunt_room", cam=F, actors=[_actor(UMM, 620, seed=1.6, arm_l=54, arm_r=46)]),
    19: dict(decor="aunt_room", cam=A, actors=[_actor(ADIL, 560, seed=1.1, arm_l=72, arm_r=44)]),
    20: dict(decor="aunt_room", cam=B, actors=[_actor(KHALA, 560, seed=1.7, arm_l=60, arm_r=48)]),
    21: dict(decor="street_morning", cam=C, actors=[_actor(ADIL, 600, seed=1.2, arm_l=58, arm_r=44)]),
    22: dict(decor="street_morning", cam=D, actors=[_actor(UMM, 620, seed=1.8, arm_l=54, arm_r=46)]),
    23: dict(decor="street_basket", cam=E, actors=[_actor(ADIL, 600, seed=1.1, arm_l=64, arm_r=46)]),
    24: dict(decor="aunt_room", cam=F, actors=[_actor(KHALA, 560, seed=1.5, arm_l=48, arm_r=44)]),
    25: dict(decor="aunt_room", cam=A, actors=[_actor(KHALA, 560, seed=1.3, arm_l=60, arm_r=48)]),
    26: dict(decor="aunt_room", cam=B, actors=[_actor(ADIL, 560, seed=1.9, arm_l=54, arm_r=44)]),
    27: dict(decor="aunt_room", cam=C, actors=[]),
}


def title_card():
    return aunt_room()


def moral_card():
    return aunt_room()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep59/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
