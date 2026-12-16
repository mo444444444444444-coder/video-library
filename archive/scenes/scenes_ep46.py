#!/usr/bin/env python3
"""scenes_ep46.py - «أَعتَذِرُ حينَ أُخطِئ» - the boy who broke a jar and told the truth.

Look: the potter's yard and shed from ep29 (the jars, the wheel, the kiln), the
family room, and the sunset street. One new plate: the yard with the fallen jar.
"""
import rig
from PIL import ImageDraw
from paperart import Canvas, hx

from scenes_ep24 import GROUND, BAND_Y, WALL_TOP, _actor, _sun, _hills, _wall, _stones
from scenes_ep25 import _housefront, _palms, room
from scenes_ep29 import _kiln, _wheel, _rack, _pot, _basket, potter_shed, potter_yard
from scenes_ep36 import street_morning, street_sunset

CLAY = (176, 106, 74)
CLAY_D = (140, 82, 56)

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
HUMMAM = dict(kind="boy", s=1.26, fig=dict(dress=hx("#DCD6C0"), vest=hx("#8A5A4A")))
RASHID = dict(kind="man", s=1.40, fig=dict(age="elder", robe=hx("#3E4A5E"), vest=hx("#4A3A2A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))


def potter_yard_broken():
    """The potter's yard after the jar falls: it lies on its side with its shards."""
    cv = Canvas(R=2.0, seed=601)
    cv.fill_grad([(0.0, hx("#BFD3DC")), (0.30, hx("#E2E4D2")), (0.56, hx("#F3E4C4")),
                  (0.78, hx("#EFD6AC")), (1.0, hx("#D8BE96"))])
    _sun(cv, 300, 430, 84, (250, 214, 156))
    _hills(cv, (178, 186, 176), y=1010, h=180, seed=603)
    _housefront(cv, -60, 420, 1040, col=(206, 172, 132), door=150)
    _wall(cv, WALL_TOP + 60, GROUND + 10, (192, 156, 116), cap=(164, 130, 94), x0=430, x1=700)
    _kiln(cv, 930, GROUND - 4, lit=True)
    _wheel(cv, 470, GROUND - 4)
    _rack(cv, 730, GROUND - 6, w=250, h=190, pots=2)
    _pot(cv, 200, GROUND - 6, h=170, w=120)
    _pot(cv, 300, GROUND - 6, h=120, w=86)
    _basket(cv, 620, GROUND - 6, w=96, h=78)
    _palms(cv, (60, 1040), GROUND - 4, h=680, seed=605)
    _stones(cv, GROUND - 50, GROUND + 6, 6, seed=607)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(36, 104), seed=609)

    im = cv.img
    d = ImageDraw.Draw(im)
    S = 2.0

    def P(*xy):
        return [(x * S, y * S) for x, y in xy]

    d.ellipse(P((560, GROUND - 14), (790, GROUND + 14)), fill=(168, 140, 108))
    d.ellipse(P((600, GROUND - 96), (760, GROUND - 6)), fill=CLAY)
    d.polygon(P((600, GROUND - 96), (600, GROUND - 6), (566, GROUND - 24),
                (556, GROUND - 52), (572, GROUND - 78)), fill=CLAY)
    d.ellipse(P((742, GROUND - 74), (784, GROUND - 32)), fill=CLAY_D)
    d.arc(P((612, GROUND - 84), (740, GROUND - 16)), 200, 340, fill=(206, 146, 108), width=6)
    for (x, y, w_, h_) in ((500, GROUND - 6, 44, 20), (560, GROUND + 6, 34, 16),
                           (812, GROUND - 4, 38, 18), (866, GROUND + 4, 26, 14)):
        d.ellipse(P((x - w_ / 2 - 4, GROUND + 10), (x + w_ / 2 + 4, GROUND + 22)),
                  fill=(176, 148, 116))
        d.polygon(P((x - w_ / 2, y), (x + w_ / 3, y - h_ / 2), (x + w_ / 2, y + h_ / 4),
                    (x - w_ / 4, y + h_ / 2)), fill=CLAY)
    return im


def street_sunset_jar():
    """The sunset street with Adil's new jar standing beside him on the ground."""
    im = street_sunset().copy()
    d = ImageDraw.Draw(im)
    S = 2.0
    x = 850
    h, w = 172, 122

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    d.ellipse(P((x - w * 0.72, GROUND - 10), (x + w * 0.72, GROUND + 14)), fill=(170, 146, 116))
    d.ellipse(P((x - w / 2, GROUND - h), (x + w / 2, GROUND)), fill=CLAY)
    d.rectangle(P((x - w / 2 + 8, GROUND - h * 0.82), (x + w / 2 - 8, GROUND - h * 0.30)), fill=CLAY)
    d.rectangle(P((x - w * 0.22, GROUND - h - 22), (x + w * 0.22, GROUND - h * 0.72)), fill=CLAY)
    d.rectangle(P((x - w * 0.30, GROUND - h - 28), (x + w * 0.30, GROUND - h - 12)),
                fill=(200, 128, 92))
    d.ellipse(P((x - w * 0.20, GROUND - h - 6), (x + w * 0.20, GROUND - h + 26)), fill=CLAY_D)
    d.arc(P((x - w / 2 + 4, GROUND - h + 8), (x + w / 2 - 4, GROUND - h * 0.34)),
          200, 340, fill=(206, 146, 108), width=5)
    return im


DECOR = dict(potter_yard=potter_yard, potter_yard_broken=potter_yard_broken,
             potter_shed=potter_shed, room=room, street_morning=street_morning,
             street_sunset=street_sunset,
             street_sunset_jar=street_sunset_jar)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="potter_yard", cam=A, actors=[_actor(ADIL, 640, seed=1.1, arm_l=76, arm_r=44)]),
    2: dict(decor="potter_yard", cam=C, actors=[_actor(ADIL, 560, seed=1.6, arm_l=82, arm_r=40)]),
    3: dict(decor="potter_yard_broken", cam=E, actors=[_actor(ADIL, 560, seed=1.2, arm_l=88, arm_r=88)]),
    4: dict(decor="potter_yard_broken", cam=B, actors=[_actor(ADIL, 640, seed=1.8, arm_l=40, arm_r=44)]),
    5: dict(decor="street_morning", cam=D, actors=[_actor(ADIL, 640, seed=1.4, arm_l=72, arm_r=48)]),
    6: dict(decor="room", cam=B, actors=[_actor(ADIL, 620, y=1450, seed=1.9, arm_l=28, arm_r=32)]),
    7: dict(decor="room", cam=D, actors=[_actor(UMM, 620, y=1450, flip=True, seed=1.3, arm_l=40, arm_r=46)]),
    8: dict(decor="room", cam=A, actors=[_actor(ADIL, 620, y=1450, seed=1.1, arm_l=24, arm_r=28)]),
    9: dict(decor="potter_yard", cam=C, actors=[_actor(ADIL, 600, seed=1.7, arm_l=40, arm_r=44)]),
    10: dict(decor="potter_yard_broken", cam=F, actors=[_actor(RASHID, 660, seed=1.5, arm_l=84, arm_r=84)]),
    11: dict(decor="potter_yard_broken", cam=A, actors=[_actor(RASHID, 640, seed=1.2, arm_l=62, arm_r=48)]),
    12: dict(decor="potter_yard_broken", cam=D, actors=[_actor(ADIL, 520, seed=1.8, arm_l=30, arm_r=34)]),
    13: dict(decor="potter_yard", cam=E, actors=[_actor(HUMMAM, 640, seed=1.1, arm_l=64, arm_r=48)]),
    14: dict(decor="potter_yard", cam=B, actors=[_actor(ADIL, 640, seed=1.6, arm_l=40, arm_r=44)]),
    15: dict(decor="room", cam=C, actors=[_actor(ADIL, 620, y=1450, flip=True, seed=1.4, arm_l=26, arm_r=30)]),
    16: dict(decor="room", cam=F, actors=[_actor(ADIL, 620, y=1450, seed=1.9, arm_l=30, arm_r=34)]),
    17: dict(decor="street_morning", cam=C, actors=[_actor(ADIL, 640, seed=1.2, arm_l=58, arm_r=54)]),
    18: dict(decor="potter_yard", cam=A, actors=[_actor(ADIL, 520, seed=1.7, arm_l=66, arm_r=46),
                                                _actor(RASHID, 820, flip=True, seed=1.1, arm_l=58, arm_r=52)]),
    19: dict(decor="potter_yard", cam=B, actors=[_actor(RASHID, 640, seed=1.5, arm_l=70, arm_r=46)]),
    20: dict(decor="potter_yard", cam=C, actors=[_actor(RASHID, 640, seed=1.3, arm_l=62, arm_r=48)]),
    21: dict(decor="potter_yard", cam=D, actors=[_actor(ADIL, 640, seed=1.8, arm_l=64, arm_r=48)]),
    22: dict(decor="potter_shed", cam=E, actors=[_actor(ADIL, 600, y=GROUND - 20, seed=1.2, arm_l=62, arm_r=58)]),
    23: dict(decor="potter_shed", cam=F, actors=[_actor(ADIL, 600, y=GROUND - 20, seed=1.6, arm_l=58, arm_r=62)]),
    24: dict(decor="potter_shed", cam=A, actors=[_actor(RASHID, 620, y=GROUND - 20, seed=1.1, arm_l=66, arm_r=48)]),
    25: dict(decor="potter_shed", cam=B, actors=[_actor(ADIL, 620, y=GROUND - 20, seed=1.9, arm_l=60, arm_r=50)]),
    26: dict(decor="street_sunset_jar", cam=C, actors=[_actor(ADIL, 640, seed=1.4, arm_l=58, arm_r=58)]),
    27: dict(decor="street_sunset", cam=D, actors=[]),
}


def title_card():
    return potter_yard()


def moral_card():
    return street_sunset()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep46/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
